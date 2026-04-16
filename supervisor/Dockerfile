FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY shared ./shared
COPY supervisor ./supervisor
COPY modules ./modules

ENV PYTHONUNBUFFERED=1

CMD ["python", "-m", "supervisor.schedules"]
