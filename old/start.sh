#!/bin/bash
# Wait for MySQL to be ready
/wait-for-it.sh mysql:3306 --timeout=30 --strict -- echo "MySQL is up"

# Check required environment variables
: "${MYSQL_HOST:?Missing MYSQL_HOST env var}"
: "${MYSQL_USER:?Missing MYSQL_USER env var}"
: "${MYSQL_PASSWORD:?Missing MYSQL_PASSWORD env var}"
: "${MYSQL_DATABASE:?Missing MYSQL_DATABASE env var}"

# Start Flask
exec flask run --host=0.0.0.0