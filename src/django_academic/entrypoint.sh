#!/usr/bin/env bash
set -e

# Wait for any dependent services here (if using external DB)

echo "Make migrations if needed and apply database migrations"
python manage.py makemigrations --noinput || true
python manage.py migrate --noinput

echo "Collect static files"
python manage.py collectstatic --noinput

echo "Ensure superuser if env provided"
if [ -n "${DJANGO_SUPERUSER_USERNAME}" ] && [ -n "${DJANGO_SUPERUSER_EMAIL}" ] && [ -n "${DJANGO_SUPERUSER_PASSWORD}" ]; then
  python manage.py createsuperuser --noinput --username "${DJANGO_SUPERUSER_USERNAME}" --email "${DJANGO_SUPERUSER_EMAIL}" || true
fi

echo "Starting server"
if [ "${DJANGO_DEBUG}" = "True" ]; then
  python manage.py runserver 0.0.0.0:8000
else
  exec gunicorn academic.wsgi:application --bind 0.0.0.0:8000 --workers 2
fi
