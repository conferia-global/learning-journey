FROM python:3.11-slim
WORKDIR /app
COPY workflow.py .
RUN pip install --no-cache-dir temporalio
CMD ["python", "workflow.py"]
