from datetime import datetime,timedelta,timezone
import jwt
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from fastapi import Depends,HTTPException
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from clonex.config import get_settings
from clonex.database.repositories import users
hasher=PasswordHasher(); bearer=HTTPBearer(auto_error=False)
def hash_password(password):
 if len(password)<10 or len(password)>128: raise ValueError("Password must be 10–128 characters.")
 return hasher.hash(password)
def verify_password(password,hashed):
 try: return hasher.verify(hashed,password)
 except Exception: return False
def issue_token(user_id):
 s=get_settings(); return jwt.encode({"sub":user_id,"exp":datetime.now(timezone.utc)+timedelta(minutes=s.jwt_expire_minutes)},s.jwt_secret,algorithm="HS256")
async def current_user(credentials:HTTPAuthorizationCredentials|None=Depends(bearer)):
 if not credentials: raise HTTPException(401,"Authentication required.")
 try:
  payload=jwt.decode(credentials.credentials,get_settings().jwt_secret,algorithms=["HS256"])
  user=users.get_by_id(payload["sub"])
 except Exception as exc: raise HTTPException(401,"Invalid or expired token.") from exc
 if not user: raise HTTPException(401,"User not found.")
 return user
