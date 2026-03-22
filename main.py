from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional
import json
import os
import uuid
from datetime import datetime

app = FastAPI(title="Notes App API")

import tempfile
NOTES_FILE = os.path.join(os.environ.get("NOTES_DIR", "."), "notes.json")

def load_notes():
    if not os.path.exists(NOTES_FILE):
        return {}
    with open(NOTES_FILE, "r") as f:
        return json.load(f)

def save_notes(notes):
    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f, indent=2)

class NoteCreate(BaseModel):
    title: str
    content: str
    color: Optional[str] = "#ffffff"

class NoteUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    color: Optional[str] = None

# --- API Routes ---

@app.get("/api/notes")
def get_notes():
    notes = load_notes()
    return list(notes.values())

@app.post("/api/notes", status_code=201)
def create_note(note: NoteCreate):
    notes = load_notes()
    note_id = str(uuid.uuid4())
    new_note = {
        "id": note_id,
        "title": note.title,
        "content": note.content,
        "color": note.color,
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat(),
    }
    notes[note_id] = new_note
    save_notes(notes)
    return new_note

@app.get("/api/notes/{note_id}")
def get_note(note_id: str):
    notes = load_notes()
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    return notes[note_id]

@app.put("/api/notes/{note_id}")
def update_note(note_id: str, update: NoteUpdate):
    notes = load_notes()
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    note = notes[note_id]
    if update.title is not None:
        note["title"] = update.title
    if update.content is not None:
        note["content"] = update.content
    if update.color is not None:
        note["color"] = update.color
    note["updated_at"] = datetime.now().isoformat()
    notes[note_id] = note
    save_notes(notes)
    return note

@app.delete("/api/notes/{note_id}")
def delete_note(note_id: str):
    notes = load_notes()
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    del notes[note_id]
    save_notes(notes)
    return {"message": "Note deleted"}

# --- Serve Frontend ---
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def serve_index():
    return FileResponse("static/index.html")
