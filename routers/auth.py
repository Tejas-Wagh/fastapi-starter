from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from jose import jwt
from passlib.context import CryptContext
from core.types import UserRequest, AuthResponse
from core.database import db_dependency
from core.models import User
from utils import create_access_token, user_dependency

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


@router.post("/sign-up")
def sign_up(user:UserRequest, db:db_dependency) -> AuthResponse:
    print(user)
    existing_user = db.query(User).filter(User.username == user.username).first()

    if existing_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User already exists!")


    new_user = User(
        username=user.username,
        password=pwd_context.hash(user.password)
    )


    db.add(new_user)
    db.commit()

    token = create_access_token(id = new_user.id, username = new_user.username)

    return {
        "access_token": token,
        "token_type": "bearer"
    }

@router.post("/sign-in")
def sign_in(db: db_dependency, user: OAuth2PasswordRequestForm = Depends()) -> AuthResponse:
    db_user = db.query(User).filter(User.username == user.username).first()

    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found!")
    
    if not pwd_context.verify(user.password, db_user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials!")
    
    token = create_access_token(id=db_user.id, username=db_user.username)

    return {
        "access_token": token,
        "token_type": "bearer"
    }
        




@router.get("/user")
def get_user(user:user_dependency, db:db_dependency):
    db_user = db.query(User).filter(User.id == user.get("id")).first()

    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found!")
    
    return {
        "id": db_user.id,
        "username": db_user.username
    }