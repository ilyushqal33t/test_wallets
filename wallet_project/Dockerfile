FROM python:3.11-slim-bookworm

WORKDIR /app

RUN apt-get update && apt-get install -y \ gcc \ libpq-dev \ && rm -rf /var/lib/apt/lists/*

COPY requirements.txt

RUN pip install --no-cache-dir --upgrade pip && \ pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ['gunicorn', '--bind', '0.0.0.0:8000', 'wallet_project.wsgi:application']

