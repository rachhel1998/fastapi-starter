from .schemas import InitiateCallRequest
from app.shared.schemas import SimpleResponse

class CallingService:
    async def test(self, req: InitiateCallRequest) -> SimpleResponse:
        print(req)
        return SimpleResponse(message="Thanks for calling")

