FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml /app/
COPY src /app/src
RUN pip install -e .
CMD ["python", "-m", "ars.cli", "--q", "Compare LangGraph vs AutoGen"]
