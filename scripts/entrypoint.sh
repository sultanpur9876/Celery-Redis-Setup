#!/bin/sh
set -e

# Start Celery worker in the background
echo "Starting Celery worker..."
uv run celery -A src.celery_app worker -l DEBUG &

# Start Celery beat in the background
echo "Starting Celery beat..."
uv run celery -A src.celery_app beat -l DEBUG &

# Start FastAPI
echo "Starting FastAPI with UV..."
exec uv run fastapi dev src/ --host 0.0.0.0 --port 8000
