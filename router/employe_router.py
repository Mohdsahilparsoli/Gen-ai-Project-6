from fastapi import APIRouter,Depends
from service.employee_service import (
    employee,
    get_employee,
    remove_employee,
    get_single_employee,
    update_emloyee,
)
from service.employe_login_service import employee_register,employe_login_now
from schema.employe_schema import Employee
from schema.employe_login import Employe_register_data,Employee_login_data_flow
from service.employee_profile import get_curent_employee

router = APIRouter()


@router.get("/")
def home():
    return {"Server": "Server is runing on 8000 port"}


# insert employee data


@router.post("/employee")
def create_employe(data: Employee):
    return employee(data)


@router.get("/employee")
def get_employe():
    return get_employee()


@router.get("/employee-find")
def get_employee_single(name: str):
    return get_single_employee(name)


@router.delete("/employee/{id}")
def remove_employe_by_id(id: int):
    return remove_employee(id)


@router.put("/employee/{id}")
def update_employe_by_id(id: int, data: Employee):
    return update_emloyee(id, data)


@router.post("/employee/register")
def create_user_employee(data:Employe_register_data):
    return  employee_register(data)

@router.post("/employee/login")
def employe_login(data:Employee_login_data_flow):
    return  employe_login_now(data)


@router.get("/employee/profile")
def profile(curent = Depends(get_curent_employee)):
       return curent
   
@router.get("/employee/info")
def info(curent=Depends(get_curent_employee)):
       return curent  
   
@router.get("/employee/dashboard")
def dashboard(curent=Depends(get_curent_employee)):
       return curent     