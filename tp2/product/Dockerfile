FROM python:3.10

WORKDIR /app

COPY requirement.txt /app/requirement.txt
RUN pip install -r requirement.txt

COPY . /app

CMD ["python", "api.py"]