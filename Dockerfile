FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    HOST=0.0.0.0 \
    CHC_V2_RESULTS=/app/outputs/chc_v2/pilot

COPY requirements_deploy.txt ./
RUN pip install --no-cache-dir -r requirements_deploy.txt

COPY app.py ./
COPY configs ./configs
COPY models ./models
COPY src ./src
COPY chc ./chc
COPY outputs/chc_v2/pilot ./outputs/chc_v2/pilot

EXPOSE 7860 8765

CMD ["sh", "-c", "python app.py --host 0.0.0.0 --port ${PORT:-7860}"]
