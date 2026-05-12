from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):

    name : str = Field(max_length=50, title='Name of the patient', description='Enter name of patient under 50 char', examples=['Ayan', 'Suvra', 'Chayan'])
    # Field is used to attach data constraints and metadata

    email : EmailStr

    linked_in : AnyUrl

    age : int = Field(ge=0)

    weight : Annotated[float, Field(gt=0.5, lt=150, strict=True,title='weight of patient', examples=[18])]
    # weight cannot be negetive and surpass 150
    # type conversion is not possible

    height : Annotated[float, Field(gt=0, lt=3, strict=True, title='Height', description='Height of patient in meter', examples=[1.5, 1.72])]

    married : Annotated[Optional[bool], Field(default=False, description='Is the patient married or not')]
    # optional with default value

    allergies : list[str] = Field(max_length=5)

    contact_info : Dict[str, str]


    # applying field_validator on email
    @field_validator('email')
    @classmethod # to acces other attributes form class
    # custome field
    def vlidate_email(cls, user_email):
        valid_domains = ['agemc.ac.in', 'edu.in', 'edu.com']
        value = user_email.split('@')[-1]

        if value not in valid_domains:
            raise ValueError('Not valid domain')

        return user_email
    
    # validator on class
    @model_validator(mode='after') # gets value after type conversion
    def validate_emergency_contact(model):
        if model.age > 60 and 'emergency' not in model.contact_info:
            raise ValueError('Patient older than 60 must have emergency contact')
        return model
    
    # calculate bmi using computed fields
    @computed_field
    def bmi(model) -> float: # return type is float
        # bmi = weight(kg)/height(m)**2
        calculated_bmi = round(model.weight/model.height**2, 2)

        return calculated_bmi

def insert_to_DB(patient : Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.height)
    print(patient.bmi)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_info)


patient1_info = {
    'name' : 'ASB',
    'email' : 'asb@agemc.ac.in',
    'linked_in' : 'https://linkedin.com/3000',
    'age' : 69,
    'weight' : 64,
    'height' : 1.71,
    # 'married' : False,
    'allergies' : ['smoke', 'dust'],
    'contact_info' : {
        'ph' : '191',
        'emergency' : '100'
    }
}
patient1 = Patient(**patient1_info) # unpack the given dict
insert_to_DB(patient1)