# Use Python base image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY index.html .
COPY style.css .

# Expose port
EXPOSE 8000

# Run HTTP server
CMD ["python", "-m", "http.server", "8000"]