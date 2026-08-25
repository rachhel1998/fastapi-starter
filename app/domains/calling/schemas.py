from pydantic import BaseModel, model_validator
from typing import Optional
from enum import Enum

class InitiateCallRequest(BaseModel):
    leadNumber: str
    leadName: str