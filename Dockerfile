# Dockerfile - No test code to bake the image
FROM python:3.14-slim

WORKDIR /app

RUN apt-get update && \
    apt-get install -y --no-install-recommends libatomic1 && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN python -m pip install --no-cache-dir --upgrade pip && \
    python -m pip install --no-cache-dir -r requirements.txt && \
    python -m playwright install-deps chromium && \
    rm -rf /var/lib/apt/lists/*

RUN python -m playwright install chromium --only-shell
