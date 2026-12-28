import pytest
from clonex.engines.inspection.url_guard import validate_public_url,UnsafeURL
@pytest.mark.parametrize("u",["file:///etc/passwd","ftp://example.com","http://localhost","http://127.0.0.1"])
def test_rejects_unsafe_urls(u):
 with pytest.raises(UnsafeURL):validate_public_url(u)
