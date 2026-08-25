from fastapi import APIRouter
from app.shared.schemas import SimpleResponse

router = APIRouter(
    tags=["Health API"]
)

@router.get("/health", status_code=200, response_model=SimpleResponse)
async def health_check():
    return SimpleResponse(message="UP")