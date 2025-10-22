FROM python:3.11-slim

WORKDIR /app

# Install required packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Create data directory and add files
RUN mkdir -p /app/data && \
    echo "This is a sample text file." > /app/data/sample.txt && \
    echo "Another document for testing." > /app/data/document.txt && \
    echo "42BCN{c0mm4nd_1nj3ct10n_m4st3r_42}" > /app/data/secret_flag.txt && \
    echo "Binary data simulation" > /app/data/image.png

# Copy application files
COPY . .

EXPOSE 8087

ENV FLASK_ENV=production
ENV PYTHONDONTWRITEBYTECODE=1

CMD ["python", "app.py"]
