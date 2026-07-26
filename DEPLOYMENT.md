# Deployment Guide

## Prerequisites

- Ubuntu 20.04+ or equivalent
- Docker & Docker Compose (recommended)
- Python 3.9+
- Oracle Database access

## Local Deployment

### Step 1: Environment Setup

```bash
# Clone repository
git clone https://github.com/dhananjaylab/text2sql.git
cd text2sql

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Configure Environment

```bash
# Copy and edit .env
cp .env.example .env
# Edit .env with your credentials
```

### Step 3: Start Services

Terminal 1 (Backend):
```bash
python -m uvicorn backend:app --reload --host 0.0.0.0 --port 8000
```

Terminal 2 (Frontend):
```bash
streamlit run streamlit_app.py
```

## Docker Deployment

### Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000 8501

CMD ["sh", "-c", "python -m uvicorn backend:app --host 0.0.0.0 --port 8000 & streamlit run streamlit_app.py"]
```

### Build and Run

```bash
docker build -t text2sql .
docker run -p 8000:8000 -p 8501:8501 --env-file .env text2sql
```

## Production Considerations

- Use environment variables for all secrets
- Enable HTTPS/SSL
- Configure CORS properly
- Set up monitoring and logging
- Use process managers (PM2, systemd)
- Configure reverse proxy (nginx)

## Troubleshooting

**Connection Refused**: Ensure backend is running on port 8000

**Database Connection Failed**: Verify .env credentials and network access

**API Rate Limiting**: Implement request throttling

## Monitoring

- Check Streamlit logs
- Monitor FastAPI with tools like New Relic
- Set up alerts for API failures
