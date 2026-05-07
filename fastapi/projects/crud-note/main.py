# note crud app
# install this module
# pip install fastapi uvicorn jinja2 pymongo python-multipart
# server start write this code terminal fastapi dev

from fastapi import FastAPI
from routes.noteRoute import router

app = FastAPI()

app.include_router(router)  
  
