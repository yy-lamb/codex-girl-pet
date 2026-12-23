from PIL import Image,ImageDraw
from math import sin,pi
orig=Image.open('idle-native128.png').convert('RGBA')
A=(40,24,66,255); C=(101,81,139,255); D=(145,114,201,255); E=(171,138,225,255); F=(217,202,251,255); H=(233,181,169,255); I=(255,224,204,255); J=(255,252,250,255)
base=orig.copy()
p=base.load()
# The regions expressly include the original upper lash, corner, lower outline, sclera and iris.
# Pixels outside the eye masks remain byte-for-byte the same as the reconstructed source.
left={
63:(52,59),64:(49,60),65:(45,60),66:(45,60),67:(45,60),68:(47,60),
69:(47,60),70:(47,60),71:(53,59)}
right={59:(81,88),60:(75,88),61:(75,87),62:(73,87),63:(73,87),
64:(74,86),65:(74,86),66:(75,85),67:(75,82),68:(76,79)}
for y,(a,b) in left.items():
 for x in range(a,b+1):
  # original lash extends outside skin toward the left bang; restore hair cluster there.
  if x<=47: color=E if y not in (65,66) else F
  elif x==48 and y>=67:color=F
  elif x==49 and y>=69:color=H
  elif x==50 and y>=69:color=H
  else: color=I
  p[x,y]=color
for y,(a,b) in right.items():
 for x in range(a,b+1):
  if x>=86: color=F if y<=63 else E
  elif x==85 and y>=64:color=H if y<=65 else E
  elif x==84 and y>=67:color=H
  else:color=I
  p[x,y]=color
closed=base.copy()
d=ImageDraw.Draw(closed)
# Original sleeping illustration uses one solid, tapered curved eyelash with no iris outline.
# Reproject its curve to the tilted idle head; one black line per eye.
d.line([(47,67),(50,69),(53,70),(56,69),(59,67),(61,66)],fill=A,width=2)
d.point((46,66),fill=A)
d.line([(74,63),(77,65),(80,65),(83,63),(86,60)],fill=A,width=2)
d.point((87,59),fill=A)
half=base.copy()
d=ImageDraw.Draw(half)
# Upper lids descend, lower lids remain fixed near y71 (left) / y68 (right).
# Redraw lower lid and narrow iris in source colors.
d.polygon([(48,66),(51,67),(56,67),(60,65),(61,66),(60,69),(58,71),(54,72),(51,71),(49,70)],fill=J)
d.polygon([(53,67),(59,66),(60,68),(58,71),(54,71),(52,69)],fill=D)
d.line([(53,70),(55,71),(58,70)],fill=F,width=1)
d.line([(48,66),(51,67),(55,68),(58,66),(61,65)],fill=A,width=2)
d.line([(50,70),(53,71),(56,71),(59,70)],fill=C,width=1)
d.polygon([(74,62),(77,63),(80,63),(84,60),(85,61),(84,64),(82,67),(79,69),(76,68),(75,66)],fill=J)
d.polygon([(77,63),(82,62),(83,64),(81,67),(79,68),(77,66)],fill=D)
d.line([(78,67),(80,67),(81,66)],fill=F,width=1)
d.line([(74,62),(77,63),(80,64),(83,62),(86,60)],fill=A,width=2)
d.line([(76,67),(79,68),(82,66)],fill=C,width=1)
for name,im in [('Blink-half-v2',half),('Blink-closed-v2',closed)]:im.save(name+'-native.png')
panel=Image.new('RGB',(768,295),'#f4f1ef')
for i,im in enumerate([orig,half,closed]):
 a=im.resize((256,256),Image.Resampling.NEAREST);panel.paste(a,(i*256,5),a)
 ImageDraw.Draw(panel).text((i*256+94,274),['Open','Half','Closed'][i],fill='black')
panel.save('Codex-blink-v2.png')
frames=[];dt=[]
for im,t in [(orig,1100),(half,100),(closed,160),(half,100),(orig,1100)]:
 can=Image.new('RGB',(152,152),'#f4f1ef');can.paste(im,(12,12),im);frames.append(can.resize((456,456),Image.Resampling.NEAREST));dt.append(t)
frames[0].save('Codex-blink-v2.gif',save_all=True,append_images=frames[1:],duration=dt,loop=0,optimize=True)
