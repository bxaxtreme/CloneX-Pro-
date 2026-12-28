import time
from collections import defaultdict,deque
from starlette.responses import JSONResponse
from clonex.config import get_settings
class SecurityHeadersMiddleware:
 def __init__(self,app): self.app=app
 async def __call__(self,scope,receive,send):
  if scope["type"]!="http": return await self.app(scope,receive,send)
  async def sender(message):
   if message["type"]=="http.response.start":
    h=list(message.get("headers",[]))
    h.extend([(b"x-content-type-options",b"nosniff"),(b"x-frame-options",b"DENY"),(b"referrer-policy",b"strict-origin-when-cross-origin"),(b"permissions-policy",b"camera=(), microphone=(), geolocation=()"),(b"cross-origin-opener-policy",b"same-origin")])
    message["headers"]=h
   await send(message)
  await self.app(scope,receive,sender)
class RateLimitMiddleware:
 # Process-local fallback. Put Redis-backed limits at the edge for multi-worker production.
 buckets=defaultdict(deque)
 def __init__(self,app): self.app=app
 async def __call__(self,scope,receive,send):
  if scope["type"]!="http" or scope.get("path")=="/health": return await self.app(scope,receive,send)
  s=get_settings(); client=scope.get("client"); key=(client[0] if client else "unknown",scope.get("path",""))
  now=time.monotonic(); bucket=self.buckets[key]
  while bucket and now-bucket[0]>s.rate_limit_window_seconds: bucket.popleft()
  if len(bucket)>=s.rate_limit_requests:
   res=JSONResponse({"error":{"code":"RATE_LIMITED","message":"Too many requests."}},status_code=429,headers={"Retry-After":str(s.rate_limit_window_seconds)})
   return await res(scope,receive,send)
  bucket.append(now); await self.app(scope,receive,send)
