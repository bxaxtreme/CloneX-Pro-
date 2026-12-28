from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from clonex.config import get_settings
from clonex.core.middleware import SecurityHeadersMiddleware,RateLimitMiddleware
from clonex.database.connection import connect_database,database_status
from clonex.api.v1.router import router
s=get_settings()
app=FastAPI(title="CLONEX API",version="0.2.0",docs_url="/docs" if s.app_env!="production" else None)
app.add_middleware(SecurityHeadersMiddleware); app.add_middleware(RateLimitMiddleware)
app.add_middleware(CORSMiddleware,allow_origins=s.allowed_origins,allow_credentials=False,allow_methods=["GET","POST","PATCH","DELETE","OPTIONS"],allow_headers=["Authorization","Content-Type"])
@app.on_event("startup")
def startup(): connect_database()
@app.get("/health")
def health(): return {"status":"ok","database":database_status()}
app.include_router(router,prefix="/api/v1")
