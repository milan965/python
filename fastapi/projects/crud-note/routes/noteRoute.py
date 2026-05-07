from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from database import notes_collection
from schemas.noteSchema import Note

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get('/', response_class=HTMLResponse)
async def home(request: Request):
 
    notes = list(notes_collection.find())

    return templates.TemplateResponse('index.html', {
        "request": request,
        "notes": notes
    })


@router.get("/create", response_class=HTMLResponse)
async def create_page(request: Request):
    return templates.TemplateResponse("create.html", {
        "request": request
    })


@router.post('/create')
async def addNotes(request: Request):

    form = await request.form()

    # Validate with Pydantic
    note = Note(
        title=form["title"],
        desc=form["desc"]
    )

    notes_collection.insert_one(note.dict())

    return RedirectResponse("/", status_code=303)



@router.get('/delete/{id}')
async def delete_note(id:str):
    print(id)