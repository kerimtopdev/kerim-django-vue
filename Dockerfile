FROM node:22-bookworm-slim AS frontend
WORKDIR /build
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 DJANGO_DEBUG=0 DJANGO_SETTINGS_MODULE=config.production DJANGO_DB_PATH=/var/data/db.sqlite3
WORKDIR /app
COPY backend/requirements.txt backend/requirements-production.txt ./
RUN pip install --no-cache-dir -r requirements-production.txt
COPY backend/ ./
COPY --from=frontend /build/dist ./frontend-dist
CMD ["sh", "-c", "python manage.py collectstatic --noinput && python manage.py migrate --noinput && exec gunicorn --bind 0.0.0.0:${PORT:-10000} --workers 2 config.wsgi:application"]
