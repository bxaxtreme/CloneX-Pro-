def build_spec(name,inspection=None,image=None):
 inspection=inspection or {}; heads=inspection.get("headings",[])
 sections=[{"type":"content","title":h["text"],"description":""} for h in heads[:20]]
 if not sections:sections=[{"type":"hero","title":inspection.get("title",name),"description":"Reconstruction starter"}]
 return {"name":name,"title":inspection.get("title",name),"sections":sections,
 "design_tokens":{"colors":(image or {}).get("dominant_colors",[]),"typography":{},"spacing":{}},
 "source_summary":{"url":inspection.get("url"),"section_count":len(sections)}}
