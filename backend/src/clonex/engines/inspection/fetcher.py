import httpx
from clonex.config import get_settings
from clonex.engines.inspection.url_guard import validate_public_url,redirect_url
async def fetch_html(url):
 current=validate_public_url(url);s=get_settings()
 async with httpx.AsyncClient(timeout=s.inspection_timeout_seconds,follow_redirects=False,headers={"User-Agent":"CLONEX-Inspector/0.2"}) as client:
  for _ in range(5):
   r=await client.get(current)
   if r.is_redirect:
    current=redirect_url(current,r.headers.get("location",""));continue
   r.raise_for_status()
   if "text/html" not in r.headers.get("content-type","").lower():raise ValueError("URL did not return HTML.")
   if len(r.content)>s.inspection_max_bytes:raise ValueError("Page exceeds inspection size limit.")
   return current,r.text
 raise ValueError("Redirect limit exceeded.")
