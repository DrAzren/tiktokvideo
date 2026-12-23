# two jigsaw pieces lock together: UBAT + CBT
from common import *
s=reset(world=(.8,.95,.88),strength=.55,samples=24,bounces=5); B=os.path.dirname(os.path.abspath(__file__))
pap=mat('p',(.36,.74,.62),.8); A=mat('a',(.03,.1,.85),.3,coat=.4); C=mat('c',(.95,.12,.32),.3,coat=.4); wh=mat('w',(.98,.97,.94),.4); gl=mat('gl',(1,.8,.2),.4,emit=(1,.75,.15),es=4)
box('bk',(30,.2,30),(0,1.2,0),pap,0)
def knob(cy,sgn,r=.27,g=.0):   # tab outline on a vertical edge at x=0, walking upwards; bulges to +x*sgn
    n=.13-g; r=r-g; cx=sgn*(.36); a0=math.asin(n/r); P=[(0,cy-n)]
    for k in range(25):
        a=math.pi+a0+(2*math.pi-2*a0)*k/24; P.append((cx+sgn*r*math.cos(a),cy+r*math.sin(a)))
    return P+[(0,cy+n)]
S=1.7; g=.014
def solid(name,pts,m,d=.34):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=d/2; c.bevel_depth=.03; c.bevel_resolution=4; sp=c.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u=True
    for i,(x,y) in enumerate(pts): sp.points[i].co=(x,y,0,1)
    c.materials.append(m); o=link(bpy.data.objects.new(name,c)); o.rotation_euler=(math.pi/2,0,0); return o
k=[(x,y) for x,y in knob(0,1)]
left=[(-S,-S/2),(-.03,-S/2)]+[(x-.03,y) for x,y in knob(0,1,g=.03)]+[(-.03,S/2),(-S,S/2)]
right=[(S,S/2),(.03,S/2)]+[(x+.03 if abs(x)<1e-6 else x,y) for x,y in knob(0,1,g=-.03)[::-1]]+[(.03,-S/2),(S,-S/2)]
L=solid('L',left,A); Rr=solid('R',right,C)
F=bpy.data.fonts.load(B+'/baloo-2-800.ttf')
def text(t,par,x,size):
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.font=F; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.02; c.bevel_depth=.006; c.materials.append(wh); o=link(bpy.data.objects.new('t',c)); o.parent=par; o.location=(x,0,.21)
text('UBAT',L,-.93,.55); text('CBT',Rr,1.14,.58)
def key(o,ks):
    for f,x,z,r in ks: o.location=(x,0,z); o.rotation_euler=(math.pi/2,r,0); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
key(L,((1,-.75,.75,-.3),(36,-.62,.55,-.2),(66,-.12,0,0),(72,.03,0,0),(80,0,0,0))); key(Rr,((1,.75,-.75,.28),(36,.62,-.55,.2),(66,.12,0,0),(72,-.03,0,0),(80,0,0,0)))
random.seed(3); bpy.context.preferences.edit.keyframe_new_interpolation_type='BEZIER'
for i in range(22):
    a=2*math.pi*i/22; q=box('sp',(.09,.09,.09),(0,.4,0),(gl,C,A)[i%3],.015); R0=random.uniform(2.0,3.1)
    for f,u,sc in ((1,0,0),(70,0.2,0),(72,.3,1),(100,1,1),(150,1.12,0.9),(180,1.16,.85)): q.location=(R0*u*math.cos(a),.35,R0*u*math.sin(a)*1.15); q.scale=(sc,)*3; q.rotation_euler=(u*4+i,u*3,i); [q.keyframe_insert(c,frame=f) for c in ('location','scale','rotation_euler')]
area((-3,-5,4.5),(0,0,0),2.2,420,(1,.95,.88)); area((4,-3.5,-1),(0,0,0),2,110,(.85,.92,1))
camera([(1,(-1.2,-12.6,.9),(0,0,-.1)),(90,(.2,-10.6,.5),(0,0,-.1)),(180,(1.0,-9.9,.4),(0,0,-.1))],lens=47)
s.view_settings.look='AgX - Punchy'; s.view_settings.exposure=.75
run('o6',180)
