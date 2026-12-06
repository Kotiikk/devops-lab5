from fastapi import APIRouter, HTTPException

router = APIRouter()

users = {
    1: {"id": 1, "name": "Oksana"},
    2: {"id": 2, "name": "Student"}
}

@router.get("/users")
def get_users():
    return list(users.values())

@router.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    return users[user_id]
