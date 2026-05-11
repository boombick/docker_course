FROM python:3.11 AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /install /usr/local
COPY . .

# ПРОБЛЕМА: секрет запечён в слой образа через ENV.
# Значение видно через docker history и остаётся в образе даже если удалить строку позже.
# Правильно: убрать ENV SECRET_KEY из Dockerfile, передавать через environment в compose.
ENV SECRET_KEY=hardcoded-secret-do-not-use

# ПРОБЛЕМА: нет инструкции USER — процесс работает от root (UID 0).
# Если процесс вырвется из контейнера, он будет root на хосте.
# Правильно: создать непривилегированного пользователя и переключиться на него.
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
