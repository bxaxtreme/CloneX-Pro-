from pydantic import BaseModel,Field,EmailStr,HttpUrl
from typing import Literal
class Register(BaseModel):
 email:EmailStr
 password:str=Field(min_length=10,max_length=128)
class Login(BaseModel):
 email:EmailStr
 password:str=Field(min_length=1,max_length=128)
class ProjectCreate(BaseModel):
 name:str=Field(min_length=2,max_length=80)
 description:str=Field(default="",max_length=500)
class InspectRequest(BaseModel):
 project_id:str
 url:HttpUrl
 viewport:Literal["desktop","mobile","both"]="both"
class GenerateRequest(BaseModel):
 project_id:str
 framework:Literal["html"]="html"
 design_spec:dict|None=None
