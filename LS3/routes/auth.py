import time
import jwt
from fastapi import APIRouter, HTTPException, status
from core.config import SECRET_KEY, ALGORITHM, TOKEN_EXPIRE_MINUTES
from database.db_mock import users
from models.user_model import LoginRequest

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login")
def login(form_data: LoginRequest):
    user = users.get(form_data.username)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Tài khoản không tồn tại"
        )
    
    if user["password"] != form_data.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Sai mật khẩu"
        )
        
    if not user["is_active"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Tài khoản đang bị khóa"
        )
        
    payload = {
        "sub": user["username"],
        "role": user["role"],
        "exp": time.time() + (TOKEN_EXPIRE_MINUTES * 60)
    }
    access_token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }