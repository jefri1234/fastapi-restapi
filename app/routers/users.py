from fastapi import APIRouter
from app.schemas.users_schema import UserCreate, UserResponse
from app.services.users_service import create_user, get_user

router = APIRouter()

@router.post("/", response_model=UserResponse)
def create(user: UserCreate):
    return create_user(user)

@router.get("/{user_id}", response_model=UserResponse)
def find_one(user_id: int):
    return get_user(user_id)
