FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY shared ./shared
COPY modules/affiliate_content ./modules/affiliate_content
COPY modules/__init__.py ./modules/__init__.py

ENV PYTHONUNBUFFERED=1

CMD ["python", "-m", "modules.affiliate_content.main"]
