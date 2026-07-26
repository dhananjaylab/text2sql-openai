def describe_get_info_from_database(schema) -> dict:
    return {
        "type": "function",
        "function": {
            "name": "get_info_from_database",
            "description": """Answer the question based on the database schema. Provide only the answer and no other conversational fluff.           
            If the user asks for to generate query for the field which is not in database schema, this will not generate a query for that.
            If in doubt which tables and columns to use, ask the user for more information.
            Argument should be a fully formed SQL query.""",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": f"""
                        SQL query extracting info from the database to answer the user's question.
                        The database schema is as follows:
                        {schema}
                        The query should be returned in string format as a single command.
                        """,
                    }
                },
                "required": ["query"],
            },
        },
    }
