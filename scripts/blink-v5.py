from PIL import Image,ImageDraw
from math import atan2, degrees
import runpy
ns=runpy.run_path('blink-v2.py')
orig=ns['orig'];base=ns['base'];A=ns['A'];C=ns['C']
half=base.copy();closed=base.copy()
# Anchors on original dark upper lashes: left (46,65)->(58,63); right (73,62)->(88,59).
# Match their upward-right tilt; keep each closure center as in v4.
eyes=[(49,61,69,67,50,60),(74,86,65,63,75,84)]
for x0,x1,y0,y1,iris0,iris1 in eyes:
 def mid(x): return y0+(y1-y0)*(x-x0)/(x1-x0)
 for x in range(iris0,iris1+1):
  middle=round(mid(x))
  for y in range(middle-1,middle+2):
   half.putpixel((x,y),orig.getpixel((x,y)))
 d=ImageDraw.Draw(half)
 d.line([(x0,y0-2),(x1,y1-2)],fill=A,width=2)
 d.line([(x0+1,round(mid(x0+1))+2),(x1-1,round(mid(x1-1))+2)],fill=C,width=1)
 d=ImageDraw.Draw(closed)
 d.line([(x0,y0),(x1,y1)],fill=A,width=2)
 print(x0,x1,'angle',degrees(atan2(y0-y1,x1-x0)),'center',((x0+x1)/2,(y0+y1)/2))
for name,im in [('Blink-half-v5',half),('Blink-closed-v5',closed)]:im.save(name+'-native.png')
# cropped strip, homogeneous eye positional registration.
detail=Image.new('RGB',(780,220),'#f4f1ef')
for i,im in enumerate([orig,half,closed]):
 a=im.crop((39,54,91,77)).resize((260,115),Image.Resampling.NEAREST);detail.paste(a,(260*i,35),a)
 ImageDraw.Draw(detail).text((i*260+90,175),['Open','Half','Closed'][i],fill='black')
detail.save('Codex-blink-v5-detail.png')
panel=Image.new('RGB',(768,295),'#f4f1ef')
for i,im in enumerate([orig,half,closed]):
 a=im.resize((256,256),Image.Resampling.NEAREST);panel.paste(a,(i*256,5),a)
 ImageDraw.Draw(panel).text((i*256+89,274),['Open','Half','Closed'][i],fill='black')
panel.save('Codex-blink-v5.png')
frames=[];dt=[]
for im,t in [(orig,1100),(half,90),(closed,150),(half,90),(orig,1100)]:
 can=Image.new('RGB',(152,152),'#f4f1ef');can.paste(im,(12,12),im);frames.append(can.resize((456,456),Image.Resampling.NEAREST));dt.append(t)
frames[0].save('Codex-blink-v5.gif',save_all=True,append_images=frames[1:],duration=dt,loop=0,optimize=True)
