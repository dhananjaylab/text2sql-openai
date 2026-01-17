# Contributing to Text2SQL

Thank you for your interest in contributing to Text2SQL! We welcome contributions of all kinds - bug reports, feature requests, documentation improvements, and code contributions.

## Code of Conduct

Please be respectful and constructive in all interactions with the community.

## Getting Started

### Prerequisites
- Python 3.9+
- Git
- Virtual environment tool (venv, conda, etc.)

### Development Setup

1. **Fork the repository** on GitHub

2. **Clone your fork**
```bash
git clone https://github.com/YOUR_USERNAME/text2sql-openai.git
cd text2sql-openai
```

3. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
pip install black pytest pylint
```

5. **Create a feature branch**
```bash
git checkout -b feature/your-feature-name
```

## Making Changes

### Code Standards

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) guidelines
- Use type hints in function signatures
- Write clear, descriptive commit messages
- Add docstrings to all functions and classes

### Code Formatting

Format your code using `black`:
```bash
black scripts/2_app/
```

### Running Tests

```bash
pytest tests/
```

### Committing Changes

```bash
git add .
git commit -m "feat: add awesome feature

- Brief description of changes
- Reference any related issues with #123
"
```

## Submitting Changes

1. **Push to your fork**
```bash
git push origin feature/your-feature-name
```

2. **Open a Pull Request**
   - Use a clear, descriptive title
   - Reference related issues (e.g., "Fixes #123")
   - Describe your changes and why they're needed
   - Include any relevant screenshots or test results

3. **Code Review**
   - Be open to feedback and suggestions
   - Make requested changes promptly
   - Respond to review comments

## Types of Contributions

### Bug Reports
- Use GitHub Issues to report bugs
- Include steps to reproduce
- Describe expected vs actual behavior
- Include environment details (OS, Python version, etc.)

### Feature Requests
- Use GitHub Discussions or Issues
- Describe the use case and benefits
- Include examples if possible

### Documentation
- Fix typos and unclear explanations
- Add examples and use cases
- Improve API documentation
- Update README or guides

### Code Contributions
- Start with an issue or discussion to get feedback
- Keep PRs focused and reasonably sized
- Add tests for new functionality
- Update documentation as needed

## Pull Request Guidelines

- Keep PRs focused on a single issue or feature
- Include tests for new functionality
- Update README if adding new features
- Reference related issues
- Be responsive to review feedback
- Ensure CI/CD checks pass

## Commit Message Guidelines

- Use present tense: "Add feature" not "Added feature"
- Use imperative mood: "Move cursor to..." not "Moves cursor to..."
- Limit first line to 50 characters
- Reference issues and pull requests liberally

Example:
```
feat: add context-aware query suggestions

- Implement FAISS-based context matching
- Add configuration for suggestion threshold
- Update documentation with examples

Fixes #123
```

## Development Workflow

1. Create an issue describing the feature/bug
2. Get feedback from maintainers
3. Fork and clone the repository
4. Create a feature branch
5. Make changes and commit
6. Push to your fork
7. Create a Pull Request
8. Address review feedback
9. Merge and celebrate!

## Project Structure

```
text2sql-openai/
├── scripts/2_app/
│   ├── backend.py           # FastAPI application
│   ├── frontend.py          # Streamlit interface
│   ├── database_util.py     # Database operations
│   ├── find_context.py      # Context retrieval
│   ├── prompt_setup.py      # Prompt management
│   ├── utils/
│   │   ├── oai.py          # OpenAI API wrapper
│   │   ├── index.py        # FAISS index operations
│   │   └── logging.py      # Logging utilities
├── k8s/                     # Kubernetes manifests
├── tests/                   # Test suite
├── Dockerfile              # Container configuration
├── requirements.txt        # Python dependencies
└── README.md              # Documentation
```

## Key Areas for Contribution

- **Performance**: Optimize query generation and retrieval
- **Database Support**: Add support for additional databases
- **Testing**: Expand test coverage
- **Documentation**: Improve guides and API docs
- **UX**: Enhance the Streamlit frontend
- **Security**: Report and fix security issues responsibly

## Questions or Need Help?

- Open a GitHub Discussion
- Check existing issues for similar questions
- Review the README and documentation
- Contact maintainers in the repository

## Recognition

All contributors will be recognized in the project. Thank you for helping make Text2SQL better!

---

Happy Contributing! 🚀
