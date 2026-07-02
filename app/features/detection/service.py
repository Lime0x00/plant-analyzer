import io
from PIL import Image
from app.infrastructure.yolo_engine import yolo_engine

DISEASE_TRANSLATIONS = {
    "bercak_daun": "Leaf Spot",
    "defisiensi_kalsium": "calcium deficiency",
    "hangus_daun": "scorched leaves",
    "hawar_daun": "leaf blight",
    "mosaik_vena_kuning": "yellow vein mosaic",
    "virus_kuning_keriting": "curly yellow virus"
}

class DetectionService:
    @staticmethod
    def detect_objects(image_bytes: bytes) -> dict:
        img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
        img = img.resize((800, 800))
        
        results = yolo_engine.run_detection(img)
        
        grouped: dict[str, list[dict]] = {}
        for box in results.boxes:
            class_id = int(box.cls[0].item())
            confidence = float(box.conf[0].item())
            
            # Use xyxyn for normalized coordinates [0.0, 1.0]
            bbox = [round(float(b), 4) for b in box.xyxyn[0].tolist()]
            
            raw_class = results.names.get(class_id, str(class_id))
            translated_class = DISEASE_TRANSLATIONS.get(raw_class, raw_class)

            grouped.setdefault(translated_class, []).append({
                "confidence": round(confidence, 2),
                "bbox": bbox
            })

        return {
            "detections": [
                {"class": class_name, "instances": instances}
                for class_name, instances in grouped.items()
            ]
        }
