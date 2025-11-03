from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from start_career.Ptoject_8_HabitAPI.database import SessionLocal
from start_career.Ptoject_8_HabitAPI.models import Habit as HabitModel, User as UserModel
from start_career.Ptoject_8_HabitAPI.schemas import HabitCreate, Habit as HabitSchema
from start_career.Ptoject_8_HabitAPI.routers.auth import get_current_user

router = APIRouter(prefix="/habits", tags=["Habits"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=HabitSchema)
def create_habit(habit: HabitCreate, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.id == habit.owner_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    new_habit = HabitModel(**habit.dict())
    db.add(new_habit)
    db.commit()
    db.refresh(new_habit)
    return new_habit

@router.get("/", response_model=list[HabitSchema])
def get_all_habits(db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return db.query(HabitModel).filter(HabitModel.owner_id == current_user.id).all()