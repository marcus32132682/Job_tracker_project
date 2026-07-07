from pydantic import BaseModel, ConfigDict
from datetime import date
from typing import Optional

class ApplicationCreate(BaseModel):
    company: str
    role: str
    status: str
    date_applied: date
    notes: Optional[str] = None
    


class ApplicationOut(BaseModel):
    id : int
    company: str
    role: str
    status: str
    date_applied: date
    notes: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class ApplicationUpdate(BaseModel):
    company: Optional[str] = None
    role: Optional[str] = None
    status: Optional[str] = None
    Date_applied: Optional[date] = None
    notes: Optional[str] = None
