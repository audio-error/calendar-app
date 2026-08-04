# syntax=docker/dockerfile:1

FROM python:3
WORKDIR /app
# Set environment variables (Best Practice: keeps Python from buffering stdout)
ENV PYTHONUNBUFFERED=1

RUN pip install --upgrade pip
# Install dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python3", "app.py"]
EXPOSE 8080