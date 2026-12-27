"""Backgrounds: dawn / day / night skies and the cloud-bank wipe (PNG, dithered so gradients don't band)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R=np.random.default_rng(5); W,H=1080,1920
def grad(st):
    y=np.linspace(0,1,H); a=np.stack([np.interp(y,[s[0] for s in st],[s[1][k] for s in st]) for k in range(3)],-1)
    return np.repeat(a[:,None],W,1)
def puff(d,x,y,s,f,q):
    for k in range(9): u=(k-4)*.4; r=s*(.36+.22*np.cos(u*1.05)+q.uniform(-.05,.05)); d.ellipse([x+u*s-r,y-r*1.05-.12*s*np.cos(u),x+u*s+r,y+r*.8],fill=f)
def sky(name,st,cl,stars=0):
    im=Image.fromarray(np.clip(grad(st)+R.normal(0,1.6,(H,W,1)),0,255).astype('uint8')).convert('RGBA'); q=np.random.default_rng(len(name))
    for x,y,s,c,b in cl:
        l=Image.new('RGBA',(W,H),c[:3]+(0,)); puff(ImageDraw.Draw(l),x,y,s,c,q); im=Image.alpha_composite(im,l.filter(ImageFilter.GaussianBlur(b)))
    d=ImageDraw.Draw(im)
    for _ in range(stars): x,y,r=q.uniform(0,W),q.uniform(0,1500),q.uniform(1,3.4); d.ellipse([x-r,y-r,x+r,y+r],fill=(255,240,210,int(q.uniform(90,230))))
    im.convert('RGB').save(f'public/{name}.png')
w=(255,255,255)
sky('dawn',[(0,(137,197,240)),(.3,(255,226,190)),(.62,(255,188,132)),(1,(255,140,84))],[(90,330,130,w+(150,),5),(1010,560,150,w+(130,),6),(180,1560,300,(255,226,200,190),9),(860,1640,360,(255,214,184,200),9),(480,1840,420,(255,238,222,230),8)])
sky('day',[(0,(109,185,238)),(.5,(196,227,247)),(1,(255,240,220))],[(980,300,170,w+(190,),5),(60,1000,170,w+(170,),6),(900,1560,330,w+(200,),8),(180,1680,360,w+(220,),8),(600,1870,420,w+(245,),7)])
sky('night',[(0,(10,24,56)),(.55,(20,44,96)),(.85,(60,66,128)),(1,(190,96,96))],[(140,1660,320,(40,62,120,190),9),(900,1720,360,(52,66,126,200),9),(520,1900,420,(84,76,132,220),8)],110)
cw,ch=1900,2040; l=Image.new('RGBA',(cw,ch),(255,250,244,0)); d=ImageDraw.Draw(l); q=np.random.default_rng(2); d.rectangle([330,0,1570,ch],fill=(255,250,244,255))
for y in range(0,ch+1,170):
    for x in (330,1570): r=q.uniform(150,230); d.ellipse([x-r,y-r,x+r,y+r],fill=(255,250,244,255))
s=Image.new('RGBA',(cw,ch),(0,0,0,0)); e=ImageDraw.Draw(s)
for _ in range(46): x,y,r=q.uniform(300,1600),q.uniform(0,ch),q.uniform(110,240); e.ellipse([x-r,y-r+26,x+r,y+r+26],fill=(255,206,170,46)); e.ellipse([x-r,y-r,x+r,y+r],fill=(255,251,246,235))
s=s.filter(ImageFilter.GaussianBlur(5)); s.putalpha(Image.fromarray(np.minimum(np.array(s)[...,3],np.array(l.filter(ImageFilter.GaussianBlur(3)))[...,3]))); Image.alpha_composite(l,s).filter(ImageFilter.GaussianBlur(1.5)).save('public/cloud.png')
