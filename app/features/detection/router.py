from fastapi import APIRouter, File, UploadFile
from app.features.detection.service import DetectionService
from app.common.responses import success_response, error_response

router = APIRouter(tags=["Detection"])

@router.post("/diagnose")
async def diagnose_plant(image: UploadFile = File(...)):
    if not image.content_type.startswith("image/"):
        return error_response(
            status_code=400,
            error_code="INVALID_FILE_TYPE",
            message="Uploaded file must be an image.",
            error_text="Bad Request",
        )

    try:
        contents = await image.read()
        predictions = DetectionService.detect_objects(contents)
        return success_response(
            message="Plant disease detection completed successfully.",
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
