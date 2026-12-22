import sys,os,glob
from PIL import Image
S=sys.argv[1]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from grade import grade
P=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'public/'); n=80
for d in ('film/d','film/m','img/film'): os.makedirs(P+d,exist_ok=True)
have={int(os.path.basename(f)[:4]):f for f in glob.glob(S+'/film/seq/*.png')}
for i in range(n):
    f=have.get(round(float(f'{i/(n-1):.4f}')*1000)); 
    if not f: 
        for q in ('d','m'):
            if os.path.exists(P+f'film/{q}/{i:02d}.webp'): os.remove(P+f'film/{q}/{i:02d}.webp')
        continue
    if os.path.exists(P+f'film/d/{i:02d}.webp') and '-f' not in sys.argv: continue
    g=grade(Image.open(f),0,.75); g.save(P+f'film/d/{i:02d}.webp',quality=66,method=6); w=520; g.crop((640-w//2,0,640+w//2,720)).save(P+f'film/m/{i:02d}.webp',quality=62,method=6)
def st(src,name):
    gain=.5 if name=='side' else 1
    if src and os.path.exists(src): grade(Image.open(src),0,.75,gain).resize((1440,810),Image.LANCZOS).save(P+f'img/film/{name}.webp',quality=74,method=6)
key=lambda t:min(have.items(),key=lambda k:abs(k[0]-t))[1]
for a,b in ((60,'corridor'),(600,'doors'),(1000,'scales')): st(key(a),b)
for k in ('pan','side','hall'): st(next((x for x in (f'{S}/film/still/{k}.png',f'{S}/film/t2/{k}.png') if os.path.exists(x)),None),k)
print(len(have))
