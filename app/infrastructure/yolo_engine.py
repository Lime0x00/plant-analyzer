import torch
from ultralytics import YOLO
from app.config.settings import settings

class YOLOEngine:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(YOLOEngine, cls).__new__(cls)
            cls._instance.yolo_model = None
            cls._instance.plant_model = None
        return cls._instance

    def initialize(self):
        # Limit CPU thread count to prevent context thrashing on VPS
        torch.set_num_threads(settings.NUM_THREADS)
        
        print(f"[INFO] Loading detection model from {settings.YOLO_MODEL_PATH}...")
        self.yolo_model = YOLO(settings.YOLO_MODEL_PATH)
        
        print(f"[INFO] Loading classification model from {settings.PLANT_MODEL_PATH}...")
        self.plant_model = YOLO(settings.PLANT_MODEL_PATH)
        
        print("[INFO] YOLO engine initialized successfully.")

    def run_detection(self, img):
        if self.yolo_model is None:
            raise RuntimeError("Detection model has not been initialized.")
        return self.yolo_model(img)[0]

    def run_classification(self, img):
        if self.plant_model is None:
            raise RuntimeError("Classification model has not been initialized.")
        return self.plant_model(img, verbose=False)[0]

yolo_engine = YOLOEngine()
