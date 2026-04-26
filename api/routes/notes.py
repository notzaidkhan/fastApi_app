from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from schemas.note import Note
from models.note import NoteDB
from db.deps import get_db

router = APIRouter()

@router.post("/")
async def create_notes(note: Note, db: AsyncSession = Depends(get_db)):
    db_note = NoteDB(title=note.title, content=note.content)
    db.add(db_note)
    await db.commit()
    await db.refresh(db_note)
    return db_note

@router.get("/")
async def get_notes(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(NoteDB))
    return result.scalars().all()