from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session 
from database import sessionLocal, engine, Base
from models import Note
from pydantic import BaseModel

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally: 
        db.close()

class NoteCreate(BaseModel):
    title : str
    content : str

@app.post("/notes/")
def create_note(note : NoteCreate, db : Session = Depends(get_db)):
    new_note = Note (title = note.title, content = note.content)
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return{"id": new_note.id, "title" : new_note.tittle, "content" : new_note.cotent }

@app.get("/notes")
def get_notes (db: Session = Depends(get_db)):
    notes = db.query(Note).all
    return notes
