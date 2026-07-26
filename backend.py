import os
import json
import time
import sqlite3
from fastapi import HTTPException
from printer import ColorPrinter as Printer
from typing import Literal, Optional
from fastapi import FastAPI
from pydantic import BaseModel, Field
from openai import OpenAI
from decouple import config
import oracledb
from pathlib import Path
from typing import List
from pydantic import BaseModel
from database_util import Database
from prompt_setup import database_query_bot_setup
from function_description import describe_get_info_from_database

MODEL = "gpt-3.5-turbo-1106"
client = OpenAI(api_key=config("OPENAI_API_KEY"))
current_directory = Path(__file__).parent

app = FastAPI(
    title="Text2SQL API",
    description="Convert natural language to SQL queries",
    version="1.0.0"
)

# Dependency class to manage database connections via API input
class DatabaseConfig(BaseModel):
    db_name: str

# Global variable to hold the database connection and schema
global assistant_db, schema_string
assistant_db = None
schema_string = None

def create_connection(db_name: str):
    """Create and return an Oracle database connection."""
    try:
        user = config(f"{db_name}_USER")
        password = config(f"{db_name}_PASSWORD")
        dsn = config(f"{db_name}_DSN")

        conn = oracledb.connect(
            user=user,
            password=password,
            dsn=dsn
        )
        return conn
    except oracledb.DatabaseError as e:
        raise HTTPException(status_code=500, detail=f"Database connection error: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Configuration error: {str(e)}")

def get_info_from_database(query) -> str:
    """Process database query request."""
    try:
        return json.dumps({"query": query, "status": "processed"})
    except TypeError as te:
        return f"Type error in query: {str(te)}. Please check data types and format."
    except Exception as e:
        return f"Error processing query: {str(e)}. Please try again."

@app.get("/")
async def bot_status():
    """Health check endpoint."""
    return {"status": "SQL Query Bot Running", "version": "1.0.0"}

@app.post("/select_database")
async def select_database(db_config: DatabaseConfig):
    """Selects a database, establishes connection, and retrieves schema."""
    global assistant_db, schema_string

    try:
        # Close existing connection if open
        if assistant_db and hasattr(assistant_db, 'conn'):
            try:
                assistant_db.close()
            except:
                pass

        # Create new connection
        conn = create_connection(db_config.db_name)
        assistant_db = Database(conn)
        database_info = assistant_db.get_database_info()
        
        # Serialize schema
        schema_string = json.dumps(database_info)
        
        return {
            "message": f"Connected to {db_config.db_name} database successfully!",
            "schema": schema_string,
            "tables": len(database_info)
        }
    except HTTPException as he:
        raise he
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error selecting database: {str(e)}")


class Conversation(BaseModel):
    role: Literal["assistant", "user"]
    content: str

class ConversationHistory(BaseModel):
    history: list[Conversation] = Field(
        example=[
            {"role": "user", "content": ""},
        ]
    )

@app.post("/query_generation")
async def llm_response(history: ConversationHistory) -> dict:
    """Generate SQL query from natural language using LLM."""
    global schema_string

    if not schema_string:
        raise HTTPException(status_code=400, detail="Database schema is not loaded. Please select a database first.")

    try:
        history_data = history.model_dump()

        # Initialize messages with system prompt and history
        tools = [describe_get_info_from_database(schema_string)]
        messages = [{"role": "system", "content": database_query_bot_setup}, *history_data["history"]]

        # Generate response from LLM
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.01,
            tools=tools,
            tool_choice={
                "type": "function",
                "function": {"name": "get_info_from_database"},
            },
        )

        response_message = response.choices[0].message
        messages.append(response_message)

        # Process tool calls
        while response_message.tool_calls:
            tool_calls = response_message.tool_calls
            available_functions = {
                "get_info_from_database": get_info_from_database,
            }
            
            for call in tool_calls:
                func_name = call.function.name
                func_to_call = available_functions[func_name]
                func_args = json.loads(call.function.arguments)
                func_response = func_to_call(**func_args)

                messages.append({
                    "tool_call_id": call.id,
                    "role": "tool",
                    "name": func_name,
                    "content": func_response,
                })

            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                tools=tools,
                tool_choice="none",
            )
            response_message = response.choices[0].message

        Printer.color_print(messages)

        return {
            "message": response.choices[0].message.model_dump() if hasattr(response.choices[0].message, 'model_dump') else {"role": "assistant", "content": str(response.choices[0].message)},
            "token_usage": {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating query: {str(e)}")

@app.on_event("shutdown")
async def shutdown_event():
    """Clean up connections on shutdown."""
    global assistant_db
    if assistant_db:
        try:
            assistant_db.close()
        except:
            pass