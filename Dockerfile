FROM python:3.12-slim-bookworm

ENV PYTHONUNBUFFERED=1 \
    PATH="/app/.venv/bin:$PATH"

WORKDIR /app

# Install system dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        curl ca-certificates && \
    update-ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# Install uv
RUN pip install --no-cache-dir uv

# Copy dependencies
COPY pyproject.toml ./

# Install dependencies
RUN uv pip install --system -r pyproject.toml || \
    uv pip install --system aiogram httpx loguru python-dotenv

# Copy application
COPY app/ ./app/

# Create user
RUN adduser --system --ingroup users --home /app appuser && \
    chown -R appuser:users /app
USER appuser

CMD ["python", "app/main.py"]

