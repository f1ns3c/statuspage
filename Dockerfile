FROM python:3.13-alpine
WORKDIR /app

RUN adduser -D ops_docker_container

COPY mini-web-app.py .

USER ops_docker_container

ENV DOCKER_PATH="/app/status.json"
ENV APP_PORT="8080"
ENV APP_HOST="0.0.0.0"

CMD ["python3", "mini-web-app.py"]
