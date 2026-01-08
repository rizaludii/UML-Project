FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# system deps
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# install python deps
COPY requirements.txt /app/requirements.txt
RUN pip install --upgrade pip && pip install -r /app/requirements.txt

# copy project
COPY . /app

# ensure entrypoint is executable
RUN chmod +x /app/entrypoint.sh

EXPOSE 8000

ENV DJANGO_SETTINGS_MODULE=academic.settings

ENTRYPOINT ["/app/entrypoint.sh"]
