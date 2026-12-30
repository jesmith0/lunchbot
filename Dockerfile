FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    LUNCHBOT_DATA_DIR=/data

WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY lunchbot/ lunchbot/
RUN pip install --no-cache-dir . gunicorn==27.0.1 \
    && useradd --uid 10001 --no-create-home lunchbot \
    && install -d -o lunchbot /data

USER lunchbot
EXPOSE 8000
HEALTHCHECK --interval=15s --timeout=5s --start-period=5s \
    CMD ["python", "-c", "from urllib.request import urlopen; urlopen('http://127.0.0.1:8000/healthz', timeout=3).close()"]
CMD ["gunicorn", "--no-control-socket", "--bind", "0.0.0.0:8000", "lunchbot.web:app"]
