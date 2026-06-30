from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(
    title="FastAPI 연습",
    description="FastAPI로 만든 API",
    version="1.0.0"
)

num = 20

@app.get("/")
def read_root():
    """
    설명
    """
    return {"message": "Hello, FastAPI!"}

@app.get("/hello", tags=["1tag"])
def say_hello():
    return {"greeting": f"안녕하세요!{num}"}



@app.get("/files/{file_path:path}")
def read_file(file_path: str):
    return {"file_path": file_path}

# 가상의 데이터베이스
fake_users_db = {
    1: {"id": 1, "name": "홍길동", "email": "hong@example.com"},
    2: {"id": 2, "name": "김철수", "email": "kim@example.com"},
    3: {"id": 3, "name": "이영희", "email": "lee@example.com"},
}
@app.get("/users/{user_id}")
def read_user(user_id: int):
    """특정 사용자 조회"""
    if user_id in fake_users_db:
        return fake_users_db[user_id]
    return {"error": "사용자를 찾을 수 없습니다"}

fake_items = ["사과", "바나나", "오렌지", "포도", "딸기"]

@app.get("/items")
def read_items(skip: int = 0, limit: int = 10):
    return {"items": fake_items[skip:skip + limit]}

@app.get("/search")
def search_items(q: str | None = None):
    if q:
        return {"query": q, "results": [f"{q} 검색 결과"]}
    return {"query": None, "results": []}


@app.get("/items")
def read_items(tags: list[str] = Query(default=[])):
    return {"tags": tags}

@app.get("/search2")
def search_items(
    q: str = Query(
        min_length=2,
        max_length=50,
        description="검색어 (2~50자)"
    )
):
    return {"query": q}


# 가상의 데이터
fake_items = [
    {"id": 1, "name": "노트북", "category": "electronics", "price": 1500000},
    {"id": 2, "name": "키보드", "category": "electronics", "price": 150000},
    {"id": 3, "name": "청바지", "category": "clothing", "price": 80000},
    {"id": 4, "name": "티셔츠", "category": "clothing", "price": 30000},
    {"id": 5, "name": "사과", "category": "food", "price": 3000},
]
@app.get("/items3")
def read_items(
    skip: int = 0,
    limit: int = Query(default=10, le=100),
    q: str | None = Query(default=None, min_length=1, description="검색어"),
    category: str | None = None,
    min_price: int | None = None,
    max_price: int | None = None,
):
    """
    아이템 목록을 조회합니다.
    - skip: 건너뛸 개수
    - limit: 가져올 개수 (최대 100)
    - q: 이름 검색어
    - category: 카테고리 필터
    - min_price: 최소 가격
    - max_price: 최대 가격
    """
    results = fake_items
    # 검색어 필터
    if q:
        results = [item for item in results if q in item["name"]]
    # 카테고리 필터
    if category:
        results = [item for item in results if item["category"] == category]
    # 가격 필터
    if min_price is not None:
        results = [item for item in results if item["price"] >= min_price]
    if max_price is not None:
        results = [item for item in results if item["price"] <= max_price]
    # 페이지네이션
    return {
        "total": len(results),
        "items": results[skip:skip + limit]
    }