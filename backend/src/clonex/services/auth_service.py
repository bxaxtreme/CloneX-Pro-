from fastapi import HTTPException
from clonex.core.auth import hash_password,verify_password,issue_token
from clonex.database.repositories import users
def register(email,password):
 email=email.lower().strip()
 if users.get_by_email(email):raise HTTPException(409,"Email already registered.")
 try: hashed=hash_password(password)
 except ValueError as exc:raise HTTPException(422,str(exc)) from exc
 user=users.insert({"email":email,"password_hash":hashed,"role":"user"})
 return {"access_token":issue_token(user["id"]),"token_type":"bearer","user":{"id":user["id"],"email":email}}
def login(email,password):
 user=users.get_by_email(email.lower().strip())
 if not user or not verify_password(password,user["password_hash"]):raise HTTPException(401,"Invalid email or password.")
 return {"access_token":issue_token(user["id"]),"token_type":"bearer","user":{"id":user["id"],"email":user["email"]}}
