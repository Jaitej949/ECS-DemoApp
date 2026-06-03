FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install gunicorn

COPY . .

EXPOSE 6000

# Use gunicorn instead of Flask dev server
CMD ["gunicorn", "--bind", "0.0.0.0:6000", "--workers", "2", "app:app"]