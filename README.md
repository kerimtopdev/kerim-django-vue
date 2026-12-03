# Kerim Yalchin — Django + Vue portfolio

Rebuild of the supplied GitFolio portfolio, preserving the original dark cyan/magenta design, professional content and resume download. Django REST Framework provides SQLite-backed CRUD. Vue 3 provides the public portfolio and a staff-only management interface.

## Run with Docker

On Windows, start Docker Desktop with Linux containers enabled. From the project root, verify Docker is available and start both services:

```sh
docker version
docker compose up --build --wait
```

Compose waits for the Django API to respond after migrations. On first setup, load the sample content and create a staff login:

```sh
docker compose exec backend python manage.py seed_portfolio
docker compose exec backend python manage.py createsuperuser
```

Open http://localhost:5173 and select **Manage** to sign in. Django admin is at http://localhost:8000/admin/.

Use `docker compose logs -f` to view startup logs and `docker compose down` to stop the services. SQLite data persists in the `portfolio-data` volume. This setup is for local development.

## Run locally (Windows PowerShell)

Extract this ZIP, open a terminal in the project folder, then:

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_portfolio
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

In a second terminal at the project root:

```powershell
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. Select **Manage**, sign in with the superuser credentials, and create, read, edit or delete projects, experience, skills and profile records. The first profile is displayed publicly. The resume file and three career statistics are static, copied from the original. On macOS/Linux use `python3 -m venv .venv` and `.venv/bin/python` instead.

Django admin: http://127.0.0.1:8000/admin/ (separate browser session from localhost). API: http://127.0.0.1:8000/api/.

## REST API

Collections: `/api/profiles/`, `/api/projects/`, `/api/experience/`, `/api/skills/`.

GET collection or detail, POST collection, PUT/PATCH detail, DELETE detail. Detail URLs end with `<id>/`. Reads are public. Writes require a staff session and CSRF token. Vue uses the Vite proxy to keep requests same-origin.

## Build and deployment

`npm run build` creates `frontend/dist`. For production serve this folder via a web server and reverse-proxy `/api/` and `/admin/` to Django on the same HTTPS origin. Serve collected Django static files under `/static/`. Set DJANGO_DEBUG=0, DJANGO_SECRET_KEY, DJANGO_ALLOWED_HOSTS and CSRF_TRUSTED_ORIGINS for your domain. Use a production WSGI server, HTTPS and secure session/CSRF cookies. Do not commit credentials or the SQLite database. GitHub Pages alone cannot run Django. This repository can be pushed to GitHub but needs a backend host to deploy.

Original template attribution retained in LICENSE.
