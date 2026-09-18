FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY novelreader/ novelreader/

ENV NOVELREADER_DATA=/data
VOLUME /data
EXPOSE 5678

CMD ["python", "-m", "novelreader.server", "--host", "0.0.0.0", "--port", "5678", "--no-browser"]
