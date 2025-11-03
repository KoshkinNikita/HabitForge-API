from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from start_career.Ptoject_8_HabitAPI.database import SessionLocal
from start_career.Ptoject_8_HabitAPI.models import User as UserModel
from start_career.Ptoject_8_HabitAPI.schemas import UserCreate, User as UserSchema

router = APIRouter(prefix="/users", tags=["Users"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=UserSchema)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(UserModel).filter(UserModel.name == user.name).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Пользователь уже существует")
    new_user = UserModel(name=user.name)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/", response_model=list[UserSchema])
def get_users(db: Session = Depends(get_db)):
    return db.query(UserModel).all()
