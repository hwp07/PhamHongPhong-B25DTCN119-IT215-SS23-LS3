from fastapi import APIRouter, Depends
from core.security import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me")
def get_user_profile(current_user: dict = Depends(get_current_user)):
    return {
        "username": current_user["username"],
        "role": current_user["role"],
        "is_active": current_user["is_active"]
    }