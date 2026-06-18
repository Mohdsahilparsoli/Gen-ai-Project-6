from database.db import employe_auth
from fastapi import HTTPException
from passlib.context import CryptContext
from jwt.auth_handler import create_jwt_token


def employee_register(data):
    check = employe_auth.find_one({"email_id": data.email_id})
    if check:
        raise HTTPException(status_code=500, detail="Employee is already exists")
    pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")
    employe_data = data.model_dump()
    employe_data["password"] = pwd.hash(employe_data["password"])
    employe_auth.insert_one(employe_data)
    return {"Message": "Employee has been registered"}


def employe_login_now(data):

    check = employe_auth.find_one({"email_id": data.email_id})
    if not check:
            raise HTTPException(status_code=500, detail="Employee is not exists")
    pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")
    verfiy = pwd.verify(data.password,check["password"])
    if not verfiy:
        raise HTTPException(status_code=500, detail="Invalid password")
    
    return {"data": create_jwt_token({"email_id":check["email_id"]})}
