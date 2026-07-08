from pydantic import BaseModel, Field
from typing import Generic, TypeVar, Any


T = TypeVar("T")

class RespondModelAPI(BaseModel, Generic[T]):
    status_code: int 
    message: str
    data: T | None = Field(default=None)
    error: str | list[dict[str, Any]] | None = Field(default=None)
    timestamp: str 
    path: str  