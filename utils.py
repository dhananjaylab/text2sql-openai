from datetime import datetime
import pandas as pd
import streamlit as st
import re
import tiktoken
from typing import Optional, Dict, Any

user_avatar = "👨‍💻"
assistant_avatar = "🤖"

def display_conversation(conversation_history):
    """Display the conversation history with enhanced formatting."""
    
    if not conversation_history:
        st.info("💬 No conversation yet. Start by asking a question!")
        return

    # Loop over all messages in the conversation
    for message in conversation_history:
        # Change avatar based on the role
        avatar = user_avatar if message["role"] == "user" else assistant_avatar

        # Display the message content
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message['content'])

            if "api_call_cost" in message:
                st.caption(f"Cost: US${message['api_call_cost']:.5f}")

def clear_conversation():
    """Clear the conversation history."""
    if (
        st.button("🧹 Clear conversation", use_container_width=True)
        or "conversation_history" not in st.session_state
    ):
        st.session_state.conversation_history = []
        st.session_state.total_cost = 0
        st.session_state.total_tokens = 0
        st.success("✅ Conversation cleared!")

def extract_sql_query_from_string(input_string: str) -> Optional[str]:
    """Extract SQL query from a markdown code block."""
    pattern = r'```sql\n(.*?)\n```'
    match = re.search(pattern, input_string, re.DOTALL)
    if match:
        return match.group(1)
    else:
        return input_string

def extract_sql_query_from_column(df, column_name):
    """Apply regex pattern to extract SQL queries from DataFrame column."""
    return df[column_name].apply(lambda x: extract_sql_query_from_string(x) if '```sql' in x else x)

def download_conversation():
    """Download the conversation history as a CSV file with enhanced formatting."""
    if not st.session_state.conversation_history:
        st.warning("⚠️ No conversation to download yet!")
        return
    
    conversation_df = pd.DataFrame(
        st.session_state.conversation_history, columns=["role", "content"]
    )	 
    conversation_df['content'] = extract_sql_query_from_column(conversation_df, 'content')
    
    csv = conversation_df.to_csv(index=False)
    st.download_button(
        label="💾 Download conversation",
        data=csv,
        file_name=f"conversation_{datetime.now().strftime('%Y%m%d%H%M%S')}.csv",
        mime="text/csv",
        use_container_width=True,
    )

def calc_cost(token_usage):
    """Calculate API call cost based on token usage (GPT-3.5-Turbo pricing)."""
    # https://openai.com/pricing
    return (token_usage["prompt_tokens"] * 0.0010 / 1000) + (
        token_usage["completion_tokens"] * 0.0020 / 1000
    )

def token_count(token_usage):
    """Extract total token count from token usage."""
    return token_usage["total_tokens"]

def num_tokens_from_string(string: str) -> int:
    """Returns the number of tokens in a text string."""
    encoding = tiktoken.get_encoding("cl100k_base")
    num_tokens = len(encoding.encode(string))
    return num_tokens

def get_session_stats() -> Dict[str, Any]:
    """Return current session statistics."""
    return {
        "total_cost": st.session_state.get("total_cost", 0.0),
        "total_tokens": st.session_state.get("total_tokens", 0),
        "num_messages": len(st.session_state.get("conversation_history", [])),
        "token_limit": 12000
    }

def display_session_stats():
    """Display session statistics in a formatted manner."""
    stats = get_session_stats()
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("💰 Session Cost", f"${stats['total_cost']:.5f}")
    
    with col2:
        st.metric("🔤 Tokens Used", f"{stats['total_tokens']}/{stats['token_limit']}")
    
    with col3:
        st.metric("💬 Messages", stats['num_messages'])
    
    # Progress bar for token usage
    if stats['total_tokens'] > 0:
        progress = min(stats['total_tokens'] / stats['token_limit'], 1.0)
        st.progress(progress, text=f"Token Limit: {progress*100:.1f}%")

def download_sql_queries():
    """Download only SQL queries from conversation as .sql file."""
    if not st.session_state.conversation_history:
        st.warning("⚠️ No queries to download yet!")
        return
    
    sql_queries = []
    for msg in st.session_state.conversation_history:
        if msg['role'] == 'assistant':
            extracted = extract_sql_query_from_string(msg['content'])
            if extracted and extracted != msg['content']:
                sql_queries.append(extracted)
    
    if sql_queries:
        sql_content = "\n\n-- ==========================================\n\n".join(sql_queries)
        st.download_button(
            label="📄 Download SQL queries only",
            data=sql_content,
            file_name=f"queries_{datetime.now().strftime('%Y%m%d%H%M%S')}.sql",
            mime="text/plain",
            use_container_width=True,
        )
    else:
        st.info("ℹ️ No SQL queries found in conversation yet.")
