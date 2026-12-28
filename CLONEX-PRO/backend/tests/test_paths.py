import pytest
from clonex.services.file_service import safe_relative_path
def test_safe_path():assert safe_relative_path("assets/main.css")=="assets/main.css"
@pytest.mark.parametrize("p",["../secret","/etc/passwd","a/../../b"])
def test_traversal_rejected(p):
 with pytest.raises(ValueError):safe_relative_path(p)
