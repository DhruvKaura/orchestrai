from pydantic import BaseModel
from typing import Optional

class JobCreate(BaseModel):
    prompt: str


class JobResponse(BaseModel):
    id: int
    prompt: str
    status: str
    result: Optional[str] = None  

    class Config:
        from_attributes = True