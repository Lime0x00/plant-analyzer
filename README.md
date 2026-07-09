# Plantera Plant Analyzer

ML microservice for plant species classification and disease detection using YOLO models.

## Quick Start (Docker Standalone)

```bash
# From apps/plant-analyzer/
docker compose -f compose.yml up -d --build
```

Available at `http://localhost:5000`. Swagger UI at `http://localhost:5000/docs`.

Dev mode:
```bash
docker compose -f compose.yml -f compose.override.yml up -d --build
```
Available at `http://localhost:5001`.

## Running Locally (Without Docker)

### 1. Create Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run

```bash
uvicorn app.main:app --host 0.0.0.0 --port 5000 --reload
```

Service at `http://localhost:5000`.

### Health Check

```bash
curl http://localhost:5000/v1/health
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `ML_HOST` | `0.0.0.0` | Bind address |
| `ML_PORT` | `5000` | Service port |

## Tech Stack

- **Framework**: FastAPI (Python 3.10+)
- **ML**: PyTorch, YOLOv8
- **Image Processing**: OpenCV
- **Server**: Uvicorn

## Docker Image

The Dockerfile installs PyTorch CPU-only (~1.7GB smaller than GPU). Requires OpenCV system libraries (`libgl1`, `libglib2.0-0`).
