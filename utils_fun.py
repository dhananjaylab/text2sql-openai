from datetime import datetime
import pandas as pd
import streamlit as st
import re, tiktoken

user_avatar = "👨‍💻"
assistant_avatar = "🤖"

def display_conversation(conversation_history):
    """Display the conversation history"""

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

# Function to extract SQL query from a string
def extract_sql_query_from_string(input_string):
    pattern = r'```sql\n(.*?)\n```'
    match = re.search(pattern, input_string, re.DOTALL)
    if match:
        return match.group(1)
    else:
        return None

# Function to apply the regex pattern to a DataFrame column
def extract_sql_query_from_column(df, column_name):
    return df[column_name].apply(lambda x: extract_sql_query_from_string(x) if '```sql' in x else x)

def download_conversation():
    """Download the conversation history as a CSV file."""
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
    # st.success("Conversation downloaded successfully!")  # Feedback message after downloading

def calc_costing(prompt_tokens,completion_tokens):
    # https://openai.com/pricing
    return (prompt_tokens * 0.0010 / 1000) + (
        completion_tokens * 0.0020 / 1000
    )

def token_count(token_usage):
    return token_usage["total_tokens"]

def num_tokens_from_string(string: str) -> int:
    """Returns the number of tokens in a text string."""
    encoding = tiktoken.get_encoding("cl100k_base")
    num_tokens = len(encoding.encode(string))
    return num_tokens