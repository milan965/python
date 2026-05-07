# install this module
# pip install fastapi uvicorn
# server start write this code terminal fastapi dev

from fastapi import FastAPI,HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field,computed_field
from typing import Annotated, Literal

import json

app = FastAPI()

class Patient(BaseModel):
    id:Annotated[str,Field(...,description='Patient id',examples=['POO1'])]
    name:Annotated[str, Field(...,description='Name of patient')]
    city:Annotated[str, Field(...,description='Patient city name')]
    age:Annotated[int,Field(...,gt=0,lt=120,description='Age of patient')]
    gender:Annotated[Literal['male','female','others'],Field(...,description='Gender of patient')]
    height:Annotated[float,Field(...,gt=0,description='Height of the patient')]
    weight:Annotated[float,Field(...,gt=0,description='Weight of the patient')]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return 'Underweight'
        
        elif self.bmi < 25:
            return 'Normal'
        
        elif self.bmi < 30:
            return 'Normal'
        
        else:
            return 'Obese'


def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
    return data

def save_data(data):
    with open('patients.json','w') as f:
        json.dump(data,f)

        

@app.post('/create')
def create_patient(patient:Patient):

    # load existing data
    data = load_data()

    #check if the patient already exists
    if patient.id in data:
        raise HTTPException(status_code=400,detail='Patient already exists')
    
    #new patient add to the database
    data[patient.id] = patient.model_dump(exclude=['id'])

    # save into the json file
    save_data(data)
    return JSONResponse(status_code=201,content={'message':'patient create successfully'})
    

