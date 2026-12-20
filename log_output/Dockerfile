FROM python:3.13-slim

# Don't write .pyc files; send output straight to the container log.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY string_generator.py .

# Run as an unprivileged user.
RUN useradd --create-home --uid 10001 appuser
USER appuser

# Exec form so the app is PID 1 and receives SIGTERM/SIGINT from `docker stop`.
STOPSIGNAL SIGINT
CMD ["python", "string_generator.py"]
