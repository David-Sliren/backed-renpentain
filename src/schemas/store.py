from pydantic import BaseModel


class Articles_schema(BaseModel):
    id: int
    name: str
    count: int
    buy: bool


class Store_schema(BaseModel):
    id: int
    name: str
    articles: list[Articles_schema]
