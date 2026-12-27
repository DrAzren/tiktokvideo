# desk calendar flips from week 4 to week 6
import sk; from sk import *
s=start(world=(.85,.85,.95),strength=.35,samples=28,bounces=5); sky(7,z=1.4)
pa=mat('p',(.97,.96,.93),.7); re=mat('r',(1,.2,.02),.5); ink=mat('i',(.03,.07,.17),.5); ba=mat('b',(.05,.11,.26),.45,coat=.3); ri=mat('m',(.8,.82,.86),.2,1); fl=mat('f',(1,.6,.38),.6); cw=mat('c',(1,.96,.93),.95,sss=.12)
box('fl',(24,12,.2),(0,2.6,-1.55),fl,0)
W,HH=2.3,2.45; T=1.25; A=.2      # hinge height, easel lean
E=link(bpy.data.objects.new('E',None)); E.location=(0,0,T-.1)
bf=box('bf',(W+.16,.05,HH+.25),(0,.05,-HH/2-.05),ba,.02); bf.parent=E; bk=link(bpy.data.objects.new('bk',None)); bk.parent=E; b2=box('b2',(W+.16,.05,HH+.25),(0,.0,-HH/2-.05),ba,.02); b2.parent=bk; bk.rotation_euler=(.55,0,0)
E.rotation_euler=(-A,0,0)
def page(n,k):
    e=link(bpy.data.objects.new('pg',None)); e.parent=E; e.location=(0,-.02-.026*(k-1),0)
    for o in (box('pp',(W,.008,HH),(0,0,-HH/2-.06),pa,.002),box('hd',(W,.01,.62),(0,-.002,-.37),re,.002)): o.parent=e
    text('MINGGU',(0,-.012,-.37),.3,pa,.004,e); text(str(n),(0,-.012,-1.55),1.5,ink,.006,e); return e
for k,(n,f) in enumerate(((4,14),(5,50),(6,None))):
    e=page(n,4-k)
    if f:
        for fr,a in ((f,0),(f+9,-1.1),(f+18,-2.35),(f+25,-2.72)): e.rotation_euler=(a,0,0); e.keyframe_insert('rotation_euler',frame=fr)
for i in range(11):
    r=lathe('rg',[(.075+.013*math.cos(2*math.pi*q/10),.013*math.sin(2*math.pi*q/10)) for q in range(11)],(ri,),28); r.parent=E; r.rotation_euler=(0,math.pi/2,0); r.location=((i-5)*.2,-.01,0)
for i,(l,c) in enumerate((((-2.6,5,-.2),1.3),((2.7,5.2,.1),1.4),((2.2,6,3.9),.9),((-2.2,6,3.4),.8))): cloud(l,c,cw,i+9)
area((-3,-4.5,3.5),(0,0,0),2.2,235,(1,.9,.78)); area((3.5,-3,1.5),(0,0,0),2.4,130,(.78,.9,1)); area((0,3.8,3),(0,0,0),2.5,130,(1,.75,.5))
camera([(1,(1.4,-9.0,.95),(0,0,.0)),(125,(-.35,-8.0,.5),(0,0,-.05))],lens=50,fstop=4,focus=(0,-.2,0))
run('t3',125)
