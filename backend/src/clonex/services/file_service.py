from pathlib import PurePosixPath
def safe_relative_path(name):
 p=PurePosixPath(name)
 if p.is_absolute() or not p.parts or ".." in p.parts:raise ValueError("Unsafe file path.")
 return str(p)
