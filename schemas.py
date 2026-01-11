from pydantic import BaseModel
from typing import Optional

class RequestCreate(BaseModel):
    objectName: str
    objectType: str
    address: str
    area: Optional[str] = None
    goal: str
    urgency: str
    notes: Optional[str] = None
    contactName: str
    contact: str
