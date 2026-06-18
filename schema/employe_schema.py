from pydantic import BaseModel


class Employee(BaseModel):
    employee_name: str
    employee_id: int
    employee_ex: int
    employee_age: int
    employee_post: str
