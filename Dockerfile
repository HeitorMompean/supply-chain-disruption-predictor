FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install streamlit

COPY src/ ./src/

EXPOSE 8000

# Create a non-root user
RUN useradd --create-home --shell /bin/bash appuser
USER appuser
WORKDIR /home/appuser

# Copy the application
COPY --chown=appuser:appuser . /home/appuser/app

CMD ["uvicorn", "app.src.api:app", "--host", "0.0.0.0", "--port", "8000"]