from pydantic import BaseModel
from datetime import datetime

class UserBase(BaseModel):
    name: str

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int
    energy: int

    class Config:
        from_attribute = True

class HabitBase(BaseModel):
    name: str
    description: str
    difficulty: str
    frequency_per_week: int

class HabitCreate(HabitBase):
    owner_id: int

class Habit(HabitCreate):
    id: int
    owner_id: int

    class Config:
        from_attributes = True

class HabitLogBase(BaseModel):
    habit_id : int
    success: bool

class HabitLogCreate(HabitLogBase):
    pass

class HabitLog(HabitLogBase):
    id: int
    date: datetime

    class Config:
        from_attributes = True

class UserRegister(BaseModel):
    name: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"