# Text2SQL: Natural Language to SQL Query Generator

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Oracle 23.1.1](https://img.shields.io/badge/Oracle-23.1.1-red.svg)](https://www.oracle.com/)

A Streamlit-based web application that converts natural language questions into SQL queries for Oracle databases using OpenAI's GPT-3.5-Turbo. This tool is designed for students, educators, and data professionals to learn and generate SQL queries interactively.

## 🌟 Features

- **Natural Language Processing**: Ask questions in plain English
- **Multi-Database Support**: HR, BANK, MUSIC, WATERFALL databases
- **Real-time Cost Tracking**: Monitor API usage and costs in real-time
- **Token Management**: Track token consumption with visual progress indicators
- **Conversation History**: Download conversations as CSV or SQL files
- **Schema-Aware Querying**: Automatic schema extraction and validation
- **CTE Support**: Generates optimized queries using Common Table Expressions
- **Error Handling**: Graceful error messages and connection validation
- **Educational Value**: Includes explanations for query generation constraints

## 📋 Prerequisites

- Python 3.9 or higher
- OpenAI API Key (GPT-3.5-Turbo)
- Oracle Database 23.1.1+
- Docker (optional, for containerized deployment)

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/dhananjaylab/text2sql.git
cd text2sql
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_api_key_here

# HR Database
HR_USER=hr_username
HR_PASSWORD=hr_password
HR_DSN=hostname/XEPDB1

# BANK Database
BANK_USER=bank_username
BANK_PASSWORD=bank_password
BANK_DSN=hostname/XEPDB1
```

### 4. Start Backend Server

```bash
python -m uvicorn backend:app --reload --host 0.0.0.0 --port 8000
```

### 5. Start Streamlit Frontend (in another terminal)

```bash
streamlit run streamlit_app.py
```

Visit `http://localhost:8501` in your browser.

## 📚 Usage Guide

1. **Select Database**: Choose from available databases in the sidebar
2. **Connect**: Click "Connect" to establish connection and load schema
3. **Ask Question**: Type your question in the chat input
4. **View Results**: See generated SQL queries and execution details
5. **Download**: Export conversations or SQL queries for later use

### Example Queries

```
"Show me employees with salary greater than average"
"List all customers from New York"
"Find the top 5 departments by employee count"
"Get transactions from the last 30 days"
```

## 🏗️ Architecture

```
text2sql/
├── backend.py              # FastAPI server with LLM integration
├── streamlit_app.py        # Streamlit web interface
├── database_util.py        # Oracle database connection handler
├── prompt_setup.py         # System prompts and examples
├── function_description.py # OpenAI function definitions
├── utils.py                # Helper functions
├── printer.py              # Colored console output
├── config.yml              # Configuration file
└── requirements.txt        # Python dependencies
```

## 📁 File Descriptions

| File | Purpose |
|------|---------|
| `streamlit_app.py` | Main web UI with chat interface and controls |
| `backend.py` | FastAPI server handling LLM calls and database operations |
| `database_util.py` | Oracle database connection and schema extraction |
| `utils.py` | UI helpers (chat display, cost calculation, file downloads) |
| `prompt_setup.py` | System prompts and LLM behavior definitions |
| `function_description.py` | OpenAI function calling specifications |
| `printer.py` | Colored console output for debugging |
| `config.yml` | Streamlit and application configuration |

## 🔧 Configuration

Edit `config.yml` to customize:

```yaml
streamlit:
  logo: "./images/SQL_Assistant.png"
  about: "This is Demo Bot. I will help you to write a SQL query."
```

## 💰 Cost Tracking

The application tracks:
- **Prompt tokens**: Charged at $0.001 per 1K tokens
- **Completion tokens**: Charged at $0.002 per 1K tokens
- **Session total**: Accumulated cost display

Token limit is set to 12,000 per session by default (configurable in code).

## 🔐 Security Considerations

- SQL injection prevention via parameterized queries
- Schema-based validation of field names
- Secure credential storage via `.env` file
- API key encryption best practices recommended

## 📊 Database Support

### HR Database
Tables for employee management, departments, and organizational structure.

### BANK Database
Transaction, account, and customer management tables.

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

## 📝 Citation

If you use this project in academic work, please cite:

```bibtex
@software{text2sql2024,
  title={Text2SQL: Natural Language to SQL Query Generator},
  author={Dhananjay Lab},
  year={2024},
  url={https://github.com/dhananjaylab/text2sql}
}
```

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## 🐛 Known Limitations

- Works specifically with Oracle Database 23.1.1+
- Requires active internet for OpenAI API calls
- SQL generation limited by schema information provided
- Complex multi-schema queries may require manual refinement

## 🚀 Future Enhancements

- [ ] Support for multiple database types (PostgreSQL, MySQL, SQL Server)
- [ ] Query execution and result display
- [ ] Query optimization suggestions
- [ ] Export to Jupyter notebooks
- [ ] Docker containerization
- [ ] Unit test suite
- [ ] Authentication and user management

## ❓ FAQ

**Q: Why is my query not being generated?**
A: Ensure all field names exist in the database schema and the question is clear and specific.

**Q: How can I reduce API costs?**
A: Use shorter conversations, clear questions, and consider token limits.

**Q: Can I use this with other databases?**
A: Currently optimized for Oracle 23.1.1. Other databases require code modifications.

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Email: [your-email@university.edu]
- Documentation: [Wiki Link]

## 👨‍🎓 Educational Use

This project is designed for educational purposes. It helps students:
- Learn SQL query structure
- Understand database schema relationships
- Practice natural language processing
- Explore LLM-assisted development

## 📖 References

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Oracle Database Documentation](https://docs.oracle.com)
- [Streamlit Documentation](https://docs.streamlit.io)
- [FastAPI Documentation](https://fastapi.tiangolo.com)

---

**Developed by**: Dhananjay Lab  
**Last Updated**: 2024  
**Status**: Active Development
