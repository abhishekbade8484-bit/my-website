import sys,numpy as np
from PIL import Image,ImageFilter
def grade(im,grain=0,warm=1.0,gain=1.0):
    im=im.convert('RGB'); a=np.asarray(im,np.float32)/255*gain; a=np.clip(a,0,1)
    R,G,B=a[...,0],a[...,1],a[...,2]; rd=np.clip((R*.35-B-.06)*20,0,1)*np.clip((.5-R)*8,0,1); bl=np.clip((B-R)*9,0,1); a=a*(1-.55*rd[...,None]); a=a*(1-bl[...,None])+a*np.array([.62,.62,.6],np.float32)*bl[...,None]
    b=np.asarray(Image.fromarray((np.clip((a-.55)/.45,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(im.width/45)),np.float32)/255
    a=1-(1-a)*(1-b*np.array([.42,.27,.13],np.float32))
    l=(a@np.array([.3,.59,.11],np.float32))[...,None]
    a=np.clip(a,0,1); lc=lambda v:v*.42+v*v*(3-2*v)*.58
    a=.35*lc(a)+.65*a*(lc(l)/np.maximum(l,1e-4)); l=np.clip((a@np.array([.3,.59,.11],np.float32))[...,None],0,1)
    a=l+(a-l)*(.62+.42*np.clip(l*3.2,0,1))
    sh=(1-l)**3; hi=l**1.4
    a+=sh*np.array([-.012,.004,.014],np.float32)+hi*np.array([.045,.0,-.055],np.float32)*warm
    h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w]; r=((x/w-.5)**2*1.1+(y/h-.5)**2*1.2); a*=(1-np.clip(r-.08,0,1)*1.05)[...,None]
    if grain: a+=np.random.default_rng(1).normal(0,grain,a.shape[:2])[...,None]
    return Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
