from fastapi import FastAPI
from start_career.Ptoject_8_HabitAPI.database import engine
from start_career.Ptoject_8_HabitAPI.models import Base
from start_career.Ptoject_8_HabitAPI.routers import users, habits, logs, stats, auth



app = FastAPI(title="HabitForge API", description="API для трекинга привычек", version="1.0.0")

Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(habits.router)
app.include_router(logs.router)
app.include_router(stats.router)
app.include_router(auth.router)
@app.get("/")
def root():
    return {"message": "Добро пожаловать в HabitForge API"}

@app.get("/ping")
def ping():
    return {"message": "pong"}


