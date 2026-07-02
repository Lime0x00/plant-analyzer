from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.config.settings import settings
from app.infrastructure.yolo_engine import yolo_engine
from app.common.responses import error_response, success_response
from app.features.classification.router import router as classification_router
from app.features.detection.router import router as detection_router

app = FastAPI(
    title="Plantera ML Service",
    description="Microservice for plant classification and object detection using YOLO models.",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Exception Handlers for Unified Error Responses
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return error_response(
        status_code=exc.status_code,
        error_code="HTTP_EXCEPTION",
        message=exc.detail,
        error_text="Bad Request" if exc.status_code == 400 else "Error"
    )

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    return error_response(
        status_code=500,
        error_code="INTERNAL_SERVER_ERROR",
        message=str(exc),
        error_text="Internal Server Error"
    )

# Model initialization on startup
@app.on_event("startup")
def startup_event():
    yolo_engine.initialize()

# Base routes
@app.get("/v1")
def hello_world():
    return success_response("Hello There, I'm On the Line", data={})

@app.get("/v1/health")
def health_check():
    models_loaded = yolo_engine.yolo_model is not None and yolo_engine.plant_model is not None
    return success_response(
        message="Health check passed",
        data={
            "status": "healthy" if models_loaded else "unhealthy",
            "models_loaded": models_loaded
        }
    )

# Mount feature routers with version prefix
app.include_router(classification_router, prefix="/v1")
app.include_router(detection_router, prefix="/v1")
