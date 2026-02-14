# Use Python slim image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Ensure Python finds the src package (fixes ModuleNotFoundError when using volumes)
ENV PYTHONPATH=/app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY src/ ./src/
COPY tests/ ./tests/

# Default command: run tests
# CMD ["python", "-m", "pytest", "tests/", "-v"]
# CMD ["pytest", "--cov=src", "--cov-report=html", "--cov-report=xml"]
CMD ["pytest", "tests/", "-v", "--cov=src", "--cov-report=html", "--cov-report=xml"]