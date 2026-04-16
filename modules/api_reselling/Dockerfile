FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY shared ./shared
COPY modules/api_reselling ./modules/api_reselling
COPY modules/__init__.py ./modules/__init__.py

ENV PYTHONUNBUFFERED=1
EXPOSE 8080

CMD ["python", "-m", "modules.api_reselling.main"]
