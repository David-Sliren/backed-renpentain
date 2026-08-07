from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.core.db.client import client, init_db
from src.features.store.routes import store_router


@asynccontextmanager
async def lifeSpan(app: FastAPI):
    await init_db()

    print("🚀 init database")
    yield

    await client.close()
    print("🔒 close database")


app = FastAPI(lifespan=lifeSpan)

app.include_router(store_router)


@app.get("/")
async def get_all():
    return {"message": "¡Hello World!"}
