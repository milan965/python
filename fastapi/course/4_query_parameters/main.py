#pip install fastapi
#pip install uvicorn

#run server
# uvicorn main:app --reload

#open swagger
# http://127.0.0.1:8000/docs


from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{user_id}")
def users(user_id:int):
    return {
        "user_id":user_id
    }