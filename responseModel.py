from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class UserCreate(BaseModel):
    name: str
    email: str
    password: str
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    # password는 응답에 포함되지 않음
@app.post("/users", response_model=UserResponse)
def create_user(user: UserCreate):
    # 실제로는 데이터베이스에 저장
    return {
        "id": 1,
        "name": user.name,
        "email": user.email,
        "password": user.password  # 반환해도 response_model이 걸러냄
    }

# response_model 사용하는 이유
'''
1. 민강한 데이터 보호
password, 내부 ID 등 클라이언트에게 보여주면 안 되는 데이터를 자동으로 제외합니다.

2. 자동 문서화
Swagger UI에 응답 형식이 정확하게 표시됩니다.

3. 데이터 변환
반환 데이터가 response_model에 맞게 자동 변환됩니다.
'''