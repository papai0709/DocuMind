FROM python:3.12-slim-bullseye

WORKDIR /app

# Install system dependencies if any, e.g., for psycopg2-binary
# RUN apt-get update && apt-get install -y --no-install-recommends \
#     build-essential \
#     && rm -rf /var/lib/apt/lists/*

# Copy only the dependency file first to leverage Docker cache
COPY requirements/requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Create a non-root user
RUN adduser --system --no-create-home appuser
USER appuser

EXPOSE 8000

# Command to run the application
# Run Streamlit on port 8000 (Azure default for custom containers is often 80 or 8080, but we can configure WEBSITES_PORT)
ENV PORT=8000
CMD ["streamlit", "run", "src/web/app.py", "--server.port=8000", "--server.address=0.0.0.0"]