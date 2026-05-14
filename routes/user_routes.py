from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.user import UserCreate, UserResponse, LoginUser   
from controller.user_controller import crete_user, new_user

router=APIRouter(
    prefix="/users",
    tags=["Users"]
)
@router.post("/", response_model=UserResponse)
def register_user(user:UserCreate, db:Session=Depends(get_db)):
    return crete_user(db, user)

@router.post("/login")
def login_user(user:LoginUser, db:Session=Depends(get_db)):
    return new_user(db, user)