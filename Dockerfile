FROM python:3.12-slim AS base
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .

FROM base AS test
RUN pip install --no-cache-dir pytest
COPY test_main.py .
RUN python -m pytest

FROM base
CMD ["fastapi", "run", "main.py", "--port", "8000"]