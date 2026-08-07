from typing import Any

from beanie import init_beanie
from pymongo import AsyncMongoClient

from src.features.store.models import Articles, Store

client: AsyncMongoClient[dict[str, Any]] = AsyncMongoClient(
    "mongodb://localhost:27017/"
)


async def init_db():
    await init_beanie(database=client.first_fastapi, document_models=[Articles, Store])
