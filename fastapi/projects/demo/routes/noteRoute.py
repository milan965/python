from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from config.db import conn

note = APIRouter()

templates = Jinja2Templates(directory="templates")

# database
db = conn.notes
collection = db.notes


@note.get("/", response_class=HTMLResponse)
async def read_item(request: Request):

    docs = collection.find()
    notes = []

    for doc in docs:
        notes.append({
            "id": str(doc["_id"]),
            "title": doc["title"],
            "desc": doc["desc"]
        })

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "notes": notes
        }
    )


@note.post("/addnote")
async def create_note(request: Request):

    form = await request.form()

    note_data = {
        "title": form.get("title"),
        "desc": form.get("desc")
    }

    collection.insert_one(note_data)

    return RedirectResponse("/", status_code=303)