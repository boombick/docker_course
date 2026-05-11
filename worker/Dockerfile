# ИСПРАВЛЕНО: multistage-сборка с python:3.11-slim в final stage.
FROM python:3.11 AS builder
WORKDIR /app

# ИСПРАВЛЕНО: правильный порядок — requirements.txt → pip install → код.
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /install /usr/local
COPY . .

RUN adduser --disabled-password --gecos "" appuser
USER appuser

CMD ["python", "worker.py"]
