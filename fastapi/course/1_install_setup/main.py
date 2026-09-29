#pip install fastapi
#pip install uvicorn

#run server
# uvicorn main:app --reload

from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def hello():
    return {"message":"Hello guys"}
