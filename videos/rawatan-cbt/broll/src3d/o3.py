# domino chain: thought -> feeling -> behaviour ... until a yellow block drops in and stops it
from common import *
s=reset(world=(.75,.85,1),strength=.5,samples=24,bounces=5)
pap=mat('pp',(.50,.66,.95),.75); pk=mat('p',(.95,.11,.3),.28,coat=.4); bl=mat('b',(.03,.1,.85),.28,coat=.4); ye=mat('y',(1,.66,.02),.28,coat=.4); dot=mat('w',(.97,.97,.95),.4)
box('fl',(60,60,.2),(0,0,-.1),pap,0); box('bk',(60,.2,30),(3,14,10),pap,0)
H,W,S=1.0,.16,.56; N=11; X=lambda i:i*S
def face(phi,x): return Vector((x-W*math.cos(phi),W*math.sin(phi))),Vector((math.sin(phi),math.cos(phi)))
def lean(phn,x,xn):   # largest tilt of a domino at pivot x that still touches the face of the next one
    q,d=face(phn,xn); lo,hi=0,1.5
    def pen(a):
        if a<=phn-1e-6: return False
        c=Vector((x+H*math.sin(a),H*math.cos(a)))-q; u=c.dot(d); n=c.x*d.y-c.y*d.x
        if u<=H: return n>0
        t=q+d*H-Vector((x,0)); e=Vector((math.sin(a),math.cos(a))); return (t.x*e.y-t.y*e.x)<0
    for _ in range(30):
        m=(lo+hi)/2
        if pen(m): hi=m
        else: lo=m
    return lo
D=[]
for i in range(N+4):
    if i==N: D.append(None); continue
    e=link(bpy.data.objects.new('e',None)); e.location=(X(i),0,0); o=box('d',(W,.62,H),(-W/2,0,H/2),pk if i<N else bl,.03,4); o.parent=e
    for y,z in ((-.13,.3),(.13,.3),(0,.5),(-.13,.7),(.13,.7)) if i%2 else ((0,.3),(-.13,.7),(.13,.7)):
        q=sphere('o',.055,(-W-.0,y,z),dot,20,(.25,1,1)); q.parent=e
    l=box('l',(.012,.5,.02),(-W-.002,0,.5),dot,0) if not i%2 else None
    if l: l.parent=e
    D.append(e)
bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
pc=math.asin((S-W)/H); t0=14; dt=(134-t0)/N
for f in range(1,182):
    u=(f-t0)/dt; k=int(max(0,u)); p=max(0,u)-k; ph=[0]*N
    if k>=N: k=N-1; p=1
    if u>0:
        ph[k]=pc*p**1.7
        for i in range(k-1,-1,-1): ph[i]=lean(ph[i+1],X(i),X(i+1))
    for i in range(N): D[i].rotation_euler=(0,ph[i],0); D[i].keyframe_insert('rotation_euler',frame=f)
blk=box('stop',(.34,.95,1.25),(X(N)-W/2+.09,0,.625),ye,.05,5)
for f,z in ((1,6),(110,6),(122,.625),(125,.75),(129,.625)): blk.location.z=z; blk.keyframe_insert('location',frame=f)
area((1,-5,6),(3,0,.3),2.5,520,(1,.95,.86)); area((8,3,4),(4,0,.5),2,220,(.85,.92,1))
camera([(1,(-1.4,-4.4,3.2),(.9,0,.45)),(118,(3.6,-4.7,3.1),(5.3,0,.42)),(181,(4.2,-4.4,2.8),(5.7,0,.45))],lens=40,fstop=5,focus=(5,0,.5))
s.view_settings.look='AgX - Punchy'; s.view_settings.exposure=.75
run('o3',181)
