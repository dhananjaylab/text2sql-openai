import requests
import streamlit as st
import yaml
import utils

total_tokens = 0

# Initialize session state variables if they are not already set
if 'conversation_history' not in st.session_state:
    st.session_state.conversation_history = []
if 'total_cost' not in st.session_state:
    st.session_state.total_cost = 0.0
if 'total_tokens' not in st.session_state:
    st.session_state.total_tokens = 0

# Read config yaml file
with open('config.yml', 'r') as file:
    config = yaml.safe_load(file)

# Set logo
st.image(config['streamlit']['logo'], width=200)

# Set sidebar
st.sidebar.title("About")
st.sidebar.info(config['streamlit']['about'])

# ## Instructions
st.sidebar.subheader("Instructions")
st.sidebar.markdown(
    """
    1. **Select a Database**.
    2. **Connect**.
    3. **Ask Question** : generate the query.
    4. **Ask explicit questions** : for precise query response.
    """
)

# Streamlit sidebar for database selection
with st.sidebar:
    db_name = st.selectbox(
        "What database would you like to work on?",
        ("HR", "BANK", "MUSIC", "WATERFALL"),
        index=0,  # Default selection; index should be provided to avoid startup errors
        help="Select the database you want to connect to."  # Optional help text
    )

    if st.button("Connect"):
        try:
            response = requests.post("http://localhost:8000/select_database", json={"db_name": db_name},timeout=10)
            if response.status_code == 200:
                st.success(f"Connected to {db_name} successfully!")
            else:
                # Properly handle non-200 responses
                error_message = response.json().get("detail", "No additional error information provided.")
                st.error(f"Failed to connect to the database: {error_message}")
        except requests.exceptions.RequestException as e:
            # Handle requests exceptions, e.g., network problems
            st.error(f"Failed to connect to the server: {str(e)}")

# Replace with the URL of your backend
app_url = "http://127.0.0.1:8000/query_generation"

@st.cache_data(show_spinner="🤔 Thinking...")
def openai_llm_response(user_input):
    """Send the user input to the LLM API and return the response."""
    
    # Append user question to the conversation history
    st.session_state.conversation_history.append(
        {"role": "user", "content": user_input}
    )

    # Send the entire conversation history to the backend
    payload = {"history": st.session_state.conversation_history}
    response = requests.post(app_url, json=payload).json()

    # Generate the unit api call cost and add it to the response
    api_call_cost = utils.calc_cost(response["token_usage"])
    api_call_response = response['message']
    api_call_response["api_call_cost"] = api_call_cost

    # Add everything to the session state
    st.session_state.conversation_history.append(api_call_response)
    st.session_state.total_cost += api_call_cost

    st.session_state.total_tokens = utils.token_count(response["token_usage"])

def main():
    st.title("🤖 ChatGPT SQL Query Generator")

    col1, col2 = st.columns(2)
    with col1:
        utils.clear_conversation()

    # Get user input
    if user_input := st.chat_input("Ask me to write a SQL Query!"):
        openai_llm_response(user_input)

    # Display the total cost
    st.caption(f"Total cost of this session: US${st.session_state.total_cost:.5f}")

    # Display session statistics
    utils.display_session_stats()

    # Check for token limit
    if st.session_state.total_tokens >= 12000:
        st.error("⚠️ Token limit reached. Please clear the conversation to continue.")
    
    # Display the entire conversation on the frontend
    utils.display_conversation(st.session_state.conversation_history)

    # Download options
    col3, col4 = st.columns(2)
    with col3:
        utils.download_conversation()
    
    with col4:
        utils.download_sql_queries()

if __name__ == "__main__":
    main()
