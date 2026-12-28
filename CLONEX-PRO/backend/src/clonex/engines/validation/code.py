def validate_files(files):
 errors=[]
 for name,body in files.items():
  if name.endswith(".html") and "<!doctype html>" not in body.lower():errors.append({"file":name,"message":"Missing doctype"})
  if name.endswith(".css") and body.count("{")!=body.count("}"):errors.append({"file":name,"message":"Unbalanced CSS braces"})
 return {"valid":not errors,"errors":errors}
