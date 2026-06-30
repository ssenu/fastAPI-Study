from pydantic import BaseModel
class User(BaseModel):
    name: str
    age: int
    email: str


user = User(name="홍길동", age=25, email="hong@example.com")
print(user.name)   # 홍길동
print(user.age)    # 25

data = {"name": "김철수", "age": 30, "email": "kim@example.com"}
user = User(**data)
print(user.name)  # 김철수

user = User(name="홍길동", age=25, email="hong@example.com")
print(user.model_dump())
# {'name': '홍길동', 'age': 25, 'email': 'hong@example.com'}

# 문자열 "30"이 정수 30으로 변환됨
user = User(name="홍길동", age="30", email="hong@example.com")
print(user.age)        # 30
print(type(user.age))  # <class 'int'>

# # 예외처리
# try:
#     user = User(name="홍길동", age="스물다섯", email="hong@example.com")
# except Exception as e:
#     print(e)

from pydantic import BaseModel
class User(BaseModel):
    name: str
    age: int
    email: str = "example@mail.com"           # 빈 문자열 기본값
    is_active: bool = True    # True 기본값

user = User(name="홍길동", age=25)
print(user.email)      # ""
print(user.is_active)  # True

class User(BaseModel):
    name: str
    age: int
    nickname: str | None = None  # 있을 수도 없을 수도 있음


from datetime import datetime
from pydantic import BaseModel, Field
class TodoCreate(BaseModel):
    """할 일 생성 요청"""
    title: str = Field(min_length=1, max_length=100, examples=["FastAPI 공부하기"])
    description: str | None = Field(default=None, max_length=500)
class Todo(BaseModel):
    """할 일 응답"""
    id: int
    title: str
    description: str | None
    completed: bool = False
    created_at: datetime
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 1,
                    "title": "FastAPI 공부하기",
                    "description": "PART 04까지 완료하기",
                    "completed": False,
                    "created_at": "2024-01-01T10:00:00"
                }
            ]
        }
    }