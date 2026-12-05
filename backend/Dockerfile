FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Static files are served by WhiteNoise; collect them at build time.
RUN DEBUG=True REDIS_URL=locmem://build python manage.py collectstatic --noinput

EXPOSE 8000

# Apply migrations, then serve. PORT is provided by the host (Render sets it).
CMD ["sh", "-c", "python manage.py migrate --noinput && python manage.py seed_sample && gunicorn config.wsgi:application --bind 0.0.0.0:${PORT:-8000} --workers 2 --timeout 60"]
