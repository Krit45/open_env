FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 7860
ENV API_BASE_URL=https://api.openai.com/v1 \
    MODEL_NAME=gpt-4o-mini
CMD ["python", "app.py", "--server-name", "0.0.0.0"]
