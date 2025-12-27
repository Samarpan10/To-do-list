from database import Base , engine, sessionLocal
from models import Note

Base.metadata.create_all(bind=engine)

db = sessionLocal()
new_note = Note(title= "Buy milk" , content = "Go to the store")

db.add(new_note)
db.commit()
db.refresh(new_note)

print("Inserted note with an id : ", new_note.title)