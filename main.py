import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# نام فایل دیتابیس SQLite
DB_NAME = "todos.db"

# تابع اتصال به دیتابیس
def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # برای اینکه خروجی‌ها مثل دیکشنری باشن
    return conn

# ساخت جدول todos در صورت نبودن
def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

# هنگام استارت برنامه، جدول رو بساز
init_db()

# کلاس ورودی برای ساخت/ویرایش تسک (Pydantic)
class TodoCreate(BaseModel):
    title: str

class TodoUpdate(BaseModel):
    title: str
    done: bool

# ۱. گرفتن همه‌ی کارها (Read)
@app.get("/todos")
def get_todos():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM todos").fetchall()
    conn.close()
    return [dict(row) for row in rows]

# ۲. اضافه کردن کار جدید (Create)
@app.post("/todos", status_code=201)
def create_todo(todo: TodoCreate):
    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO todos (title, done) VALUES (?, ?)",
        (todo.title, 0)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return {"id": new_id, "title": todo.title, "done": False}

# ۳. ویرایش کار (Update)
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo: TodoUpdate):
    conn = get_connection()
    cursor = conn.execute(
        "UPDATE todos SET title = ?, done = ? WHERE id = ?",
        (todo.title, int(todo.done), todo_id)
    )
    conn.commit()
    conn.close()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"id": todo_id, "title": todo.title, "done": todo.done}

# ۴. حذف کار (Delete)
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    conn = get_connection()
    cursor = conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    conn.commit()
    conn.close()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": f"Todo {todo_id} deleted"}