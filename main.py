from fastapi import FastAPI
from api.routes import notes
from db.database import Base, engine

app = FastAPI()

app.include_router(notes.router, prefix="/notes")

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)