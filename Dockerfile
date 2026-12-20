FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 DATA_DIR=/data
EXPOSE 8000
# gunicorn runs the Flask app "app" from app.py on port 8000.
# One worker, so all visitors share the same lists in memory.
CMD ["gunicorn", "--workers", "1", "--bind", "0.0.0.0:8000", "--worker-tmp-dir", "/tmp", "--access-logfile", "-", "app:app"]
