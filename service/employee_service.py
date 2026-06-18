from fastapi import HTTPException
from database.db import employee_data

def employee(data):
    check = employee_data.find_one({"employee_id": data.employee_id}, {"_id", "0"})
    if check:
        raise HTTPException(status_code=500, detail="Employe Already exists ")
    employee_data.insert_one(data.model_dump())
    return {"Message": "Employee deatils has been added!"}

def get_employee():
    data = list(employee_data.find({}, {"_id": 0}))
    return {"Employee_data": data}

def get_single_employee(name):
    check = employee_data.find_one({"employee_name": name})
    if not check:
        raise HTTPException(status_code=404, detail="Employee is not found")

    data = list(employee_data.find({"employee_name": name}, {"_id": 0}))
    return {"Employee_data": data}

def remove_employee(id):
    check = employee_data.find_one({"employee_id": id})
    if not check:
        raise HTTPException(status_code=404, detail="Employee not found")

    employee_data.find_one_and_delete({"employee_id": id})
    return {"Message": "Employee has been removed !"}

def update_emloyee(id, data):
    check = employee_data.find_one({"employee_id": id})
    if not check:
        raise HTTPException(status_code=404, detail="Employee not found")
    employee_data.find_one_and_update({"employee_id": id}, {"$set": data.model_dump()})
    return {"Message": "Employee infromation has been updated !"}

