from fastapi import APIRouter
from clonex.schemas.models import Register,Login
from clonex.services.auth_service import register,login
router=APIRouter()
@router.post("/register")
def register_route(p:Register):return register(p.email,p.password)
@router.post("/login")
def login_route(p:Login):return login(p.email,p.password)
