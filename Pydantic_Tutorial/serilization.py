# export pydantic model as dict or json

from pydantic import BaseModel

class Address(BaseModel):
    
    city : str
    state : str
    pincode : int

class Patient(BaseModel):

    name : str
    age : int
    gender : str
    address : Address
    # nested model

patient_address = {
    'city' : 'Kolkata',
    'state' : 'West Bengal',
    'pincode' : 700001
}

address1 = Address(**patient_address)

# patient details
patient_info = {
    'name' : 'ASB',
    'age' : 19,
    'gender' : 'M',
    'address' : address1
}

patient1 = Patient(**patient_info)

temp = patient1.model_dump()

# there are some parameters, 
# inlcude, exclude -> add or remove attributes
# exclude_unset -> not include attributes that are not given

print(temp)
print(type(temp))