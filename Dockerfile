# Use an official Python image.
FROM python:3.7.9

# Install dependencies for bash and curl (required for wait-for-it.sh)
RUN apt-get update && apt-get install -y curl bash

# Add wait-for-it script
COPY wait-for-it.sh /wait-for-it.sh
RUN chmod +x /wait-for-it.sh

# Install the Flask app and dependencies
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt

# Set entrypoint to wait for MySQL before starting Flask app
ENTRYPOINT ["/wait-for-it.sh", "mysql:3306", "--", "flask", "run", "--host=0.0.0.0"]