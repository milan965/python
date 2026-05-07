# install this module
# pip install fastapi uvicorn
# server start write this code terminal fastapi dev

from fastapi import FastAPI

app = FastAPI();

# create end point
@app.get('/')
def hello():
    return {'message':'hello'}

@app.get('/about')
def about():
    return {'message':'about page'}