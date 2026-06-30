from datetime import datetime
from fastapi import FastAPI, status
from pydantic import BaseModel, Field, EmailStr

app = FastAPI(title="사용자 API")

# ----- 모델 정의 -----
class UserCreate(BaseModel):
    """사용자 생성 요청"""
    name: str = Field(min_length=2, max_length=50)
    email: str = Field(pattern=r"^[\w.-]+@[\w.-]+\.\w+$")
    password: str = Field(min_length=8)

class UserUpdate(BaseModel):
    """사용자 수정 요청"""
    name: str | None = Field(default=None, min_length=2, max_length=50)
    email: str | None = Field(default=None, pattern=r"^[\w.-]+@[\w.-]+\.\w+$")

class UserResponse(BaseModel):
    """사용자 응답 (password 제외)"""
    id: int
    name: str
    email: str
    created_at: datetime

class UserDetailResponse(UserResponse):
    """사용자 상세 응답 (추가 정보 포함)"""
    is_active: bool
    last_login: datetime | None

# ----- 가상 데이터베이스 -----
class UserInDB(BaseModel):
    id: int
    name: str
    email: str
    password: str  # 해시된 비밀번호
    is_active: bool = True
    created_at: datetime
    last_login: datetime | None = None
users_db: dict[int, UserInDB] = {}
user_id_counter = 1
# ----- API 엔드포인트 -----
@app.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    """사용자 생성"""
    global user_id_counter
    # 비밀번호 해시 (실제로는 bcrypt 등 사용)
    hashed_password = f"hashed_{user.password}"
    new_user = UserInDB(
        id=user_id_counter,
        name=user.name,
        email=user.email,
        password=hashed_password,
        created_at=datetime.now()
    )
    users_db[user_id_counter] = new_user
    user_id_counter += 1
    return new_user  # password가 있어도 response_model이 제외
@app.get("/users", response_model=list[UserResponse])
def read_users():
    """사용자 목록"""
    return list(users_db.values())
@app.get("/users/{user_id}", response_model=UserDetailResponse)
def read_user(user_id: int):
    """사용자 상세"""
    if user_id not in users_db:
        return {"error": "사용자를 찾을 수 없습니다"}
    return users_db[user_id]
@app.patch("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserUpdate):
    """사용자 수정"""
    if user_id not in users_db:
        return {"error": "사용자를 찾을 수 없습니다"}
    stored_user = users_db[user_id]
    if user.name is not None:
        stored_user.name = user.name
    if user.email is not None:
        stored_user.email = user.email
    return stored_user