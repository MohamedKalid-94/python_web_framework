FROM python:3.13-slim

WORKDIR /app

# Copy requirements first so Docker can cache the install step.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Do not run the app as root.
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000

CMD ["sh", "-c", "exec gunicorn --workers 2 --bind 0.0.0.0:${PORT:-8000} --access-logfile - app:app"]