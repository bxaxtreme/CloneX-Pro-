from fastapi import APIRouter
from clonex.api.v1.routes import auth,projects,inspection,uploads,generation,export
router=APIRouter()
for module,prefix,tag in [(auth,"/auth","Auth"),(projects,"/projects","Projects"),(inspection,"/inspection","Inspection"),(uploads,"/uploads","Uploads"),(generation,"/generation","Generation"),(export,"","Export")]:
 router.include_router(module.router,prefix=prefix,tags=[tag])
