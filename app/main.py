from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from app.core.openapi import custom_openapi
from app.core.exceptions import validation_exception_handler
from app.domains.health.router import router as health_router
from app.domains.calling.router import router as calling_router

app = FastAPI()

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler,
)

app.include_router(health_router)
app.include_router(calling_router)

app.openapi = lambda: custom_openapi(app)