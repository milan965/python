#pip install fastapi
#pip install uvicorn

#run server
# uvicorn main:app --reload

#open swagger
# http://127.0.0.1:8000/docs


from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def hello():
    return {
        "message":"Home Page"
    }

@app.get('/about')
def about():
    return {
        "message":"About Page"
    }

@app.get('/users')
def users():
    return {
        "message":"Users page",
        "usersdata" : ["Mansi","Harshiv","Jay","Milan"]
    }