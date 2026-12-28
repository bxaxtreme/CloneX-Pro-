def ensure_indexes(db):
 db.users.create_index("email",unique=True)
 db.projects.create_index([("owner_id",1),("updated_at",-1)])
 db.assets.create_index([("project_id",1),("sha256",1)])
 db.file_versions.create_index([("project_id",1),("created_at",-1)])
