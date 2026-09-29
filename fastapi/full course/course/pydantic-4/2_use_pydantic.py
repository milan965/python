from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional

class Patient(BaseModel):
    name: str = Field(
        max_length=50,
        title='Name of the patient',
        description='give the name of the patient in less than 50 chars',
        examples=['milan', 'mansi']
    )
    email: EmailStr
    linkdin_url: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: float = Field(gt=0)
    married: Optional[bool] = Field(default=None, description='Is the patient married or not')
    allergies: Optional[List[str]] = Field(default=None, max_length=5)
    contact_details: Dict[str, str]

def insert_patient(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("inserted")

patient_info = {
    'name': 'hardik',
    'email': 'abc@gmail.com',
    'linkdin_url': 'https://www.linkedin.com',  # FIXED
    'age': 29,
    'weight': 75.50,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {
        'email': 'hardik@gmail.com',
        'phone': '2345678900'
    }
}

patient1 = Patient(**patient_info)

insert_patient(patient1)