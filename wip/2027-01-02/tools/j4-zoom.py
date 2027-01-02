# usage: python3 -I zoom.py OUTNAME.png LEAF:y0:y1[:x0:x1] ...
# y and x are read off the red ruler of the sheets (page scaled to 1400 wide). Several bands are stacked. OUTNAME is written in out/
import sys,os
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__)); Z=1.6; ps=[]
for a in sys.argv[2:]:
    v=a.split(':'); l=v[0]; n=[int(x) for x in v[1:]]; y0,y1=n[:2]; x0,x1=n[2:4] if len(n)>=4 else (90,1310)
    im=Image.open(f'{H}/img/{l}.jpg').convert('L'); f=im.size[0]/1400
    c=im.crop((int(x0*f),max(0,int(y0*f)),int(x1*f),min(im.size[1],int(y1*f)))); z=Z if x1-x0>700 else 2000/(x1-x0)
    ps.append((a,c.resize((int((x1-x0)*z),int(c.size[1]/f*z)),Image.LANCZOS)))
W=max(c.size[0] for _,c in ps); T=sum(c.size[1]+22 for _,c in ps); s=Image.new('L',(W,T),255); d=ImageDraw.Draw(s); y=0
for a,c in ps: d.text((4,y+4),a,fill=0); s.paste(c,(0,y+20)); y+=c.size[1]+22
o=f'{H}/out/'+os.path.basename(sys.argv[1]); s.save(o); print(o,s.size,'(over 2500 tall: use fewer bands)' if T>2500 else '')
