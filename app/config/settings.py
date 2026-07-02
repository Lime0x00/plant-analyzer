import os

class Settings:
    PORT: int = int(os.getenv("ML_PORT", 5000))
    HOST: str = os.getenv("ML_HOST", "0.0.0.0")
    
    # Resolve absolute paths
    BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    MODEL_DIR: str = os.path.join(BASE_DIR, "model")
    
    YOLO_MODEL_PATH: str = os.path.join(MODEL_DIR, "plant_disease_detector.pt")
    PLANT_MODEL_PATH: str = os.path.join(MODEL_DIR, "plant_species_classifier.pt")
    
    NUM_THREADS: int = int(os.getenv("ML_NUM_THREADS", 2))
    CORS_ORIGINS: list = ["*"]

settings = Settings()
