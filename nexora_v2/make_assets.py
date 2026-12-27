from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, subprocess
P=Path(__file__).parent/'assets';P.mkdir(exist_ok=True)
def font(n,b=False,serif=False):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVu'+('Serif' if serif else 'Sans')+('-Bold' if b else '')+'.ttf',n)
def text(d,x,y,v,n=32,c='#edf4ff',b=False,serif=False):d.text((x,y),v,font=font(n,b,serif),fill=c)
def rect(d,box,fill,outline=None,r=15):d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=2)
def base():
 im=Image.new('RGB',(1200,750),'#0b1424');d=ImageDraw.Draw(im)
 for i in range(0,1200,45):d.line((i,0,i,750),fill='#132436',width=1)
 for i in range(0,750,45):d.line((0,i,1200,i),fill='#132436',width=1)
 return im,d
def brand_art(name,sub,colors,fn,serif):
 im=Image.new('RGB',(1200,750),colors[0]);d=ImageDraw.Draw(im)
 text(d,55,45,'IDENTITY STUDY / FICTIONAL BRAND',18,colors[1],True)
 rect(d,(55,100,740,475),colors[2],r=22)
 text(d,110,175,name,93,colors[3],True,serif);text(d,115,300,sub,24,colors[3])
 rect(d,(765,100,1145,475),colors[1],r=22)
 # custom monogram form
 if serif:
  d.ellipse((865,170,1030,335),outline=colors[2],width=8);text(d,895,173,'A',116,colors[2],True,True)
 else:
  d.polygon([(850,175),(905,175),(955,300),(1000,175),(1055,175),(980,365),(930,365)],fill=colors[2])
 text(d,805,394,'MARK / MONOGRAM',19,colors[2],True)
 for i,c in enumerate(colors):
  rect(d,(55+i*275,510,310+i*275,620),c,outline=colors[1],r=8)
  text(d,67+i*275,643,c.upper(),21,colors[1],True)
 im.save(P/fn)
brand_art('AURORA','ROASTED WITH INTENTION', ['#eee7d6','#3f3025','#c69c6d','#241b18'],'aurora-brand.png',True)
brand_art('VERTEX','DESIGNED FOR WHAT’S NEXT', ['#0d1428','#b6d3ee','#677bf7','#071326'],'vertex-brand.png',False)
projects=[('flow','NEXORAFLOW','Workflow automation','#7ce3fa'),('data','NEXORADATA','Business analytics','#74edbd'),('sky','NEXORASKY','Aviation operations','#a9a4ff'),('studio','NEXORASTUDIO','Creative design','#f4bc82'),('finance','NEXORAFINANCE','Personal finance','#85c6ff')]
for key,name,sub,accent in projects:
 im,d=base();text(d,45,30,'NEXORATECH',22,accent,True);text(d,45,84,name,48,'#edf4ff',True);text(d,48,148,sub,23,'#a6b7cc')
 if key=='flow':
  for i,(a,b) in enumerate([('01','TEXT INPUT'),('02','RULES ENGINE'),('03','REPLY DRAFT')]):
   x=55+i*385;rect(d,(x,260,x+320,425),'#172b40','#38536b');text(d,x+23,285,a,24,accent,True);text(d,x+23,342,b,23,b=True)
   if i<2:d.line((x+320,342,x+380,342),fill=accent,width=4)
  rect(d,(55,475,1145,621),'#122437','#38536b');text(d,78,495,'Output preview',21,accent,True);text(d,78,544,'Technical queue  •  Priority: High  •  Draft ready',25)
 elif key=='data':
  for i,(lab,val) in enumerate([('REVENUE','$1,840'),('VALID ROWS','8'),('REJECTED','2')]):
   x=55+i*370;rect(d,(x,220,x+345,340),'#172b40','#38536b');text(d,x+22,237,lab,18,'#abc3d5');text(d,x+22,270,val,33,accent,True)
  for i,(lab,v) in enumerate([('Electronics',710),('Home',590),('Office',300),('Accessories',240)]):
   y=375+i*60;text(d,55,y,lab,24);rect(d,(255,y+8,1120,y+28),'#263b50',r=8);rect(d,(255,y+8,255+int(865*v/710),y+28),accent,r=8)
 elif key=='sky':
  rect(d,(55,220,1145,610),'#142437','#38536b');text(d,80,240,'SIMULATED FLIGHT SCHEDULE',24,accent,True)
  for i,(a,b,c) in enumerate([('NX101','ISB → KHI','08:00 – 10:00'),('NX202','LHE → ISB','09:30 – 10:30'),('NX303','KHI → LHE','12:00 – 14:00')]):
   y=300+i*95;d.line((80,y-6,1120,y-6),fill='#38536b',width=2);text(d,80,y+10,a,26,b=True);text(d,365,y+10,b,28,accent);text(d,770,y+10,c,24)
 elif key=='studio':
  for i,fn in enumerate(['aurora-brand.png','vertex-brand.png']):
   art=Image.open(P/fn).resize((535,334));im.paste(art,(55+i*555,230))
  text(d,58,600,'Two original identity systems  /  Silent motion sample',25,accent,True)
 else:
  rect(d,(65,213,620,650),'#172b40','#38536b',28);text(d,100,245,'Your balance',26,'#a6b7cc');text(d,100,295,'$1,618',65,accent,True);text(d,100,407,'Expenses',23,'#a6b7cc');text(d,100,445,'$182 / $500',35,b=True);rect(d,(100,515,580,530),'#34465c');rect(d,(100,515,275,530),accent)
  for i,(a,b) in enumerate([('Groceries','− $94'),('Internet','− $36'),('Transport','− $52')]):
   y=230+i*120;rect(d,(655,y,1145,y+100),'#172b40','#38536b');text(d,680,y+18,a,25);text(d,680,y+53,b,24,accent,True)
 text(d,45,705,'INDEPENDENT PROTOTYPE  /  SAMPLE DATA & CONCEPT ART',17,'#a6b7cc',True);im.save(P/(key+'.png'))
# 8-second original silent motion design (720p; 24fps).
w,h=960,540;fps=24;duration=8
proc=subprocess.Popen(['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','23',str(P/'nexora-motion.mp4')],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
for i in range(fps*duration):
 t=i/fps;im=Image.new('RGB',(w,h),'#0b1424');d=ImageDraw.Draw(im)
 for j in range(10):
  x=int((j*135+30*t)%1100)-60;d.line((x,0,x-220,h),fill='#142c40',width=2)
 phase=min(2,int(t/2.65));local=t-phase*2.65;slide=max(0,int(90*(1-min(1,local*2.5))**2))
 title,sub=[('NEXORATECH','Technology with intention.'),('AUTOMATE.','Smarter systems for everyday work.'),('CREATE.','Practical software. Thoughtful design.')][phase]
 d.rounded_rectangle((60,60,900,480),radius=28,outline='#35526f',width=2);text(d,94,91,'NEXORATECH / MOTION STUDY',17,'#7ce3fa',True)
 text(d,95+slide,205,title,62,'#edf4ff',True);text(d,98+slide,290,sub,28,'#7ce3fa')
 rect(d,(97,392,862,401),'#263b50',r=4);rect(d,(97,392,97+int(765*(i+1)/(fps*duration)),401),'#7ce3fa',r=4)
 proc.stdin.write(im.tobytes())
proc.stdin.close()
assert proc.wait()==0
