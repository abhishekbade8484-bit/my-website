import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
O=sys.argv[1]+'/obj/tex/'; F='/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'; fr='/usr/share/fonts/truetype/freefont/Free%s.ttf'
f=lambda s,b='':ImageFont.truetype(F%b,s); it=lambda s:ImageFont.truetype(fr%'SerifItalic',s)
def paper(w,h,c=(244,241,232)): return Image.new('RGB',(w,h),c)
rng=np.random.default_rng(4)
def lines(d,x,y,w,n,lh,h,col=(60,62,64)):   # greeked body text
    for i in range(n):
        e=x+(w if i<n-1 else w*.55); cx=x
        while cx<e-20:
            k=int(rng.integers(22,96)); k=min(k,int(e-cx)); d.rounded_rectangle([cx,y,cx+k,y+h],h//2,fill=col); cx+=k+12
        y+=lh
    return y
# cheque
im=paper(2000,900,(226,236,226)); d=ImageDraw.Draw(im)
for i in range(0,2000,14): d.line([(i,0),(i-500,900)],fill=(214,227,215),width=3)
d.rectangle([24,24,1976,876],outline=(92,124,104),width=5)
d.text((80,70),'Pay',font=f(44),fill=(40,60,50)); d.line([(190,205),(1500,205)],fill=(60,90,74),width=3)
d.text((80,150),'to',font=f(44),fill=(40,60,50)); d.text((80,280),'Rupees',font=f(44),fill=(40,60,50)); d.line([(280,330),(1500,330)],fill=(60,90,74),width=3); d.line([(80,430),(1300,430)],fill=(60,90,74),width=3)
d.rectangle([1400,370,1900,480],outline=(60,90,74),width=4); d.text((1424,392),'₹',font=f(60),fill=(40,60,50))
for i in range(8): d.rectangle([1360+i*68,70,1420+i*68,140],outline=(60,90,74),width=3)
d.line([(1380,720),(1900,720)],fill=(60,90,74),width=3); d.text((1400,735),'Signature',font=f(34),fill=(60,90,74)); d.text((520,790),'"000000"   000000000:   000000"',font=f(44,'Mono') if 0 else ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',44),fill=(30,40,35))
st=Image.new('RGBA',(1100,300),(0,0,0,0)); s=ImageDraw.Draw(st); s.rounded_rectangle([10,10,1090,290],26,outline=(176,36,22,235),width=16); s.text((550,150),'RETURNED',font=f(150,'-Bold'),fill=(176,36,22,235),anchor='mm'); st=st.rotate(9,expand=True,resample=3); im.paste(st,(170,360),st); im.save(O+'cheque.png')
# notice / contract
def doc(name,title,sig=False,fields=False):
    im=paper(1400,1980); d=ImageDraw.Draw(im); d.text((130,150),title,font=f(74,'-Bold'),fill=(28,32,34)); d.line([(130,270),(1270,270)],fill=(28,32,34),width=5); y=340
    if fields:
        for t in ('Name','Address','Date'): d.text((130,y),t,font=f(42),fill=(60,62,64)); d.line([(400,y+50),(1270,y+50)],fill=(120,122,124),width=3); y+=100
        y+=40
    for n in (5,6,4): y=lines(d,130,y,1140,n,46,15)+50
    if sig: d.line([(760,1760),(1270,1760)],fill=(28,32,34),width=4); d.text((760,1778),'Employee',font=f(38),fill=(60,62,64)); d.line([(130,1760),(620,1760)],fill=(28,32,34),width=4); d.text((130,1778),'Employer',font=f(38),fill=(60,62,64))
    im.save(O+name+'.png')
doc('notice','Notice to appear',fields=True); doc('contract','Employment agreement',sig=True)
# floor plan
im=paper(2000,1500,(236,240,234)); d=ImageDraw.Draw(im); K=(44,70,62)
def W(*p): d.line(p,fill=K,width=20)
W((200,180),(1800,180));W((200,180),(200,1320));W((200,1320),(820,1320));W((1060,1320),(1800,1320));W((1800,180),(1800,1320));W((900,180),(900,560));W((900,760),(900,860));W((200,860),(560,860));W((760,860),(1300,860));W((1300,860),(1300,1000));W((1300,1190),(1300,1320));W((1300,180),(1300,420));W((1300,600),(1300,860))
for x,y,r,a,b in ((900,560,200,0,90),(560,860,200,270,360),(820,1320,240,270,360),(1300,1000,190,90,180),(1300,420,180,90,180)): d.arc([x-r,y-r,x+r,y+r],a,b,fill=K,width=5)
for x,t in ((440,'Bedroom'),(1000,'Kitchen'),(1440,'Bath')): d.text((x,470),t,font=f(46),fill=K)
d.text((480,1060),'Living room',font=f(46),fill=K); d.text((1430,1060),'Balcony',font=f(46),fill=K)
d.line([(200,90),(1800,90)],fill=K,width=4)
for x in (200,900,1300,1800): d.line([(x,70),(x,110)],fill=K,width=4)
im.save(O+'plan.png')
# receipt
im=paper(700,1500,(246,244,238)); d=ImageDraw.Draw(im); d.text((350,90),'Tax invoice',font=f(66,'-Bold'),fill=(30,32,34),anchor='mm'); y=200
for i in range(9): k=int(rng.integers(180,360)); d.rounded_rectangle([60,y,60+k,y+16],8,fill=(70,72,74)); d.rounded_rectangle([540,y,640,y+16],8,fill=(70,72,74)); y+=64
d.line([(60,y),(640,y)],fill=(30,32,34),width=4); d.text((60,y+30),'Total',font=f(54,'-Bold'),fill=(30,32,34)); d.rounded_rectangle([470,y+46,640,y+74],10,fill=(30,32,34)); y+=170
x=80
while x<620: k=int(rng.integers(3,12)); d.rectangle([x,y,x+k,y+190],fill=(30,32,34)); x+=k+int(rng.integers(4,12))
im.save(O+'receipt.png')
