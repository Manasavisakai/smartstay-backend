from pydantic import BaseModel
from enum import Enum
from typing import Optional

class ComplaintStatus(str, Enum):
    pending = "pending"
    in_progress = "in progress"
    resolved = "resolved"

class ComplaintBase(BaseModel):
    title: str
    description: str
    userId: int
    image: Optional[str] = None

class ComplaintCreate(ComplaintBase):
    pass

class ComplaintUpdateStatus(BaseModel):
    status: ComplaintStatus

class ComplaintResponse(ComplaintBase):
    id: int
    status: ComplaintStatus

    class Config:
        from_attributes = True
