# Text2SQL - Natural Language to SQL Query Generator

A powerful application that translates natural language questions into executable SQL queries using OpenAI's GPT models and FAISS for context retrieval.

## Features

- 🤖 **Natural Language Processing**: Convert plain English questions into SQL queries
- 💾 **Multiple Database Support**: Works with Oracle databases (HR, BANK, MUSIC, WATERFALL)
- 🚀 **FastAPI Backend**: High-performance REST API
- 🎨 **Streamlit Frontend**: User-friendly web interface
- 🔍 **Context Retrieval**: FAISS-based semantic search for schema information
- 📊 **Session Management**: Save and load conversation history
- 💰 **Cost Tracking**: Monitor API usage costs

## Architecture

- **Backend**: FastAPI (Python) - `scripts/2_app/backend.py`
- **Frontend**: Streamlit (Python) - `scripts/2_app/frontend.py`
- **Vector Store**: FAISS for efficient semantic search
- **LLM**: OpenAI GPT-4o-mini
- **Database**: Oracle (multiple configurations)

## Prerequisites

- Python 3.9+
- Docker (for containerized deployment)
- OpenAI API key
- Oracle database credentials
- pip package manager

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/dhananjaylab/text2sql-openai.git
cd text2sql-openai
```

### 2. Set Up Environment Variables

```bash
cp .env.example .env
# Edit .env with your actual credentials
nano .env
```

Required environment variables:
- `OPENAI_API_KEY`: Your OpenAI API key
- `OPENAI_CHAT_MODEL`: Model to use (default: gpt-4o-mini)
- Database credentials for HR, BANK, MUSIC, WATERFALL databases

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

**Option A: Using the startup script**

```bash
bash scripts/2_app/startup_app.sh
```

**Option B: Manual startup**

Terminal 1 - Backend:
```bash
cd scripts/2_app
uvicorn backend:app --reload --host 0.0.0.0 --port 8080
```

Terminal 2 - Frontend:
```bash
cd scripts/2_app
streamlit run frontend.py --server.port 8501 --server.address 0.0.0.0
```

### 5. Access the Application

- **Frontend**: http://localhost:8501
- **Backend API**: http://localhost:8080
- **API Docs**: http://localhost:8080/docs

## Docker Deployment

### Build the Image

```bash
docker build -t text2sql-openai:latest .
```

### Run the Container

```bash
docker run -d \
  -p 8080:8080 \
  -p 8501:8501 \
  -e OPENAI_API_KEY="your_key" \
  -e HR_USER="your_hr_user" \
  -e HR_PASSWORD="your_hr_password" \
  -e HR_DSN="your_hr_dsn" \
  --name text2sql \
  text2sql-openai:latest
```

## Kubernetes Deployment

Refer to the manifests in `k8s/` directory:

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

## Project Structure

```
.
├── scripts/2_app/           # Main application code
│   ├── backend.py          # FastAPI backend
│   ├── frontend.py         # Streamlit frontend
│   ├── database_util.py    # Database utilities
│   ├── find_context.py     # Context retrieval
│   ├── rewrite_question.py # Question rewriting
│   └── utils/              # Helper modules
├── k8s/                    # Kubernetes manifests
├── Dockerfile              # Container configuration
├── requirements.txt        # Python dependencies
└── .env.example            # Environment template
```

## Configuration

### Database Configuration

Edit `scripts/2_app/config.yml` to customize Streamlit settings:

```yaml
streamlit:
  logo: "./images/Maveric Logo.png"
  about: "This is Demo Bot. I will help you to write a SQL query."
```

### Prompt Customization

Modify `scripts/2_app/prompt_setup.py` to adjust the system prompt for SQL generation.

## API Endpoints

### Select Database
```
POST /select_database
Body: {"db_name": "HR"}
```

### Generate SQL Query
```
POST /process_and_generate_sql
Body: {
  "query": "Show all employees",
  "unique_id": "session_id",
  "conversation_history": {...}
}
```

### Execute Query
```
POST /execute_query
Body: {
  "query": "SELECT * FROM EMPLOYEES",
  "db_config": {"db_name": "HR"}
}
```

## Cost Monitoring

The application tracks OpenAI API usage. Current pricing (from `utils_fun.py`):
- Prompt tokens: $0.0010 per 1K tokens
- Completion tokens: $0.0020 per 1K tokens

## Troubleshooting

### Database Connection Issues
- Verify database credentials in `.env`
- Check network connectivity to Oracle database
- Ensure DSN format is correct

### API Key Issues
- Confirm `OPENAI_API_KEY` is set correctly
- Check API key validity on OpenAI dashboard
- Verify sufficient API quota

### Port Already in Use
```bash
# Kill process on port 8080
lsof -ti:8080 | xargs kill -9

# Kill process on port 8501
lsof -ti:8501 | xargs kill -9
```

## Development

### Running Tests

```bash
# Add test files to tests/ directory
pytest tests/
```

### Code Style

Follow PEP 8 guidelines. Use `black` for formatting:

```bash
black scripts/2_app/
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Security Considerations

⚠️ **Important**: Never commit `.env` files or API keys to the repository.

- Use environment variables for all sensitive data
- Implement rate limiting for API endpoints
- Validate all user inputs
- Use HTTPS in production
- Implement proper authentication/authorization

## Performance Optimization

- FAISS vector store for efficient semantic search
- Connection pooling for database queries
- Streamlit session state caching
- FastAPI async operations

## Known Limitations

- Maximum token limit of 16,000 for conversation history
- Single database connection per session
- OpenAI API rate limits apply

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Support

For issues, questions, or suggestions, please open a GitHub issue or contact the maintainers.

## Changelog

### Version 1.0.0
- Initial release
- Support for multiple Oracle databases
- Context-aware SQL generation
- Session management

---

Made with ❤️ by [dhananjaylab](https://github.com/dhananjaylab)
