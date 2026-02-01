from jose import jwt
import os
from typing import Annotated
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/sign-in")

def create_access_token(id:int, username:str):
    token = jwt.encode({
        "id": id,
        "username": username
    }, os.getenv("SECRET_KEY"))

    return token


def verfify_access_token(token:Annotated[str, Depends(oauth2_bearer)]):
    try:
        payload = jwt.decode(token, os.getenv("SECRET_KEY"))

        id = payload.get("id")
        username = payload.get("username")

        if not id or not username:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate the user")
        
        return {
            "id":id,
            "username":username
        }
    
    except jwt.JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    

user_dependency = Annotated[dict, Depends(verfify_access_token)]