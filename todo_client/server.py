from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from . import models, database

app = FastAPI()

# ====== Створюємо таблиці ======
models.Base.metadata.create_all(bind=database.engine)

# ====== Модель для запитів ======
class TodoCreate(BaseModel):
    title: str
    completed: bool = False

# ====== Залежність для DB ======
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ====== Головний маршрут ======
@app.get("/")
def root():
    return {"message": "Server is running"}

# ====== Отримати всі TODO ======
@app.get("/todos", response_model=List[TodoCreate])
def get_todos(db: Session = Depends(get_db)):
    return db.query(models.Todo).all()

# ====== Додати новий TODO ======
@app.post("/todos", response_model=TodoCreate)
def add_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    db_todo = models.Todo(title=todo.title, completed=todo.completed)
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

# ====== Оновити TODO ======
@app.put("/todos/{todo_id}", response_model=TodoCreate)
def update_todo(todo_id: int, todo: TodoCreate, db: Session = Depends(get_db)):
    db_todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    db_todo.title = todo.title
    db_todo.completed = todo.completed
    db.commit()
    db.refresh(db_todo)
    return db_todo

# ====== Видалити TODO ======
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    db_todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(db_todo)
    db.commit()
    return {"message": "Deleted"}
