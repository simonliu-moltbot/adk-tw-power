FROM python:3.11-slim

WORKDIR /app

# Install system deps if needed (curl for healthcheck)
RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Expose ADK port
EXPOSE 8000

# Run ADK Web
CMD ["adk", "web", "tw_power", "--port", "8000", "--host", "0.0.0.0"]
