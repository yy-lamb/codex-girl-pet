from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import math, hashlib
source=Path('build-manual-preview-v2.py').read_text()
exec(source[:source.index('rows=OrderedDict()')])
old=Image.open(OUT/'CodexGirl-manual-candidate.png').convert('RGBA')
# Explicit unique native pixel offsets, holding the iris visible and restoring proper cardinal contrast.
offsets=[(0,-2),(1,-2),(1,-1),(2,-1),(2,0),(2,1),(1,1),(1,2),(0,2),(-1,2),(-1,1),(-2,1),(-2,0),(-2,-1),(-1,-1),(-1,-2)]
a=old.copy()
look=[]
for i,(dx,dy) in enumerate(offsets):
 th=math.radians(22.5*i)
 # Existing gaze scales x .5, y .42. Supply pre-scaled offsets to place iris exactly.
 src=gaze(2*dx,dy/.42)
 im=np.asarray(src);warped=im.copy()
 # 2px head movement anchored at lower neck, within source pixel grid.
 hd=round(2*math.sin(th));vd=round(-2*math.cos(th))
 for y in range(92):
  f=1 if y<70 else max(0,(92-y)/22)
  xx=round(hd*f);yy=round(vd*f)
  for x in range(128):
   ox=x-xx;oy=y-yy
   warped[y,x]=im[oy,ox] if 0<=oy<128 and 0<=ox<128 else (0,0,0,0)
 frame=center(Image.fromarray(warped));look.append(frame)
 row=9+i//8;col=i%8
 a.paste(frame,(col*192,row*208))
assert a.crop((0,0,1536,9*208)).tobytes()==old.crop((0,0,1536,9*208)).tobytes()
assert len({hashlib.sha256(f.tobytes()).hexdigest() for f in look})==16
a.save(OUT/'CodexGirl-manual-refined.png')
print('First 9 rows unchanged; unique direction frames',len({hashlib.sha256(f.tobytes()).hexdigest() for f in look}))
# Highlight 4 cardinals at actual sprite scale with enlarged face detail.
panel=Image.new('RGB',(960,535),'#f4f1ef');d=ImageDraw.Draw(panel)
for i,idx in enumerate((0,4,8,12)):
 im=look[idx];x=240*i
 panel.paste(im,(x+24,22),im)
 c=im.crop((65,109,116,145)).resize((204,144),Image.Resampling.NEAREST)
 panel.paste(c,(x+18,280),c)
 d.text((x+72,4),['UP 0','RIGHT 90','DOWN 180','LEFT 270'][i],fill='black')
d.text((10,250),'Enlarged eyes (same pixel grid)',fill='black')
panel.save(OUT/'refined-cardinals.png')
frames=[]
for f in look:
 c=Image.new('RGB',(192,208),'#f4f1ef');c.paste(f,(0,0),f);frames.append(c.resize((384,416),Image.Resampling.NEAREST))
frames[0].save(OUT/'refined-looks.gif',save_all=True,append_images=frames[1:],duration=170,loop=0,optimize=True)
