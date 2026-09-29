# install this module
# pip install fastapi uvicorn
# server start write this code terminal fastapi dev

from fastapi import FastAPI

import json

app = FastAPI()


def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
    return data

@app.get("/")
def hello():
    return {'message':'welcome'}

@app.get('/view')
def view():
    data = load_data()

    return data

        