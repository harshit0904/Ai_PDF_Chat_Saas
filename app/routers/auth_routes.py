from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..import models, schemas
from ..auth import hash_password, verify_password, create_access_token

router = APIRouter()

@router.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already exists")
    
    new_user = models.User(
        username = user.username,
        email = user.email,
        hashed_password = hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message" : "User Created Successfully"}

@router.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if not db_user:
        raise HTTPException(status_code=404, details= "Invalid User")
    
    if not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, details="Invalid Password")
    
    token = create_access_token({"sub" : db_user.email})

    return {
        "access_token" : token,
        "token_type" : "bearer"
    }
