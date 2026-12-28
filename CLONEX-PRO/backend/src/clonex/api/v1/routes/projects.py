from fastapi import APIRouter,Depends
from clonex.core.auth import current_user
from clonex.schemas.models import ProjectCreate
from clonex.services import project_service as svc
router=APIRouter()
@router.post("")
def create(p:ProjectCreate,u=Depends(current_user)):return svc.create(u["id"],p.name,p.description)
@router.get("")
def listing(u=Depends(current_user)):return svc.list_all(u["id"])
@router.get("/{pid}")
def get(pid:str,u=Depends(current_user)):return svc.get(u["id"],pid)
@router.delete("/{pid}")
def delete(pid:str,u=Depends(current_user)):return svc.delete(u["id"],pid)
