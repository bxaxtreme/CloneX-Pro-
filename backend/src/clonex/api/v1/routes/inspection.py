from fastapi import APIRouter,Depends,HTTPException
from clonex.core.auth import current_user
from clonex.schemas.models import InspectRequest
from clonex.services.project_service import get
from clonex.engines.inspection.fetcher import fetch_html
from clonex.engines.inspection.parser import parse_html
from clonex.engines.inspection.url_guard import UnsafeURL
router=APIRouter()
@router.post("/url")
async def inspect(p:InspectRequest,u=Depends(current_user)):
 get(u["id"],p.project_id)
 try:
  url,raw=await fetch_html(str(p.url));return {"status":"completed","result":parse_html(url,raw)}
 except UnsafeURL as e:raise HTTPException(400,str(e)) from e
 except Exception as e:raise HTTPException(422,"Inspection failed; verify the public URL is accessible.") from e
