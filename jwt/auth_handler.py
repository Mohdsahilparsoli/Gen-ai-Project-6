from config.settings import jwt_pass
from jose import jwt,JWTError
from datetime import datetime ,timedelta
def create_jwt_token(data:dict):
    payload = data.copy()
    payload["exp"]=datetime.utcnow()+timedelta(hours=2)
    token = jwt.encode(
        payload,
        jwt_pass,
        algorithm="HS256"    
    )
    return token

def verify_token(data):
    try:
     token = jwt.decode(
            data,
            jwt_pass,
            algorithms="HS256" 
        )
     return token
    except JWTError:
     return None