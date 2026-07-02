from datetime import datetime, timezone
from fastapi.responses import JSONResponse
from typing import Any

def success_response(message: str, data: Any = None) -> dict:
    response = {
        "success": True,
        "message": message,
        "timestamp": datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
    }
    if data is not None:
        response["data"] = data
    return response

def error_response(status_code: int, error_code: str, message: str, error_text: str, details: dict = None) -> JSONResponse:
    """
    Returns a standardized JSONResponse using the generic ErrorResponse envelope.
    """
    return JSONResponse(
        status_code=status_code,
        content={
            "success": False,
            "errorCode": error_code,
            "message": message,
            "error": error_text,
            "details": details or {}
        }
    )
