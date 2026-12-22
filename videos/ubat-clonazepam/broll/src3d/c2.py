# GABA-A receptor in a cell membrane: GABA docks, chloride ions flow through
from common import *
s=reset(world=(.02,.006,.016),samples=24,bounces=4); random.seed(5)
_e=bpy.context.preferences.edit
hd=mat('hd',(.55,.1,.22),.4,coat=.3,sss=.1); tl=mat('tl',(.9,.55,.35),.55); amb=mat('am',(1,.5,.08),.3,coat=.5,sss=.1); amb2=mat('a2',(.95,.33,.1),.3,coat=.5,sss=.1)
ion=mat('ion',(.3,1,.75),.3,emit=(.25,1,.7),es=2.2); gab=mat('gab',(.95,.9,.8),.25,coat=.6,emit=(1,.8,.5),es=.35)
h0=sphere('h',.15,(0,0,-90),hd,20); t0=tube('t',[(0,0,0),(.03,0,-.2),(-.02,.02,-.42),(.02,0,-.62)],.03,tl,res=1)
bpy.context.view_layer.update(); tm=bpy.data.meshes.new_from_object(t0.evaluated_get(bpy.context.evaluated_depsgraph_get())); t0.location=(0,0,-90)
def inst(d,l,r=(0,0,0),sc=1): o=link(bpy.data.objects.new('i',d)); o.location=l; o.rotation_euler=r; o.scale=(sc,)*3; return o
for i in range(-16,17):
    for j in range(-2,20):
        x=i*.31+(j%2)*.155; y=j*.27; R=math.hypot(x,y)
        if R<.98: continue
        w=.05*math.sin(x*1.7+y); q=random.uniform(-.03,.03)
        for sg in (1,-1):
            inst(h0.data,(x+q,y,w+sg*.74),(0,0,random.random()*6))
            if y<1.6:
                for k in (-1,1): inst(tm,(x+q+k*.055,y,w+sg*.64),(0 if sg>0 else math.pi,0,random.random()*6),.95)
# five subunits
subs=[]
for k in range(5):
    a=2*math.pi*k/5-math.pi/2;
    if k==0: continue   # cutaway: front subunit left out so the pore is visible
    m=amb if k%2 else amb2; c=Vector((math.cos(a),math.sin(a),0))
    for dx,dy,r in ((0,0,.2),(.2,.13,.13),(.2,-.13,.13)):
        rot=Matrix.Rotation(a,3,'Z'); p=rot@Vector((.5+dx,dy,0)); pts=[Vector((p.x*(1+.1*math.sin(t*1.2)),p.y*(1+.1*math.sin(t*1.2)),t)) for t in [-1.25+.25*n for n in range(11)]]
        subs.append(tube('s',pts,r,m,res=6))
    o=sphere('top',.4,(c.x*.68,c.y*.68,1.5),m,40,(1,1,1.25))
    for v in o.data.vertices: v.co*=1+.16*noise.noise(v.co*4+c*3)
    o=sphere('bot',.25,(c.x*.62,c.y*.62,-1.35),m,32)
# GABA molecules drift in and dock at the sides
def key(o,f,l,sc=None):
    o.location=l; o.keyframe_insert('location',frame=f)
    if sc is not None: o.scale=(sc,)*3; o.keyframe_insert('scale',frame=f)
def molecule():
    e=link(bpy.data.objects.new('e',None)); pts=[(-.3,0,0),(-.15,0,.09),(0,0,-.03),(.15,0,.09),(.3,0,0),(.4,0,.12)]
    for i,p in enumerate(pts): o=sphere('g',.085 if i not in(0,4) else .11,p,gab,20); o.parent=e
    return e
for st,en,f in (((-1.9,-1.6,3.1),(-.98,-.5,1.75),46),((2.1,-1.5,3.3),(1.0,-.5,1.75),58)):
    e=molecule(); key(e,1,st); key(e,f,en); key(e,120,en); e.rotation_euler=(0,1.2,.4); e.keyframe_insert('rotation_euler',frame=1); e.rotation_euler=(0,.1,.2); e.keyframe_insert('rotation_euler',frame=f)
_e.keyframe_new_interpolation_type='LINEAR'
b=sphere('ion0',.085,(0,0,-90),ion,20)
for i in range(26):   # wait above, then stream through the pore
    o=inst(b.data,(0,0,-90)); a=random.uniform(0,6.28); r=random.uniform(.5,1.7); p=Vector((r*math.cos(a),r*math.sin(a)-.4,random.uniform(2.2,3.3))); g=52+i*2.6
    key(o,1,p+Vector((0,0,.15))); key(o,g,p); key(o,g+12,(0,-.03,1.75)); key(o,g+30,(0,0,-1.6)); key(o,g+44,(random.uniform(-.9,.9),random.uniform(-1,.6),-3))
for i in range(40):
    o=inst(b.data,(0,0,-90),sc=.6); p=Vector((random.uniform(-3,3),random.uniform(0,4),random.uniform(1.4,4.2))); key(o,1,p); key(o,120,p+Vector((random.uniform(-.3,.3),0,random.uniform(-.3,.3))))
area((-3,-4,4),(0,0,.6),2,260,(1,.8,.6)); area((3.5,-1,3),(0,0,.6),1.6,200,(.5,1,.82)); area((0,-3,-4),(0,0,-.5),2,120,(.9,.2,.4)); area((0,7,3),(0,2,0),3,200,(.8,.2,.4))
point((0,0,.6),25,(.3,1,.7),.1)
camera([(1,(1.5,-8.4,3.5),(0,0,.8)),(120,(-.6,-7.2,2.7),(0,0,.75))],lens=45,fstop=1.4,focus=(0,-.8,.9))
run('c2',120)
