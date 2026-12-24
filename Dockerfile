
# ==================================
# STAGE 1: BUILDER
# ==================================

FROM python:3.12 AS builder

WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install dependencies in a separate directory
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt


# ==================================
# STAGE 2: PRODUCTION
# ==================================

FROM python:3.12-slim AS production

WORKDIR /app

# Create a non-root Linux user
RUN useradd -m appuser

# Copy installed dependencies from builder
COPY --from=builder /install /usr/local

# Copy application code
COPY app/ ./app/

# Give appuser ownership of application files
RUN chown -R appuser:appuser /app

# Switch to non-root user
USER appuser

EXPOSE 8000

# Start FastAPI application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
