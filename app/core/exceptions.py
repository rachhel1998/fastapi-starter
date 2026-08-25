from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

app = FastAPI()

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
):
    errors = exc.errors()

    # Malformed JSON
    if any(error.get("type") == "json_invalid" for error in errors):
        return JSONResponse(
            status_code=400,
            content={
                "code": "BAD_REQUEST",
                "message": "Malformed JSON request",
                "fields": {},
            },
        )

    # Pydantic validation
    fields = {}

    for error in errors:
        loc = error.get("loc", ())
        field = ".".join(str(item) for item in loc[1:])

        if field:
            fields[field] = error.get("msg", "Invalid value")

    return JSONResponse(
        status_code=422,
        content={
            "code": "VALIDATION_ERROR",
            "message": "Request validation failed",
            "fields": fields,
        },
    )