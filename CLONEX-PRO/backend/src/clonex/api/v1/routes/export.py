from fastapi import APIRouter,Depends,HTTPException
from fastapi.responses import FileResponse
from clonex.core.auth import current_user
from clonex.services.project_service import get
from clonex.services.export_service import build_zip
router=APIRouter()
@router.get("/projects/{pid}/files")
def files(pid:str,u=Depends(current_user)):
 p=get(u["id"],pid);return {"files":p.get("files",{})}
@router.post("/projects/{pid}/export")
def export(pid:str,u=Depends(current_user)):
 p=get(u["id"],pid);files=p.get("files") or {}
 if not files:raise HTTPException(409,"Generate the project before exporting.")
 try:path=build_zip(files)
 except ValueError as e:raise HTTPException(400,str(e)) from e
 return FileResponse(path,media_type="application/zip",filename=p["name"]+".zip")
