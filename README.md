# HabitForge API
**HabitForge** - это мини-трекер привычек на FastAPI + SQLite + JWT.

### Возможности:
- Регистрация и авторизация пользователей
- Привычки и их логирование
- Подсчёт энергии пользователя
- JWT-токены и защита маршрутов
- Просмотр статистики

---

### Установка и запуск

'''bash
git clone https://github.com/KoshkinNikita/HabitForge-API.git

cd HabitForge-API

pip install -r requirements.txt

uvicorn main:app --reload

API будет доступен по адресу:
http://127.0.0.1:8000/docs

### Технологии:
- FastApi
- SQLAlchemy
- SQLite
- Pydantic
- Python-Jose
- Passlib

Автор: Никита