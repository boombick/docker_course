# ПРОБЛЕМА: используется полный образ python:3.11 вместо slim/alpine.
# В образе остаются gcc, build-essential и другие build-зависимости.
# Размер образа ~900 МБ вместо ~150 МБ.
FROM python:3.11
WORKDIR /app

# ПРОБЛЕМА: COPY . . выполняется до pip install.
# При любом изменении кода pip install запускается заново — слой кэша не используется.
COPY . .
RUN pip install --no-cache-dir -r requirements.txt

RUN adduser --disabled-password --gecos "" appuser
USER appuser

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
