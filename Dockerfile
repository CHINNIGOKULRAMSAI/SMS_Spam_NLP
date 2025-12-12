# Use official Python slim image
FROM python:3.10-slim

# avoid buffering, show logs immediately
ENV PYTHONUNBUFFERED=1 \
    POETRY_VIRTUALENVS_CREATE=false \
    PIP_NO_CACHE_DIR=1

# Set workdir
WORKDIR /app

# System deps for some Python packages (if needed)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first (for layer caching)
COPY requirements.txt .

# Install python deps
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy app code
COPY . .

# Ensure artifacts folder and models are present (if you prefer to mount, skip copying)
# (We assume artifacts/ contains model.pkl and vectorizer.pkl)
# Expose port used by FastAPI
EXPOSE 8000

# Use a non-root user (optional but recommended)
RUN useradd --create-home appuser && chown -R appuser:appuser /app
USER appuser

# Start the app using uvicorn (production: consider gunicorn + uvicorn workers)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "1"]
