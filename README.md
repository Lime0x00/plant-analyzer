# Plantera Plant Analyzer Service

Internal microservice for plant classification and object detection using YOLO models.

---

## Running with Docker (Recommended)

### Development Mode with Hot Reload

```bash
# From the root directory, build and start
docker compose -f docker-compose.yml -f docker-compose.dev.yml build plant-analyzer
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d plant-analyzer

# View logs
docker compose logs -f plant-analyzer

# Stop
docker compose stop plant-analyzer
```

The service will be available at http://localhost:5000 with hot-reload enabled.

### Production Mode

```bash
# Build optimized image
docker compose -f docker-compose.yml -f docker-compose.prod.yml build plant-analyzer

# Start
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d plant-analyzer
```

The service will be available at http://localhost:5000.

---

## API Documentation

Interactive Swagger UI is available at:

- **Development**: http://localhost:5000/docs
- **Production**: http://localhost:5000/docs

### Health Check

```bash
curl http://localhost:5000/v1/health
```

---

## Running Locally (Without Docker)

### 1. Create Virtual Environment

```bash
python3 -m venv .venv
```

### 2. Activate Virtual Environment

- Linux/macOS:
  ```bash
  source .venv/bin/activate
  ```
- Windows (Git Bash):
  ```bash
  source .venv/Scripts/activate
  ```
- Windows (CMD):
  ```cmd
  .venv\Scripts\activate.bat
  ```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Service

```bash
uvicorn app.main:app --host 127.0.0.1 --port 5000 --reload
```

The service will be available at http://127.0.0.1:5000.

---

## Tech Stack

- **Framework**: FastAPI (Python 3.10+)
- **ML Models**: PyTorch, YOLOv8
- **Image Processing**: OpenCV
- **Server**: Uvicorn

---

## Environment Variables

```env
ML_HOST=0.0.0.0
ML_PORT=5000
```

---

## Docker Image Details

The Dockerfile installs PyTorch CPU-only version to keep the image size smaller (~1.7GB savings vs GPU version).

Build context: `apps/plant-analyzer`

Requires OpenCV system libraries: `libgl1`, `libglib2.0-0`