# oblong white tablets drift through a dawn sky
import sk; from sk import *
s=start(world=(.75,.8,.95),strength=.35,samples=28,bounces=5); random.seed(7); sky(7,z=0)
wh=mat('t',(.96,.96,.95),.34,coat=.25,sss=.05); cw=mat('c',(1,.86,.78),.95,sss=.12)
def tablet():
    # stadium outline, domed, with a score line
    n=64; L,R,H=.33,.36,.17; rings=[(1,-.45),(1,.45),(.965,.72),(.88,.9),(.7,1.02),(.4,1.1),(.0001,1.12)]; v=[];f=[]
    def ring(k,z,sg):
        for i in range(n):
            a=2*math.pi*i/n; x=R*k*math.cos(a)+(L*(k**.5 if k<1 else 1) if math.cos(a)>=0 else -L*(k**.5 if k<1 else 1)); y=R*k*math.sin(a); zz=z*H
            v.append((x,y,sg*zz))
    seq=[(k,z,-1) for k,z in rings[:0:-1]]+[(1,.45,1)]+[(k,z,1) for k,z in rings[2:]]
    for k,z,sg in seq: ring(k,z,sg)
    for a in range(len(seq)-1):
        for i in range(n): j=(i+1)%n; f.append((a*n+i,a*n+j,(a+1)*n+j,(a+1)*n+i))
    o=mesh('tab',v,f,(wh,)); g=box('g',(.06,.9,.1),(0,0,H*1.14),wh,.012); g.hide_render=True; b=o.modifiers.new('b','BOOLEAN'); b.object=g; b.operation='DIFFERENCE'; g.parent=o; return o
P=[(-.95,.1,1.55,1.0),(.9,.5,1.75,.9),(.05,-.5,.55,1.35),(-1.2,.9,-.15,.85),(1.15,.2,-.05,1.05),(-.55,.4,-1.35,1.0),(.75,1.0,-1.6,.85)]
for k,(x,y,z,c) in enumerate(P):
    o=tablet(); o.scale=(c,)*3; a=[random.uniform(-.5,.9) for _ in range(3)]; w=[random.uniform(-1.1,1.1) for _ in range(3)]
    for f,q in ((1,0),(120,1)):
        o.location=(x,y,z+1.1-q*1.7); o.rotation_euler=[a[i]+w[i]*q*1.5+(.9 if i==0 else 0) for i in range(3)]; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
for i,(l,c) in enumerate((((-2.1,4,-2.6),1.5),((1.9,3.4,-3.1),1.7),((.1,2.6,-3.9),1.9),((2.4,5,1.7),.9),((-2.4,5,2.9),.8))): 
    e=cloud(l,c,cw,i); 
    for f,q in ((1,0),(120,.35)): e.location=(l[0]+q*(1 if i%2 else -1),l[1],l[2]); e.keyframe_insert('location',frame=f)
area((3.5,-4,4),(0,0,0),2.4,430,(1,.8,.6)); area((-4,-3,-1),(0,0,0),3,90,(.55,.78,1)); area((0,4,-3),(0,0,0),3,160,(1,.7,.45))
camera([(1,(0,-8.6,.2),(0,0,0)),(120,(0,-7.9,-.1),(0,0,-.05))],lens=50,fstop=2.0,focus=(0,-.3,0))
run('t1',120)
