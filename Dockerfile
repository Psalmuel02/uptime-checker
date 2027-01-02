FROM python:3.14-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV TIMEOUT=5
ENV SITES_FILE=/app/sites.txt
ENV RESULTS_FILE=/app/results/history.json

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY check.py .
COPY sites.txt .

RUN mkdir -p /app/results

CMD ["python", "check.py"]
