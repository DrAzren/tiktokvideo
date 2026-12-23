# three connected spheres: fikiran (cobalt, top), perasaan (pink, left), tingkah laku (yellow, right); each pops on its word
from common import *
s=reset(world=(.95,.9,.82),strength=.55,samples=24,bounces=5)
M=[mat('b',(.03,.10,.9),.18,coat=.6),mat('p',(.95,.13,.33),.18,coat=.6),mat('y',(1,.66,.03),.2,coat=.6)]
pap=mat('pp',(.93,.88,.78),.8); tub=mat('tu',(.98,.97,.94),.25,coat=.4); glow=mat('gl',(1,1,1),.3,emit=(1,.86,.35),es=5)
box('fl',(30,30,.2),(0,0,-2.35),pap,0); box('bk',(30,.2,30),(0,5,8),pap,0)
P=[Vector((0,0,1.55)),Vector((-1.2,0,-.45)),Vector((1.2,0,-.45))]; R=.66; T=[(2.25,3.1,3.95)[i]*30 for i in range(3)]
for i,p in enumerate(P):
    o=sphere('s',R,p,M[i],72); ring=lathe('rg',[(R*1.16,-.03),(R*1.24,0),(R*1.16,.03)],(tub,),72); ring.location=p; ring.rotation_euler=(1.25,.25*(i-1),0); ring.parent=None
    for q in (o,ring):
        for f,k in ((1,.52),(T[i]-4,.52),(T[i]+3,1.14),(T[i]+8,.95),(T[i]+13,1)): q.scale=(k,)*3; q.keyframe_insert('scale',frame=f)
for a,b in ((0,1),(1,2),(2,0)):
    d=(P[b]-P[a]).normalized(); tube('t',[P[a]+d*.2,(P[a]+P[b])/2,P[b]-d*.2],.075,tub)
bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
for n in range(3):
    g=sphere('g',.15,P[0],glow,24)
    for f in range(1,181,3):
        u=((f/100)+n/3)%1*3; k=int(u)%3; w=u-int(u); g.location=P[k].lerp(P[(k+1)%3],w); g.keyframe_insert('location',frame=f)
area((-3.5,-4.5,5),(0,0,.3),2.5,420,(1,.95,.88)); area((4,-3,1.5),(0,0,.3),2,150,(.8,.88,1)); area((0,2.5,4.5),(0,0,.4),2,150)
camera([(1,(0,-11.6,.75),(0,0,.1)),(170,(0,-10.7,.7),(0,0,.12))],lens=50)
s.view_settings.look='AgX - Punchy'; s.view_settings.exposure=.75
run('o1',170)
