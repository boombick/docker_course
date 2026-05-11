FROM python:3.11 AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /install /usr/local
COPY . .

# ИСПРАВЛЕНО: убран ENV SECRET_KEY — секреты не должны быть запечены в образ.
# SECRET_KEY передаётся через environment в docker-compose.yml из .env файла.

# ИСПРАВЛЕНО: создан непривилегированный пользователь, процесс не работает от root.
RUN adduser --disabled-password --gecos "" appuser
USER appuser

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
