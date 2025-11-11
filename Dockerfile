FROM python:3.9-slim

COPY requirements.txt C:\Users\S01903\Desktop\DEVOPS-FINAL\requirements.txt
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000
