from fastapi import APIRouter

from src.schemas.auth import LoginIn, RegisterIn
from src.services.auth import AuthService
from src.views.auth import LoginOut, RegisterOut

router = APIRouter(prefix="/auth")

auth_service = AuthService()


@router.post("/login", response_model=LoginOut)
async def login(data: LoginIn) -> LoginOut:
    return await auth_service.login(data)


@router.post("/register", response_model=RegisterOut)
async def register(data: RegisterIn) -> RegisterOut:
    return await auth_service.register(data)
