from beanie import PydanticObjectId
from pydantic import BaseModel


class StoreCreate(BaseModel):
    name: str


class StoreResponse(BaseModel):
    id: PydanticObjectId
    name: str
