# two-compartment pill box: sun lid and moon lid open, one tablet drops into each
from common import *
s=reset(world=(.05,.02,.03),samples=24); random.seed(8)
tbl=mat('tb',(.2,.045,.09),.35,coat=.2); ib=mat('ib',(.93,.86,.74),.4,coat=.4); sunm=mat('su',(1,.5,.05),.35,coat=.4); moonm=mat('mo',(.2,.62,.48),.35,coat=.4); cream=mat('cr',(.95,.92,.86),.5,sss=.05); ic=mat('ic',(1,.97,.9),.4)
box('t',(20,20,.4),(0,4,-.2),tbl,0)
def tablet(m,r=.2,t=.055):
    p=[(1e-4,-t-.03),(r*.5,-t-.022),(r*.88,-t),(r,-t+.035),(r,t-.035),(r*.88,t),(r*.5,t+.022),(1e-4,t+.03)]; o=lathe('tab',p,(m,),56)
    g=box('g',(r*1.75,.02,.05),(0,0,t+.035),m,0); b=o.modifiers.new('b','BOOLEAN'); b.object=g; b.operation='DIFFERENCE'
    nm=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=nm; nm.set_sharp_from_angle(angle=.6); bpy.data.objects.remove(g); return o
W=1.0;D=1.05;H=.52;th=.06
for sx,m,k in ((-.54,sunm,0),(.54,moonm,1)):
    o=box('b',(W,D,H),(sx,0,H/2+.005),ib,.05,6); g=box('g',(W-2*th,D-2*th,H),(sx,0,H/2+th+.01),ib,.04,6); b=o.modifiers.new('bo','BOOLEAN'); b.object=g; b.operation='DIFFERENCE'
    nm=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=nm; nm.set_sharp_from_angle(angle=.6); bpy.data.objects.remove(g)
    e=link(bpy.data.objects.new('hinge',None)); e.location=(sx,D/2,H+.02)
    lid=box('lid',(W-.02,D+.05,.07),(0,-D/2-.01,.035),m,.03); lid.parent=e; tab=box('lt',(.3,.12,.05),(0,-D-.06,.03),m,.02); tab.parent=e
    if k==0:
        o=lathe('sun',[(1e-4,.0),(.15,.0),(.15,.02),(1e-4,.02)],(ic,),40); o.parent=e; o.location=(0,-D/2,.07)
        for a in range(8):
            r=box('ray',(.1,.035,.02),(.24*math.cos(a*math.pi/4),-D/2+.24*math.sin(a*math.pi/4),.08),ic,.008); r.rotation_euler=(0,0,a*math.pi/4); r.parent=e
    else:
        n=28; A=[(.22*math.cos(t),.22*math.sin(t)) for t in [math.radians(60+240*i/n) for i in range(n+1)]]; B=[(.09+.18*math.cos(t),.18*math.sin(t)) for t in [math.radians(84+192*i/n) for i in range(n+1)]]
        v=[(x,y,z) for z in (0,.02) for x,y in A+B]; q=n+1; f=[(i,i+1,q+i+1,q+i) for i in range(n)]+[(2*q+i,3*q+i,3*q+i+1,2*q+i+1) for i in range(n)]+[(i,2*q+i,2*q+i+1,i+1) for i in range(n)]+[(q+i,q+i+1,3*q+i+1,3*q+i) for i in range(n)]
        o=mesh('moon',v,f,(ic,),False); o.parent=e; o.location=(-.03,-D/2,.071)
    f0=8+k*32
    for f,r in ((f0,0),(f0+22,-115),(f0+28,-108)):
        e.rotation_euler=(math.radians(r),0,0); e.keyframe_insert('rotation_euler',frame=f)
    o=tablet(cream); g=f0+14
    for f,z,rx in ((g,2.9,2.4),(g+17,.19,6.1),(g+22,.34,6.35),(g+27,.17,6.283)):
        o.location=(sx,-.05,z); o.rotation_euler=(rx,.05 if f<g+20 else 0,.5+k); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
area((-3,-2,4),(0,0,.3),1.6,190,(1,.8,.55)); area((3,1.5,3),(0,0,.3),1.6,130,(.55,1,.85)); area((0,-4,3),(0,0,.3),2,45)
camera([(1,(.6,-4.7,3.9),(0,.12,.62)),(120,(-.35,-4.1,3.7),(0,.05,.62))],lens=42,fstop=2.4,focus=(0,-.2,.4))
s.render.use_motion_blur=True; s.render.motion_blur_shutter=.35
run('c4',120)
