FROM python:3.11-slim

# -------------------- Environment --------------------
ENV TZ=UTC
WORKDIR /app

# -------------------- System Dependencies --------------------
RUN apt-get update && \
    apt-get install -y cron tzdata && \
    rm -rf /var/lib/apt/lists/*

# -------------------- Python Dependencies --------------------
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# -------------------- Copy Application Code --------------------
COPY app/ app/
COPY scripts/ scripts/
COPY cron/ cron/
COPY student_private.pem .
COPY student_public.pem .
COPY instructor_public.pem .

# -------------------- Cron Setup --------------------
RUN chmod 0644 cron/2fa-cron && \
    crontab cron/2fa-cron

# -------------------- Persistent Volumes --------------------
RUN mkdir -p /data /cron && chmod 755 /data /cron
VOLUME ["/data", "/cron"]

# -------------------- Networking --------------------
EXPOSE 8080

# -------------------- Start Services --------------------
CMD service cron start && uvicorn app.main:app --host 0.0.0.0 --port 8080

