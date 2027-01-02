import sys,os
from PIL import Image,ImageDraw
from concurrent.futures import ProcessPoolExecutor
def one(a):
    d,ls,o=a; H=1200; ims=[]
    for l in ls:
        im=Image.open(f'{d}/img/{l}.jpg').convert('RGB'); w,h=im.size; f=w/1400; k=H/h
        im=im.resize((int(w*k),H),Image.LANCZOS); g=ImageDraw.Draw(im); g.text((60,4),l,fill=(255,0,0))
        for y in range(100,int(h/f),100):
            yy=int(y*f*k); g.line((0,yy,14 if y%500 else 40,yy),fill=(255,0,0)); g.text((16,yy-5),str(y),fill=(255,0,0))
        ims.append(im)
    W=Image.new('RGB',(sum(i.size[0] for i in ims),H),(255,255,255)); x=0
    for i in ims: W.paste(i,(x,0)); x+=i.size[0]
    W.save(o,quality=85)
def make(d,leaves,per=3):
    os.makedirs(d+'/sheets',exist_ok=True); J=[(d,leaves[i:i+per],f'{d}/sheets/s{i//per+1:02d}.jpg') for i in range(0,len(leaves),per)]
    with ProcessPoolExecutor(4) as ex: list(ex.map(one,J))
    return len(J)
