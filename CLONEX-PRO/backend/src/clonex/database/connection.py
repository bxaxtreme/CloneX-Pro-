from pymongo import MongoClient
from pymongo.errors import PyMongoError
from clonex.config import get_settings
client=None; db=None; status="not_connected"
def connect_database():
 global client,db,status
 try:
  s=get_settings(); client=MongoClient(s.mongodb_url,serverSelectionTimeoutMS=1200); client.admin.command("ping")
  db=client[s.mongodb_database]; status="connected"
  from clonex.database.indexes import ensure_indexes
  ensure_indexes(db)
 except PyMongoError: db=None; status="unavailable"
def get_db(): return db
def database_status(): return status
