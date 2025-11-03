from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from start_career.Ptoject_8_HabitAPI.database import SessionLocal
from start_career.Ptoject_8_HabitAPI.models import User as UserModel, Habit as HabitModel, HabitLog as HabitLogModel

router = APIRouter(prefix="/stats", tags=["Statistics"])
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/{user_id}")
def get_user_stats(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    habits = db.query(HabitModel).filter(HabitModel.owner_id == user_id).all()
    if not habits:
        return {
            "user": user.name,
            "energy": user.energy,
            "habits_count": 0,
            "success_rate": 0,
            "message": "У пользователя пока нет привычек"
        }

    habit_ids = [h.id for h in habits]
    logs = db.query(HabitLogModel).filter(HabitLogModel.habit_id.in_(habit_ids)).all()

    if not logs:
        return {
            "user": user.name,
            "energy": user.energy,
            "habits_count": len(habits),
            "success_rate": 0,
            "message": "Привычки есть, но пока без логов"
        }

    success_count = sum(1 for log in logs if log.success)
    total_logs = len(logs)
    success_rate = round((success_count/ total_logs) * 100, 1)

    return {
        "user": user.name,
        "energy": user.energy,
        "habits_count": len(habits),
        "success_count": success_count,
        "success_rate": success_rate,
        "message": "Статистика успешно получена"
    }
