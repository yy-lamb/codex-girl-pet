from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,math,hashlib
s=Path('build-manual-preview-v2.py').read_text()
exec(s[:s.index('rows=OrderedDict()')])
old=Image.open(OUT/'CodexGirl-manual-refined.png').convert('RGBA')
base=old.copy()
offsets=[(0,-2),(1,-2),(1,-1),(2,-1),(2,0),(2,1),(1,1),(1,2),(0,2),(-1,2),(-1,1),(-2,1),(-2,0),(-2,-1),(-1,-1),(-1,-2)]
# Original screen-left iris's visible colors, excluding the upper eyeliner and any surrounding fringe.
left_ap=polygon_mask(eye_defs[0][1])
right_ap=polygon_mask(eye_defs[1][1])
colors={(101,81,139,255),(145,114,201,255),(171,138,225,255),(217,202,251,255)}
srcs=[]
for dx,dy in offsets:
 src=gaze(dx*2,dy/.42)
 pix=[(x,y,src.getpixel((x,y))) for y in range(63,73) for x in range(50,63) if left_ap.getpixel((x,y)) and src.getpixel((x,y)) in colors]
 srcs.append((src,pix))
# choose a constant registration offset for all directions, avoiding upper lash conflict,
# rather than clipping the original iris in each frame.
opts=[]
for tx in [23,24,25,26]:
 for ty in [-5,-4,-3]:
  clash=0;out=0
  for src,pix in srcs:
   for x,y,c in pix:
    xx=x+tx;yy=y+ty
    if not(73<=xx<=85 and 59<=yy<=69):out+=1;continue
    if I.getpixel((xx,yy)) in (A,B):clash+=1
  opts.append((out*10+clash,abs(tx-25)+abs(ty+4),tx,ty,out,clash))
print(sorted(opts)[:6])
_,_,tx,ty,out,clash=min(opts)
print('constant iris placement offset',tx,ty,'out',out,'clash',clash)
looks=[]
for i,(src,pix) in enumerate(srcs):
 # clear only prior iris pixels from right aperture using same source sclera color;
 # retain any upper lash and outline outside the surface. No color blending.
 for y in range(61,70):
  for x in range(73,86):
   if right_ap.getpixel((x,y)) and src.getpixel((x,y)) in colors:src.putpixel((x,y),W)
 # direct copy of visible original iris, including the exact original palette.
 # No clipping against the right-side original mask.
 for x,y,c in pix:
  src.putpixel((x+tx,y+ty),c)
 # The empty corners/sclera outside old aperture should not be painted; original face remains.
 theta=math.radians(i*22.5);hd=round(2*math.sin(theta));vd=round(-2*math.cos(theta));im=np.asarray(src);o=im.copy()
 for y in range(92):
  f=1 if y<70 else (92-y)/22;xx=round(hd*f);yy=round(vd*f)
  for x in range(128):
   ox=x-xx;oy=y-yy
   o[y,x]=im[oy,ox] if 0<=ox<128 and 0<=oy<128 else (0,0,0,0)
 frame=center(Image.fromarray(o));looks.append(frame);r=9+i//8;c=i%8;base.paste(frame,(c*192,r*208))
assert base.crop((0,0,1536,9*208)).tobytes()==old.crop((0,0,1536,9*208)).tobytes()
assert len({hashlib.sha256(f.tobytes()).hexdigest() for f in looks})==16
base.save(OUT/'CodexGirl-manual-eyes-matched.png')
panel=Image.new('RGB',(960,535),'#f4f1ef');d=ImageDraw.Draw(panel)
for i,idx in enumerate((0,4,8,12)):
 im=looks[idx];x=i*240
 panel.paste(im,(x+24,22),im)
 c=im.crop((65,109,116,145)).resize((204,144),Image.Resampling.NEAREST)
 panel.paste(c,(x+18,280),c);d.text((x+72,4),['UP 0','RIGHT 90','DOWN 180','LEFT 270'][i],fill='black')
d.text((10,250),'Enlarged eyes - common iris template',fill='black')
panel.save(OUT/'matched-cardinals.png')
frames=[]
for f in looks:
 c=Image.new('RGB',(192,208),'#f4f1ef');c.paste(f,(0,0),f);frames.append(c.resize((384,416),Image.Resampling.NEAREST))
frames[0].save(OUT/'matched-looks.gif',save_all=True,append_images=frames[1:],duration=170,loop=0,optimize=True)
