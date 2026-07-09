# =============================================================================
# DEPI Plant Analyzer (ML Service) Dockerfile
# FastAPI application for plant classification and object detection
# =============================================================================

FROM python:3.10-slim

WORKDIR /app

# Install ONLY the system packages needed by OpenCV/GL
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Pre-install PyTorch CPU-only from official CPU index
# This avoids pip resolving to the GPU-enabled torch (~1.7GB)
RUN pip install --no-cache-dir torch torchvision \
    --index-url https://download.pytorch.org/whl/cpu

# Install remaining Python deps without upgrading torch (keep CPU version)
RUN pip install --no-cache-dir -r requirements.txt --upgrade-strategy only-if-needed

# Copy application code after deps for layer caching
COPY . .

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; o=__import__('os'); urllib.request.urlopen(f'http://127.0.0.1:{o.environ.get(\"ML_PORT\",\"5000\")}/v1/health')" || exit 1

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "5000"]