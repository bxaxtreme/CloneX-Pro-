from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings,SettingsConfigDict
class Settings(BaseSettings):
 app_env:str="development"; app_name:str="CLONEX"
 mongodb_url:str="mongodb://localhost:27017"; mongodb_database:str="clonex"
 redis_url:str="redis://localhost:6379/0"
 jwt_secret:str="development-secret-change-this-to-32-chars-minimum"
 jwt_expire_minutes:int=720
 cors_origins:str="http://localhost:3000"; storage_dir:Path=Path("./storage")
 max_upload_mb:int=12; rate_limit_requests:int=90; rate_limit_window_seconds:int=60
 inspection_timeout_seconds:int=12; inspection_max_bytes:int=3_000_000
 model_config=SettingsConfigDict(env_file=".env",extra="ignore")
 @property
 def allowed_origins(self): return [x.strip() for x in self.cors_origins.split(",") if x.strip()]
@lru_cache
def get_settings(): return Settings()
