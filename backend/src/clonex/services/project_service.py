from fastapi import HTTPException
from clonex.database.repositories import projects
def create(owner,name,description):return projects.insert({"owner_id":owner,"name":name,"description":description,"status":"created","files":{}})
def list_all(owner):return projects.list_owned(owner)
def get(owner,pid):
 p=projects.get_owned(pid,owner)
 if not p:raise HTTPException(404,"Project not found.")
 return p
def delete(owner,pid):
 if not projects.delete_owned(pid,owner):raise HTTPException(404,"Project not found.")
 return {"deleted":True}
