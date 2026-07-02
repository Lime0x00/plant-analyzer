from fastapi import APIRouter, File, UploadFile
from app.features.classification.service import ClassificationService
from app.common.responses import success_response, error_response

router = APIRouter(tags=["Classification"])

@router.post("/classify")
async def classify_plant(image: UploadFile = File(...)):
    if not image.content_type.startswith("image/"):
        return error_response(
            status_code=400,
            error_code="INVALID_FILE_TYPE",
            message="Uploaded file must be an image.",
            error_text="Bad Request",
        )

    try:
        contents = await image.read()
        predictions = ClassificationService.classify_plant(contents)
        return success_response(
            message="Plant species classification completed successfully.",
            data=predictions
        )
    except Exception as e:
        return error_response(
            status_code=500,
            error_code="INTERNAL_SERVER_ERROR",
            message="An unexpected error occurred during model inference.",
            error_text="Internal Server Error",
            details={"detail": str(e)},
        )
