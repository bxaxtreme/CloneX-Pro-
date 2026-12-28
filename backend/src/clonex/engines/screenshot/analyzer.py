from io import BytesIO
from PIL import Image,UnidentifiedImageError
def analyze_image(data):
 try: image=Image.open(BytesIO(data)).convert("RGB")
 except (UnidentifiedImageError,OSError) as exc:raise ValueError("Invalid image file.") from exc
 if image.width*image.height>24_000_000:raise ValueError("Image dimensions exceed processing limits.")
 thumb=image.copy();thumb.thumbnail((180,180));q=thumb.quantize(colors=8);pal=q.getpalette() or []
 colors=[]
 for count,index in sorted(q.getcolors() or [],reverse=True)[:8]:
  rgb=pal[index*3:index*3+3]
  if len(rgb)==3:colors.append({"hex":"#{:02X}{:02X}{:02X}".format(*rgb),"pixels":count})
 return {"width":image.width,"height":image.height,"dominant_colors":colors,"analysis_level":"dimensions and palette","limitations":["OCR and semantic vision model are not configured."]}
