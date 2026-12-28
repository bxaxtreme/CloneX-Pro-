from fastapi import APIRouter,Depends,File,Form,HTTPException,UploadFile
from uuid import uuid4
from clonex.core.auth import current_user
from clonex.services.project_service import get
from clonex.config import get_settings
from clonex.engines.screenshot.analyzer import analyze_image
from clonex.utils.hashing import sha256
router=APIRouter()
@router.post("")
async def upload(project_id:str=Form(...),file:UploadFile=File(...),u=Depends(current_user)):
 get(u["id"],project_id);allowed={"image/png":".png","image/jpeg":".jpg","image/webp":".webp"}
 if file.content_type not in allowed:raise HTTPException(415,"Only PNG, JPEG and WebP are supported.")
 s=get_settings();data=await file.read(s.max_upload_mb*1024*1024+1)
 if len(data)>s.max_upload_mb*1024*1024:raise HTTPException(413,"Upload too large.")
 try:analysis=analyze_image(data)
 except ValueError as e:raise HTTPException(400,str(e)) from e
 s.storage_dir.mkdir(parents=True,exist_ok=True);aid=uuid4().hex
 (s.storage_dir/(aid+allowed[file.content_type])).write_bytes(data)
 return {"asset_id":aid,"sha256":sha256(data),"analysis":analysis}
