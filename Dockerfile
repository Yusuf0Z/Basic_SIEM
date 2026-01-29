FROM python:3.9-slim
WORKDIR /app
RUN pip install --no-cache-dir pyyaml
COPY . .
RUN mkdir -p /host/logs /host/var/log
ENV PYTHONUNBUFFERED=1
CMD ["python", "main.py"]