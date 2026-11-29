from pydantic import BaseModel, ConfigDict
from typing import Optional

class EnvironmentVariableCreate(BaseModel):
    key: str
    value: str
    is_secret: Optional[bool] = False
    env: str

class EnvironmentVariableResponse(BaseModel):
    id: int
    key: str
    is_secret: bool
    value: str

    model_config = ConfigDict(from_attributes=True)


    