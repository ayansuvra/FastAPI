# Type Validation
# Data Validation


dict = {}

# name -> str, age -> int, non-negetive
def insert_to_DB(name:str, age:int):
    dict[name] = age

insert_to_DB('ASB', 19)
insert_to_DB('Suvra', 'twenty')

print(dict)

from pydantic import BaseModel

class Patient(BaseModel):

    # Type Validation
    name : str
    age : int

patient_info = {'name':'Ayan', 'age':'10'}
# automatic type conversion(given age is in str)
# raise value error if string to int conversion is not possible
patient1 = Patient(**patient_info)

insert_to_DB(patient1.name, patient1.age)

print(dict)