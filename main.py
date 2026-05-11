from fastapi import FastAPI, Path, HTTPException, Query
import json

app = FastAPI()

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
    