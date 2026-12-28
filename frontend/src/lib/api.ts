const BASE=process.env.NEXT_PUBLIC_API_URL||"http://localhost:8000";let token:string|undefined;
export function setToken(v:string){token=v}
export async function api<T>(path:string,init:RequestInit={}):Promise<T>{
 const headers=new Headers(init.headers);if(!(init.body instanceof FormData))headers.set("Content-Type","application/json");if(token)headers.set("Authorization",`Bearer ${token}`);
 const res=await fetch(`${BASE}/api/v1${path}`,{...init,headers,cache:"no-store"});
 if(!res.ok){const body=await res.json().catch(()=>({}));throw new Error(body?.error?.message||body?.detail||`Request failed (${res.status})`)}
 return res.json() as Promise<T>;
}
