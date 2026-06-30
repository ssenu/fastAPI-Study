from datetime import datetime
from fastapi import FastAPI
from pydantic import BaseModel, Field
app = FastAPI(title="TODO API")
# 모델 정의
class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str | None = None

class TodoUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = None
    completed: bool | None = None

class Todo(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool
    created_at: datetime


# 가상 데이터베이스
todos_db: dict[int, Todo] = {}
todo_id_counter = 1

@app.post("/todos", response_model=Todo)
def create_todo(todo: TodoCreate):
    """할 일 생성"""
    global todo_id_counter
    new_todo = Todo(
        id=todo_id_counter,
        title=todo.title,
        description=todo.description,
        completed=False,
        created_at=datetime.now()
    )
    todos_db[todo_id_counter] = new_todo
    todo_id_counter += 1
    return new_todo

@app.get("/todos")
def read_todos():
    """할 일 목록 조회"""
    return list(todos_db.values())

@app.get("/todos/{todo_id}")
def read_todo(todo_id: int):
    """특정 할 일 조회"""
    if todo_id not in todos_db:
        return {"error": "할 일을 찾을 수 없습니다"}
    return todos_db[todo_id]

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo: TodoUpdate):
    """할 일 수정"""
    if todo_id not in todos_db:
        return {"error": "할 일을 찾을 수 없습니다"}
    stored_todo = todos_db[todo_id]
    if todo.title is not None:
        stored_todo.title = todo.title
    if todo.description is not None:
        stored_todo.description = todo.description
    if todo.completed is not None:
        stored_todo.completed = todo.completed
    return stored_todo

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    """할 일 삭제"""
    if todo_id not in todos_db:
        return {"error": "할 일을 찾을 수 없습니다"}
    deleted = todos_db.pop(todo_id)
    return {"message": "삭제되었습니다", "deleted": deleted}