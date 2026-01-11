FROM python:3.11-slim
WORKDIR /app

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir poetry

COPY pyproject.toml /app/pyproject.toml
COPY src /app/src

RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi --only main

EXPOSE 8000
CMD ["uvicorn", "taskhub_api.main:app", "--host", "0.0.0.0", "--port", "8000"]
