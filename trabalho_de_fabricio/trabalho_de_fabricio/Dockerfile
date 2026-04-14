FROM python:3.11

WORKDIR /project

COPY requirements.txt /project/requirements.txt
RUN pip install --no-cache-dir -r /project/requirements.txt

COPY ./app /project/app

WORKDIR /project/app

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
