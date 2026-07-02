import io
from PIL import Image
from app.infrastructure.yolo_engine import yolo_engine

class ClassificationService:
    @staticmethod
    def classify_plant(image_bytes: bytes) -> list:
        img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
        
        results = yolo_engine.run_classification(img)
        
        top5_indices = results.probs.top5
        confidences = results.probs.data.tolist()

        predictions = [
            {
                'class_id': int(i),
                'class_name': results.names[i],
                'confidence': round(confidences[i], 4)
            }
            for i in top5_indices
        ]
        return predictions
