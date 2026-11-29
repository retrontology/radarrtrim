# radarrtrim: the two scripts plus supercronic to run them on a schedule.
# Settings come from environment variables (see README); the schedule is a
# crontab file mounted at /app/crontab:
#   docker run --env-file radarrtrim.env -v ./crontab:/app/crontab:ro IMAGE
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY run.py radarr_client.py ./

# supercronic: cron runner made for containers (checksum-pinned).
ADD --chmod=755 --checksum=sha256:cc232108374e8e2b537045f2d5eaa1229f619db314c3ba6a14d38b35dc0aa123 \
    https://github.com/aptible/supercronic/releases/download/v0.2.51/supercronic-linux-amd64 \
    /usr/local/bin/supercronic

CMD ["supercronic", "/app/crontab"]
