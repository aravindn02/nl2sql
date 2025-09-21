
FROM python:3.11-slim

WORKDIR /app


COPY requirements.txt .
COPY nl2sql_api_service.py .
COPY nl2sql_t5_epoch3/ ./nl2sql_t5_epoch3/ 

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose port
EXPOSE 8000

# Command to run the API
CMD ["uvicorn", "nl2sql_api_service:app", "--host", "0.0.0.0", "--port", "8000"]
