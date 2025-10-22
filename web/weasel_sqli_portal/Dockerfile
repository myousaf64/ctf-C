FROM python:3.11-slim
WORKDIR /app

# only pure-Python deps — keep it small
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# build-time DB init
RUN python init_db.py

EXPOSE 5002
ENV FLASK_ENV=production PYTHONDONTWRITEBYTECODE=1
CMD ["python", "app.py"]
