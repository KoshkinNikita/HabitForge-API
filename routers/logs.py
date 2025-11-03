from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from start_career.Ptoject_8_HabitAPI.database import SessionLocal
from start_career.Ptoject_8_HabitAPI.models import HabitLog as HabitLogModel, Habit as HabitModel, User as UserModel
from start_career.Ptoject_8_HabitAPI.schemas import HabitLogCreate, HabitLog as HabitLogSchema
from start_career.Ptoject_8_HabitAPI.routers.auth import get_current_user

router = APIRouter(prefix="/logs", tags=["Logs"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=HabitLogSchema)
def create_log(log: HabitLogCreate, db: Session = Depends(get_db)):
    habit = db.query(HabitModel).filter(HabitModel.id == log.habit_id).first()
    if not habit:
        raise HTTPException(status_code=404, detail="Привычка не найдена")

    new_log = HabitLogModel(**log.dict())
    db.add(new_log)

    user = db.query(UserModel).filter(UserModel.id == habit.owner_id).first()
    if user:
        if log.success:
            user.energy += 5
        else:
            user.energy -= 2
        db.add(user)

    db.commit()
    db.refresh(new_log)
    return new_log

@router.get("/", response_model=list[HabitLogSchema])
def get_logs(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return db.query(HabitLogModel).filter(HabitLogModel.id == current_user.id).all()