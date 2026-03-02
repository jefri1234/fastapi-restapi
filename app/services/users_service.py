from app.schemas.users_schema import UserCreate, UserResponse

# simulando BD
fake_db = []

def create_user(user: UserCreate) -> UserResponse:
    new_user = {
        "id": len(fake_db) + 1,
        "name": user.name,
        "email": user.email,
        "phone": user.phone
    }
    fake_db.append(new_user)
    return new_user

def get_user(user_id: int) -> UserResponse:
    for user in fake_db:
        if user["id"] == user_id:
            return user
    return None
