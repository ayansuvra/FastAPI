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


def insert_to_DB(patient):
    print(patient.name)
    print(patient.age)
    print(patient.gender)
    print(patient.address)
    print(patient.address.pincode)

insert_to_DB(patient1)