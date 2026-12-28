from datetime import datetime,timezone
from bson import ObjectId
from fastapi import APIRouter,Depends,HTTPException
from clonex.core.auth import current_user
from clonex.schemas.models import GenerateRequest
from clonex.services.project_service import get
from clonex.generators.registry import get_generator
from clonex.engines.analysis.spec_builder import build_spec
from clonex.engines.validation.code import validate_files
from clonex.database.repositories import projects,versions
router=APIRouter()
@router.post("")
def generate(p:GenerateRequest,u=Depends(current_user)):
 project=get(u["id"],p.project_id);spec=p.design_spec or build_spec(project["name"])
 try:files=get_generator(p.framework).generate(spec)
 except ValueError as e:raise HTTPException(400,str(e)) from e
 report=validate_files(files)
 if not report["valid"]:raise HTTPException(422,{"message":"Generated files failed validation.","errors":report["errors"]})
 projects.collection().update_one({"_id":ObjectId(p.project_id),"owner_id":u["id"]},{"$set":{"files":files,"status":"generated","updated_at":datetime.now(timezone.utc)}})
 versions.insert({"project_id":p.project_id,"owner_id":u["id"],"files":files,"reason":"generation"})
 return {"status":"completed","framework":p.framework,"files":list(files),"validation":report}
