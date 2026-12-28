from bs4 import BeautifulSoup
def parse_html(url,raw):
 soup=BeautifulSoup(raw,"html.parser")
 for n in soup(["script","style","noscript","iframe"]):n.decompose()
 return {"url":url,"title":soup.title.get_text(" ",strip=True) if soup.title else "Untitled",
 "headings":[{"level":int(h.name[1]),"text":h.get_text(" ",strip=True)[:180]} for h in soup.find_all(["h1","h2","h3"])[:40]],
 "sections":[{"tag":n.name,"text":n.get_text(" ",strip=True)[:240],"classes":n.get("class",[])[:8]} for n in soup.find_all(["header","nav","main","section","article","footer"])[:60]],
 "images":[{"src":i.get("src") or i.get("data-src"),"alt":(i.get("alt") or "")[:160]} for i in soup.find_all("img")[:80] if i.get("src") or i.get("data-src")],
 "analysis_level":"Public DOM metadata only"}
