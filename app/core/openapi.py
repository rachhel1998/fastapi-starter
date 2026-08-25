from fastapi.openapi.utils import get_openapi
from app.shared.schemas import ValidationErrorResponse


def custom_openapi(app):
    if app.openapi_schema:
        return app.openapi_schema

    schema = get_openapi(
        title="Fast API Starter",
        version="1.0.0",
        routes=app.routes,
    )

    # Add custom validation response schema
    schema.setdefault("components", {}).setdefault("schemas", {})[
        "ValidationErrorResponse"
    ] = ValidationErrorResponse.model_json_schema()

    # Replace default 422 response
    for path_item in schema["paths"].values():
        for operation in path_item.values():
            if not isinstance(operation, dict):
                continue

            responses = operation.get("responses", {})

            if "422" in responses:
                responses["422"] = {
                    "description": "Validation Error",
                    "content": {
                        "application/json": {
                            "schema": {
                                "$ref": "#/components/schemas/ValidationErrorResponse"
                            }
                        }
                    },
                }

    # Remove FastAPI's default validation schemas
    schemas = schema.get("components", {}).get("schemas", {})

    schemas.pop("HTTPValidationError", None)
    schemas.pop("ValidationError", None)

    app.openapi_schema = schema

    return schema
