from datetime import datetime,timezone
from bson import ObjectId
from clonex.database.connection import get_db
class Repository:
 collection_name=""
 def collection(self):
  db=get_db(); return db[self.collection_name] if db is not None else None
 def insert(self,data):
  c=self.collection()
  if c is None: raise RuntimeError("MongoDB is unavailable.")
  doc={**data,"created_at":datetime.now(timezone.utc),"updated_at":datetime.now(timezone.utc)}
  return self.serialize({**doc,"_id":c.insert_one(doc).inserted_id})
 def get_by_id(self,item_id):
  c=self.collection()
  if c is None or not ObjectId.is_valid(item_id): return None
  d=c.find_one({"_id":ObjectId(item_id)}); return self.serialize(d) if d else None
 def serialize(self,d):
  if not d:return None
  d["id"]=str(d.pop("_id"))
  for k in ("created_at","updated_at"):
   if hasattr(d.get(k),"isoformat"):d[k]=d[k].isoformat()
  return d
class UserRepository(Repository):
 collection_name="users"
 def get_by_email(self,email):
  c=self.collection()
  if c is None:return None
  d=c.find_one({"email":email.lower()});return self.serialize(d) if d else None
class ProjectRepository(Repository):
 collection_name="projects"
 def list_owned(self,owner):
  c=self.collection()
  if c is None:raise RuntimeError("MongoDB unavailable.")
  return [self.serialize(d) for d in c.find({"owner_id":owner}).sort("updated_at",-1).limit(100)]
 def get_owned(self,pid,owner):
  c=self.collection()
  if c is None or not ObjectId.is_valid(pid):return None
  d=c.find_one({"_id":ObjectId(pid),"owner_id":owner});return self.serialize(d) if d else None
 def delete_owned(self,pid,owner):
  c=self.collection()
  return bool(c and ObjectId.is_valid(pid) and c.delete_one({"_id":ObjectId(pid),"owner_id":owner}).deleted_count)
class GenericRepository(Repository):
 def __init__(self,name):self.collection_name=name
users=UserRepository();projects=ProjectRepository()
versions=GenericRepository("file_versions");assets=GenericRepository("assets")
