from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math
import numpy as np
from collections import OrderedDict
P=Path('.'); OUT=P/'manual-animation'; OUT.mkdir(exist_ok=True)
I=Image.open(P/'idle-native128.png').convert('RGBA')
H=Image.open(P/'Blink-half-v5-native.png').convert('RGBA')
C=Image.open(P/'Blink-closed-v5-native.png').convert('RGBA')
states={s:Image.open(P/(s+'-native128.png')).convert('RGBA') for s in ['waiting','thinking','working','sleeping','happy']}
A=(40,24,66,255); B=(75,50,108,255); D=(145,114,201,255); E=(171,138,225,255); F=(217,202,251,255); W=(255,252,250,255); SK=(255,224,204,255); BL=(231,157,173,255)
def polygon_mask(points):
 m=Image.new('1',(128,128));ImageDraw.Draw(m).polygon(points,fill=1);return m
# Individual iris surfaces with their original highlights and shading.
eye_defs=[
 ([(53,64),(60,64),(61,68),(61,70),(59,71),(55,71),(53,68)],[(50,65),(61,64),(62,67),(61,71),(55,72),(51,70),(50,67)]),
 ([(75,63),(82,62),(83,64),(82,67),(80,68),(77,68),(75,66)],[(73,63),(83,62),(84,65),(83,68),(78,69),(75,68),(73,66)])
]
def gaze(dx,dy):
 im=I.copy()
 for n,(iris_pts,ap_pts) in enumerate(eye_defs):
  mask=polygon_mask(iris_pts); aperture=polygon_mask(ap_pts)
  box=mask.getbbox()
  sprite=I.crop(box)
  alpha=mask.crop(box).convert("L")
  sprite.putalpha(alpha)
  # keep the entire original iris surface with its colored lower band and reflection.
  # slightly smaller iris allows it to travel inside the fixed aperture without losing a pupil.
  sprite=sprite.resize((max(5,sprite.width-2),max(5,sprite.height-2)),Image.Resampling.NEAREST)
  for y in range(55,75):
   for x in range(45,89):
    if mask.getpixel((x,y)) and I.getpixel((x,y)) not in [A,B]: im.putpixel((x,y),W)
  # Center over original iris, then displace by a smaller angle-dependent amount.
  cx=(box[0]+box[2])/2;cy=(box[1]+box[3])/2
  nx=round(cx-sprite.width/2+dx*.50);ny=round(cy-sprite.height/2+dy*.42)
  for y in range(sprite.height):
   for x in range(sprite.width):
    c=sprite.getpixel((x,y));xx=nx+x;yy=ny+y
    if c[3] and c not in [A,B] and 0<=xx<128 and 0<=yy<128 and aperture.getpixel((xx,yy)) and I.getpixel((xx,yy)) not in [A,B]:
      im.putpixel((xx,yy),c)
 return im
def center(src,x=0,y=0):
 im=Image.new('RGBA',(192,208));im.alpha_composite(src,(32+x,62+y));return im
def move_wings(src,dy):
 # bend attached wings only, progressively lifting the tips, zero at shoulder connections.
 if not dy:return src.copy()
 a=np.asarray(src);o=a.copy()
 for y in range(70,110):
  for x in list(range(0,33))+list(range(95,128)):
   tip=(32-x)/32 if x<=32 else (x-95)/32
   fade=max(0,min(1,(y-70)/5,(110-y)/5))
   sy=round(y-dy*tip*fade)
   if 0<=sy<128:o[y,x]=a[sy,x]
 return Image.fromarray(o)
def lean_flight(direction,n):
 dx=direction*3; eye=gaze(dx,0)
 wing=move_wings(eye,round(4*math.sin(n*2*math.pi/8)))
 # Head and wings already lead direction. Small body-side lean for a floating bust.
 out=center(wing,x=direction*3,y=round(-2-3*abs(math.sin(n*2*math.pi/8))))
 return out.rotate(-direction*4,resample=Image.Resampling.NEAREST,center=(96,126),fillcolor=(0,0,0,0))
def bow_pose(src,k):
 # a gentle anchored movement of the raised hand from the original waiting portrait;
 # pivot at wrist, only its local crop is moved by one pixel at a time.
 im=src.copy()
 # The raised palm is left of neck (approx x25–45, y82–91).
 # keep palm connected to sleeve; use column-weighted displacement toward tip.
 a=np.asarray(src);o=a.copy()
 for y in range(77,99):
  for x in range(24,46):
   f=max(0,min(1,(45-x)/18,(y-77)/3,(99-y)/3))
   yy=round(y-k*f)
   if 0<=yy<128:o[y,x]=a[yy,x]
 return Image.fromarray(o)
rows=OrderedDict()
rows['idle']=[center(I,0,0),center(I,0,-1),center(H,0,-1),center(C,0,0),center(H,0,0),center(I,0,0)]
rows['running-right']=[lean_flight(1,k) for k in range(8)]
rows['running-left']=[lean_flight(-1,k) for k in range(8)]
rows['waving']=[center(bow_pose(states['waiting'],a),0,0) for a in [0,-3,2,0]]
rows['jumping']=[center(move_wings(I,w),0,y) for w,y in [(0,0),(2,-14),(-3,-27),(2,-14),(0,0)]]
# Distinct failure response: source closed/sleeping posture dips, trembles, and returns.
rows['failed']=[center(I),center(H,0,1),center(states['sleeping'],0,3),center(states['sleeping'],-2,4),center(states['sleeping'],2,4),center(states['sleeping'],0,3),center(H,0,1),center(I)]
rows['waiting']=[center(states['waiting'],0,y) for y in [0,-1,-2,-1,0,0]]
# Animate keyboard hand regions slightly, retaining original keyboard art, in work row.
def typing(src,k):
 a=np.asarray(src);o=a.copy()
 for x0,x1,dy in [(45,58,k),(70,83,-k)]:
  for y in range(103,113):
   for x in range(x0,x1):
    f=max(0,min(1,(y-103)/2,(113-y)/2,(x-x0+1)/3,(x1-x)/3))
    yy=round(y-dy*f)
    if 0<=yy<128:o[y,x]=a[yy,x]
 return Image.fromarray(o)
rows['running']=[center(typing(states['working'],k),0,y) for k,y in [(0,0),(1,0),(0,-1),(-1,0),(0,0),(1,0)]]
rows['review']=[center(states['thinking'],0,y) for y in [0,-1,-2,-1,0,0]]
# Sixteen gaze directions: exact-angle whole-iris shift; anchored torso/head silhouette.
looks=[]
for idx in range(16):
 theta=math.radians(22.5*idx)
 dx=round(4*math.sin(theta));dy=round(-3*math.cos(theta))
 # Subtle natural head movement follows gaze. Body from y~90 downward stays fixed.
 src=gaze(dx,dy); a=np.asarray(src);out=a.copy()
 hd=round(1.5*math.sin(theta));vd=round(-math.cos(theta))
 for y in range(0,92):
  f=1 if y<70 else max(0,(92-y)/22)
  xx=round(hd*f);yy=round(vd*f)
  for x in range(128):
   ox=x-xx;oy=y-yy
   out[y,x]=a[oy,ox] if 0<=oy<128 and 0<=ox<128 else (0,0,0,0)
 looks.append(center(Image.fromarray(out)))
rows['look-row-9']=looks[:8];rows['look-row-10']=looks[8:]
atlas=Image.new('RGBA',(1536,2288))
for row,(name,frames) in enumerate(rows.items()):
 for col,frame in enumerate(frames):
  atlas.alpha_composite(frame,(col*192,row*208))
 if name=='idle':atlas.alpha_composite(center(I),(6*192,row*208))
atlas.save(OUT/'CodexGirl-manual-candidate.png')
# Compact native-resolution direction and action previews for real QA.
for group,seq in [('look',looks),*[(k,v) for k,v in rows.items() if not k.startswith('look')]]:
 sheet=Image.new('RGB',(192*len(seq),208),'#ede9ed')
 for i,f in enumerate(seq):sheet.paste(f,(192*i,0),f)
 sheet.save(OUT/(group+'-strip.png'))
 gif=[]
 for f in seq:
  c=Image.new('RGB',f.size,'#f4f1ef');c.paste(f,(0,0),f);gif.append(c.resize((384,416),Image.Resampling.NEAREST))
 durations=[850,90,90,130,90,850] if group=='idle' else [100]*len(gif)
 gif[0].save(OUT/(group+'.gif'),save_all=True,append_images=gif[1:],duration=durations,loop=0,optimize=True)
# Contact sheet with all full 73-frame cells, at a 0.65 scale.
w,h=124,134
sheet=Image.new('RGB',(8*w+180,11*h),'#f4f1ef');d=ImageDraw.Draw(sheet)
for ri,(k,seq) in enumerate(rows.items()):
 d.text((5,ri*h+55),k,fill='black')
 for ci,fr in enumerate(seq):
  fr=fr.resize((w,h),Image.Resampling.NEAREST)
  sheet.paste(fr,(180+ci*w,ri*h),fr)
sheet.save(OUT/'CodexGirl-manual-contact.png')
print('rows',[(k,len(v)) for k,v in rows.items()])
