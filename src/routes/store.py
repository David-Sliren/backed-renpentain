from fastapi import APIRouter, HTTPException

from schemas.store import Store_schema

store_router = APIRouter(prefix="/store", tags=["store"])


store_list: list[Store_schema] = []


@store_router.get("/")
async def all_stores():
    return store_list


@store_router.get("/{id}")
async def store(id: int):

    for store_unique in store_list:
        if store_unique.id == id:
            return store_unique

    raise HTTPException(status_code=400, detail="store no found")


@store_router.post("/", status_code=201)
async def create_store(store: Store_schema):

    for storn in store_list:
        if store.id == storn.id:
            raise HTTPException(status_code=400, detail="store registered")

    store_list.append(store)

    return store
