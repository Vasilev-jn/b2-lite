from typing import Any
from pydantic import BaseModel, Field, ConfigDict

class EventCreate(BaseModel):
    event_id: str = Field(min_length=1, max_length=128)
    type: str = Field(min_length=1, max_length=64)
    payload: dict[str, Any]

class EventResponse(BaseModel):
    event_id: str
    type: str
    payload: dict[str, Any]
    status: str

    model_config = ConfigDict(from_attributes=True)
    
