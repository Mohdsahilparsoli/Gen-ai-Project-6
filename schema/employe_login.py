from pydantic import BaseModel

class Employe_register_data(BaseModel):
    email_id:str
    password:str
    first_name:str
    last_name:str
class Employee_login_data_flow(BaseModel):   
    email_id:str
    password:str
    