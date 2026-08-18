from pydantic import BaseModel
from typing import Optional

class LoginRequest(BaseModel):
    username: str
    password: str

class ResourceCreate(BaseModel):
    title: str
    description: str
    url: str
    is_published: Optional[bool] = False