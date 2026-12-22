# scored round tablet tumbling in slow motion, smaller ones falling behind (title)
from common import *
s=reset(world=(.03,.008,.018),samples=24); random.seed(4)
cream=mat('cr',(.93,.87,.76),.5,coat=.15,sss=.05); amb=mat('am',(.95,.45,.06),.45,coat=.2); mint=mat('mi',(.35,.8,.62),.45,coat=.2)
def tablet(m):
    r=.24;t=.07;h=[(1e-4,t+.036),(r*.3,t+.033),(r*.6,t+.022),(r*.84,t+.004),(r*.93,t-.008),(r*.975,t-.022),(r*.995,t-.04),(r,t-.055)]; p=[(a,-b) for a,b in h]+h[::-1]
    o=lathe('tab',p,(m,),112)
    for g in (box('g',(r*1.75,.024,.06),(0,0,t+.04),m,0),box('g',(.024,r*1.75,.06),(0,0,t+.04),m,0)):
        b=o.modifiers.new('b','BOOLEAN'); b.object=g; b.operation='DIFFERENCE'
        nm=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=nm; nm.set_sharp_from_angle(angle=.6); bpy.data.objects.remove(g)
    return o
def spin(o,p0,p1,r0,r1,f0=1,f1=120):
    for f,p,r in ((f0,p0,r0),(f1,p1,r1)):
        o.location=p; o.rotation_euler=r; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
hero=tablet(cream); hero.scale=(2.3,)*3
import bpy as _b
_b.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
spin(hero,(.05,0,.15),(-.05,0,-.35),(1.15,.25,.3),(2.0,-.2,2.2))
for i in range(22):
    o=tablet([cream,amb,mint][i%3]); y=random.uniform(1.2,5); x=random.uniform(-1.6,1.6)*(1+y*.18); z=random.uniform(-2.2,4.4); d=random.uniform(1.4,2.2)
    o.scale=(random.uniform(.8,1.15),)*3; r=[random.uniform(0,6) for _ in range(3)]
    spin(o,(x,y,z),(x+random.uniform(-.1,.1),y,z-d),r,[a+random.uniform(-2.2,2.2) for a in r])
for i in range(3):
    o=tablet([amb,mint,cream][i]); x=[-1.0,.95,-.75][i]; o.scale=(1.1,)*3; spin(o,(x,-1.9,[2,-.4,-1.2][i]),(x,-1.9,[-.8,-2.4,-3.2][i]),(1,i,2),(3,i+1,3))
area((-2.8,-2.5,2.6),(0,0,0),1.6,210,(1,.74,.45)); area((2.6,1.2,1),(0,0,0),1.2,170,(.45,1,.8)); area((0,6.5,1),(0,2,0),4,260,(.75,.12,.35)); area((0,-4,-2.5),(0,0,0),2,25)
camera([(1,(0,-5,.15),(0,0,-.05)),(120,(.12,-4.4,.05),(0,0,-.1))],lens=55,fstop=1.2,focus=(0,-.2,0))
s.render.use_motion_blur=True; s.render.motion_blur_shutter=.4
run('c1',120)
