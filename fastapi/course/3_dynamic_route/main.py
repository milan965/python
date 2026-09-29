#pip install fastapi
#pip install uvicorn

#run server
# uvicorn main:app --reload

#open swagger
# http://127.0.0.1:8000/docs


from fastapi import FastAPI

app = FastAPI()

@app.get('/users')
def get_users(name : str = None):
    return {"Name":name}

@app.get('/products')
def get_users(limit : int = 10):
    return {"Limit":limit}