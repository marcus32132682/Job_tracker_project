from pydantic import BaseModel, ConfigDict

from app.schemas.application import ApplicationOut


class UserCreate(BaseModel):
    email: str
    password: str


class UserOut(BaseModel):
    id: int
    email: str
    applications: list[ApplicationOut] = []
    model_config = ConfigDict(from_attributes=True)


class UserLogin(BaseModel):
    email: str
    password: str
