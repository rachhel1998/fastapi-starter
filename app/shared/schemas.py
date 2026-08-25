from pydantic import BaseModel, Field


class ValidationErrorResponse(BaseModel):
    code: str = Field(
        default="VALIDATION_ERROR",
        examples=["VALIDATION_ERROR", "BAD_REQUEST"],
    )
    message: str = Field(
        default="Request validation failed",
        examples=["Request validation failed"],
    )
    fields: dict[str, str] = Field(
        default_factory=dict,
        examples=[
            {
                "field 1": "Field required",
                "field 2": "Field required",
            }
        ],
    )

class SimpleResponse(BaseModel):
    message: str

