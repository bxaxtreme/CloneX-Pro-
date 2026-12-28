from tempfile import NamedTemporaryFile
from zipfile import ZipFile,ZIP_DEFLATED
from clonex.services.file_service import safe_relative_path
def build_zip(files):
 tmp=NamedTemporaryFile(prefix="clonex-",suffix=".zip",delete=False);tmp.close()
 with ZipFile(tmp.name,"w",ZIP_DEFLATED) as z:
  for name,content in files.items():z.writestr(safe_relative_path(name),content)
 return tmp.name
