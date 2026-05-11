FROM python:3.11 AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /install /usr/local
COPY . .

# ИСПРАВЛЕНО: worker работает от непривилегированного пользователя, а не от root.
RUN adduser --disabled-password --gecos "" appuser
USER appuser

CMD ["python", "worker.py"]
