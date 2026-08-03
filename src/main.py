from fastapi import FastAPI

from routes.store import store_router

app = FastAPI()

app.include_router(store_router)


@app.get("/")
async def get_all():
    return {"message": "¡Hello World!"}
