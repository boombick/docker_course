# ПРОБЛЕМА: используется полный образ python:3.11 вместо slim/alpine.
FROM python:3.11
WORKDIR /app

# ПРОБЛЕМА: COPY . . выполняется до pip install — кэш сломан.
COPY . .
RUN pip install --no-cache-dir -r requirements.txt

RUN adduser --disabled-password --gecos "" appuser
USER appuser

CMD ["python", "worker.py"]
