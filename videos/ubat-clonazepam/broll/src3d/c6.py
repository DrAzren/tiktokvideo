# taper: a tablet hops down the stairs and gets smaller on every step
from common import *
s=reset(world=(.05,.014,.028),samples=24); random.seed(10)
st=mat('st',(.4,.07,.15),.45,coat=.2); edge=mat('ed',(1,.5,.06),.4,emit=(1,.42,.04),es=.9); cream=mat('cr',(.96,.92,.84),.45,coat=.2,sss=.05); wall=mat('wl',(.24,.04,.09),.7)
box('back',(20,.3,20),(0,3,0),wall,0)
n=6; w=.78; h=.62; X=lambda k:-1.55+k*w; Z=lambda k:1.45-k*h
for k in range(-2,n+3):
    box('s',(w,2.2,8),(X(k),.4,Z(k)-4),st,.025); box('e',(w-.04,.03,.045),(X(k),-.71,Z(k)-.035),edge,.01)
r=.36;t=.1
p=[(1e-4,-t-.04),(r*.5,-t-.03),(r*.88,-t),(r,-t+.045),(r,t-.045),(r*.88,t),(r*.5,t+.03),(1e-4,t+.04)]; o=lathe('tab',p,(cream,),64)
g=box('g',(r*1.75,.026,.06),(0,0,t+.045),cream,0); b=o.modifiers.new('b','BOOLEAN'); b.object=g; b.operation='DIFFERENCE'
nm=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data=nm; nm.set_sharp_from_angle(angle=.6); bpy.data.objects.remove(g)
bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
sc=[1.1,.9,.72,.55,.4]; hop=15; rest=9; f=10
def put(fr,x,z,ry,q,sq=1): o.location=(x,-.15,z); o.rotation_euler=(.0,ry,.6); o.scale=(q*(2-sq),q*(2-sq),q*sq); [o.keyframe_insert(c,frame=fr) for c in ('location','rotation_euler','scale')]
H=lambda q:(t+.045)*q
put(1,X(0),Z(0)+H(sc[0]),0,sc[0]); put(f,X(0),Z(0)+H(sc[0]),0,sc[0])
for k in range(4):
    a,b2=sc[k],sc[k+1]; z0=Z(k)+H(a); z1=Z(k+1)+H(b2)
    for i in range(1,hop+1):
        u=i/hop; put(f+i,X(k)+w*u,z0+(z1-z0)*u+4*.5*u*(1-u),2*math.pi*(k+u),a+(b2-a)*u)
    f+=hop; put(f+2,X(k+1),z1-.012,2*math.pi*(k+1),b2,.82); put(f+5,X(k+1),z1,2*math.pi*(k+1),b2); f+=rest; put(f,X(k+1),z1,2*math.pi*(k+1),b2)
area((-3,-3.5,4.5),(0,0,.2),1.6,260,(1,.8,.55)); area((3.5,-1.5,2),(0,0,-.3),1.6,130,(.5,1,.82)); area((0,-5,0),(0,0,0),3,45)
camera([(1,(-.9,-7,2.5),(-.55,0,.55)),(110,(.7,-6.8,1.7),(.35,0,-.1))],lens=44,fstop=2.2,focus=(0,-.3,.3))
s.render.use_motion_blur=True; s.render.motion_blur_shutter=.4
run('c6',120)
