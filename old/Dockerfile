# Base Python image
FROM python:3.11-slim

# Install dependencies
RUN apt-get update && apt-get install -y bash curl netcat-openbsd dos2unix && rm -rf /var/lib/apt/lists/*


# Copy wait-for-it and convert line endings (fix CRLF issues)
COPY wait-for-it.sh /wait-for-it.sh
RUN dos2unix /wait-for-it.sh && chmod +x /wait-for-it.sh

# Copy start script and convert line endings
COPY start.sh /start.sh
RUN dos2unix /start.sh && chmod +x /start.sh

# Copy app code
COPY . /app
WORKDIR /app

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Use start.sh to handle waiting for MySQL
ENTRYPOINT ["/start.sh"]