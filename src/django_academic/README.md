Django Academic App

Quick start (Windows / PowerShell):

```powershell
cd src/django_academic
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

API endpoints exposed under `/api/` (users, courses, enrollments, assignments, submissions, departments).

Docker (recommended quick run):

```powershell
cd src/django_academic
docker compose build
docker compose up
```

The app will be available on http://localhost:8000

