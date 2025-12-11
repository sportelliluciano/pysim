FROM python:3.12-alpine

RUN pip install poetry

ENV POETRY_VIRTUALENVS_CREATE=false

WORKDIR /app
COPY . .
RUN poetry install

CMD ["python", "-m", "pysim"]
