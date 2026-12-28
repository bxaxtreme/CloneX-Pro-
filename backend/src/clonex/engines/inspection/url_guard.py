import ipaddress,socket
from urllib.parse import urlparse,urljoin
class UnsafeURL(ValueError):pass
def validate_public_url(url):
 p=urlparse(str(url))
 if p.scheme not in {"http","https"} or not p.hostname or p.username or p.password:raise UnsafeURL("Only public credential-free HTTP(S) URLs are accepted.")
 host=p.hostname.rstrip(".").lower()
 if host=="localhost" or host.endswith((".localhost",".local")):raise UnsafeURL("Local hostnames are blocked.")
 try: addresses={r[4][0] for r in socket.getaddrinfo(host,None)}
 except socket.gaierror as exc:raise UnsafeURL("DNS resolution failed.") from exc
 if not addresses or any(not ipaddress.ip_address(a).is_global for a in addresses):raise UnsafeURL("Private and reserved network destinations are blocked.")
 return str(url)
def redirect_url(base,location):return validate_public_url(urljoin(base,location))
