from sqlalchemy.orm import Session
from models.user import User
from schemas.user import UserCreate, LoginUser


def crete_user(db:Session, user:UserCreate):
    existing_user=db.query(User).filter(User.email==user.email).first()
    if(existing_user):
        return {"message": "Email allready exists"}
    new_user=User(
        name=user.name,
        email=user.email,
        password=user.password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def new_user(db:Session, loginUser:LoginUser):
    db_user=db.query(User).filter(User.email==loginUser.email).first()
    if not db_user:
        return {"message":"Email are not exist"}
    if db_user.password != loginUser.password:
        return {"message":"Invalid Credentails"}
    
    return {
        "message": "Login Successfully",
        "user_id": db_user.id,
        "email": db_user.email
    }