from common import *
s=reset(world=(.012,.02,.03),samples=32); random.seed(7)
floor=mat('floor',(.004,.03,.035),.12,coat=.6); wA=mat('w',(.9,.86,.78),.22,coat=.6,sss=.05); cor=mat('c',(.95,.12,.05),.2,coat=.8,sss=.05); teal=mat('t',(.01,.3,.3),.2,coat=.8); tab=mat('tab',(.93,.9,.85),.55); pink=mat('pk',(.95,.45,.35),.5)
fl=box('floor',(14,14,.4),(0,0,-.2),floor,0)
def cap(m1,m2):
    r=.17;h=.24;p=[(1e-4,-h-r*.94)]
    p+=[(r*.94*math.sin(a),-h-r*.94*math.cos(a)) for a in [math.pi/2*i/9 for i in range(1,10)]]
    p+=[(r*.94,-.001),(r*.985,0),(r,.012)]; n=len(p)
    p+=[(r*math.cos(a),h+r*math.sin(a)) for a in [math.pi/2*i/9 for i in range(0,9)]]+[(1e-4,h+r)]
    return lathe('cap',p,(m1,m2),40,[0 if i<n-3 else 1 for i in range(len(p)-1)])
def tablet(m):
    r=.24;t=.075;p=[(1e-4,-t-.035),(r*.5,-t-.027),(r*.86,-t-.004),(r*.97,-t+.02),(r,-t+.045),(r,t-.045),(r*.97,t-.02),(r*.86,t+.004),(r*.5,t+.027),(1e-4,t+.035)]
    o=lathe('tab',p,(m,),48); g=box('g',(r*1.7,.022,.05),(0,0,t+.045),m,0); b=o.modifiers.new('b','BOOLEAN'); b.object=g; b.operation='DIFFERENCE'
    nm=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=nm; bpy.data.objects.remove(g); return o
obs=[]
kinds=[lambda:cap(wA,cor),lambda:cap(wA,teal),lambda:tablet(tab),lambda:cap(wA,cor),lambda:tablet(pink)]
for i in range(34):
    o=kinds[i%5](); o.location=(random.uniform(-.75,.75),random.uniform(-.7,1.1),1.4+i*.27); o.rotation_euler=[random.uniform(0,6.28) for _ in range(3)]; obs.append(o)
bpy.ops.rigidbody.world_add(); rw=s.rigidbody_world; rw.time_scale=.62; rw.substeps_per_frame=20; rw.solver_iterations=20
def rb(o,t,shape):
    bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.rigidbody.object_add(type=t); b=o.rigid_body; b.collision_shape=shape; b.friction=.45; b.restitution=.32; b.linear_damping=.05; b.angular_damping=.2
    b.use_margin=True; b.collision_margin=.004
rb(fl,'PASSIVE','BOX')
for o in obs: rb(o,'ACTIVE','CONVEX_HULL')
N=125; rec=[]; rw.point_cache.frame_end=N+5; dg=bpy.context.evaluated_depsgraph_get()
for f in range(1,N+1):
    s.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); rec.append([o.evaluated_get(dg).matrix_world.copy() for o in obs])
bpy.ops.rigidbody.world_remove()
OFF=20
for i,o in enumerate(obs):
    o.rotation_mode='QUATERNION'; pq=None
    for f in range(OFF,N):
        l,q,_=rec[f][i].decompose()
        if pq and pq.dot(q)<0: q.negate()
        pq=q; o.location=l; o.rotation_quaternion=q; o.keyframe_insert('location',frame=f-OFF+1); o.keyframe_insert('rotation_quaternion',frame=f-OFF+1)
area((-2.6,-.5,3.2),(0,0,.2),1.6,170,(1,.82,.66)); area((2.8,1.8,2.2),(0,0,.2),1.2,190,(.35,.85,1)); area((0,4.5,2.5),(0,0,.4),3,120,(.2,.6,.7)); area((0,-3,4),(0,0,0),2,35)
camera([(1,(.5,-4.3,1.75),(0,.1,.55)),(100,(-.35,-3.5,1.25),(0,.1,.35))],lens=50,fstop=1.8,focus=(0,-.25,.2))
s.render.use_motion_blur=True; s.render.motion_blur_shutter=.4
run('pills',100)
