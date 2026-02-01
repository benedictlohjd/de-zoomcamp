FROM python:3.13.11-slim

# Copy uv from docker image that contains uv and put it in /bin/
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/


RUN pip install pandas pyarrow

WORKDIR /code
ENV PATH="/code/.venv/bin:$PATH"

COPY pyproject.toml .python-version uv.lock ./
# Install dependencies from uv.lock
RUN uv sync --locked

# Copy from host system to the image
COPY ingest_data.py .

ENTRYPOINT ["python", "ingest_data.py"]