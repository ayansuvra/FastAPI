from fastapi import FastAPI, Path, HTTPException, Query
import json
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal

app = FastAPI()

# creating patient model using pydantic
class Patient(BaseModel):

    id : Annotated[str, Field(..., description='ID of the Patient', examples=['P001'])]

    name : Annotated[str, Field(..., max_length=50, description='Full name of the patient', examples=['Ayan Suvra Bosu'])]

    city : Annotated[str, Field(..., description='City where the patient is living', examples=['Kolkata'])]

    age : Annotated[int, Field(..., gt=0, lt=150, description='Age of the patient', examples=['19'])]

    gender : Annotated[Literal['M', 'F', 'Others'], Field(..., description='Gender of the patient', examples=['M'])]

    height : Annotated[float, Field(..., gt=0, lt=2.5, description='height of the patient in meters', examples=['1.71'])]

    weight : Annotated[float, Field(..., gt=1, description='Weight of the patient in KGs', examples=['65'])]

    @computed_field
    @property
    def bmi(self)->float:
        cal_bmi = round(self.weight/self.height**2, 2)
        return cal_bmi
    
    @computed_field
    @property
    def verdict(self)->str:

        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 25:
            return 'Normal'
        elif self.bmi < 30:
            return 'Overweight'
        elif self.bmi < 35:
            return 'Obese'
        else:
            return 'Extreme Obese'

# landing page
@app.get('/')
def hello():
    return 'Patient Data API'

# view patients data
# load the data
def load_data():
    with open('patient.json', 'r') as f:
        data = json.load(f) # load json file
    return data

# route for view
@app.get('/view')
def view():
    data = load_data() # loading patient data
    return data

# view a specific patient by id
@app.get('/patient/{patient_id}')# patient id -> dynamic
# using path, for enhancing readibility
def view_patient(patient_id : str = Path(..., description='ID of the Patient present in DB', example='P001')): 
    # patinet id is set to be string
    data = load_data()
    # loading patient data

    # if patient data exist
    if patient_id in data: 
        return data[patient_id]
    
    # if patient id not exists
    raise HTTPException(status_code=404, detail='Patient ID not found')

# view in a order using query parameters
@app.get('/sort')
# sort by bmi, height, weight in asc or desc order
def sort_patient(sort_by:str = Query(...,description='Sort based on bmi, height, weight'), sort_order:str = Query('asc', description='sort order asc or desc')):
    
    valid_fields = ['bmi', 'height', 'weight']
    valid_orders = ['asc', 'desc']

    # invalid sort_by type
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f'{sort_by} not in {valid_fields}')
    
    # invalid sort order
    if sort_order not in valid_orders:
        raise HTTPException(status_code=400, detail=f'{sort_order} not in {valid_orders}')

    # loading data 
    data = load_data()

    # sorted manner
    flag = 0 if sort_order == 'asc' else 1
    # sort data
    sorted_data = sorted(data.values(), key=lambda x : x.get(sort_by), reverse=flag)

    return sorted_data


# creatig route
@app.post('/create')
def create_patient(patient : Patient):

    # load and check data
    data = load_data()

    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient data already exist')
    
    # create if not exist
    data[patient.id] = patient.model_dump(exclude=['id'])

    # save the file as json
    with open('patient.json', 'w') as f:
        json.dump(data, f)

    return JSONResponse(status_code=201, content={'message' : 'patient data successfully created'})