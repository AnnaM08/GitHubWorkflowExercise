FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY processor.py .

EXPOSE 5010

CMD ["python", "processor.py"]