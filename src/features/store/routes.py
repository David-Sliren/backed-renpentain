from beanie import PydanticObjectId
from fastapi import APIRouter, HTTPException

from src.features.store.models import Store
from src.features.store.schemas import StoreCreate, StoreResponse

store_router = APIRouter(prefix="/store", tags=["store"])


@store_router.get("/", response_model=list[StoreResponse])
async def all_stores():
    return await Store.find().to_list(length=20)


@store_router.get("/{id}", response_model=StoreResponse)
async def store(id: PydanticObjectId):
    store_data = await Store.get(id)

    if not store_data:
        raise HTTPException(status_code=404, detail="store not found")

    return store_data


@store_router.post("/", response_model=StoreResponse, status_code=201)
async def create_store(store: StoreCreate):
    new_store = Store(**store.model_dump())
    store_created = await new_store.insert()

    return store_created
