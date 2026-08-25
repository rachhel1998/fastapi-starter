from fastapi import APIRouter, Depends

from .service import CallingService
from .schemas import InitiateCallRequest
from app.shared.schemas import SimpleResponse

router = APIRouter(
    prefix="/api/v1/calling",
    tags=["Handle the calling to lead"]
)

def get_service() -> CallingService:
    return CallingService()

@router.post("/start", status_code=200, response_model=SimpleResponse)
async def start_calling(request: InitiateCallRequest, service: CallingService = Depends(get_service)):
    return await service.test(request)