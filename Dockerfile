FROM python:3.10-slim

WORKDIR /app

# Set environment variables (will be overridden at runtime)
ENV OPENAI_API_KEY=""
ENV HR_USER=""
ENV HR_PASSWORD=""
ENV HR_DSN=""
ENV BANK_USER=""
ENV BANK_PASSWORD=""
ENV BANK_DSN=""
ENV MUSIC_USER=""
ENV MUSIC_PASSWORD=""
ENV MUSIC_DSN=""
ENV WATERFALL_USER=""
ENV WATERFALL_PASSWORD=""
ENV WATERFALL_DSN=""

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create necessary directories
RUN mkdir -p sessions index

# Make scripts executable
RUN chmod +x entrypoint.sh

EXPOSE 8080 8501

HEALTHCHECK --interval=30s --timeout=10s --retries=3 \
  CMD curl -f http://localhost:8080/ || exit 1

ENTRYPOINT ["./entrypoint.sh"]
