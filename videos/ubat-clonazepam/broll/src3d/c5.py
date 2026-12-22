# car key on a wooden table at night, city bokeh behind, tablets beside it
from common import *
s=reset(world=(.012,.006,.014),samples=28); random.seed(9)
wd=mat('wd',(.16,.05,.025),.28,coat=.5); t=wd.node_tree; b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED'); w=t.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=3; w.inputs['Detail'].default_value=6; mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.5,9,1); tc=t.nodes.new('ShaderNodeTexCoord'); r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.05,.014,.008,1); r.color_ramp.elements[1].color=(.3,.1,.045,1)
t.links.new(tc.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],w.inputs[0]); t.links.new(w.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Base Color'])
box('t',(12,6,.4),(0,1.2,-.2),wd,.03)
blk=mat('bk',(.035,.035,.042),.3,coat=.6); chrome=mat('ch',(.85,.85,.88),.16,1); btn=mat('bt',(.06,.06,.07),.5); amb=mat('am',(1,.45,.05),.4,emit=(1,.4,.03),es=1.2); lea=mat('le',(.42,.08,.05),.55); cream=mat('cr',(.95,.9,.8),.5,sss=.05); icon=mat('ic',(.8,.8,.8),.4)
K=link(bpy.data.objects.new('K',None))
def P(o): o.parent=K; return o
fob=P(box('fob',(.62,1.06,.2),(0,0,.12),blk,.095,8))
for i,(y,m) in enumerate(((.27,btn),(.0,btn),(-.27,amb))): P(box('btn',(.3,.18,.05),(0,y,.215),m,.03,5))
P(box('i1',(.07,.07,.01),(0,.27,.242),icon,.004)); P(box('i2',(.09,.03,.01),(0,.0,.242),icon,.004))
P(box('blade',(.13,.82,.045),(0,-.9,.12),chrome,.012)); P(box('gr',(.035,.7,.05),(.01,-.9,.12),blk,.002))
for i in range(6): P(box('cut',(.05,.05+.02*(i%3),.05),(.07,-.62-i*.105,.12),blk,.004))
def torus(R,r,loc,rot,m):
    bm=bmesh.new(); n=64;q=14; vs=[[bm.verts.new(((R+r*math.cos(b))*math.cos(a),(R+r*math.cos(b))*math.sin(a),r*math.sin(b))) for b in [2*math.pi*j/q for j in range(q)]] for a in [2*math.pi*i/n for i in range(n)]]
    for i in range(n):
        for j in range(q): bm.faces.new((vs[i][j],vs[(i+1)%n][j],vs[(i+1)%n][(j+1)%q],vs[i][(j+1)%q]))
    me=bpy.data.meshes.new('to'); bm.to_mesh(me); bm.free(); me.materials.append(m)
    for p in me.polygons:p.use_smooth=True
    o=link(bpy.data.objects.new('to',me)); o.location=loc; o.rotation_euler=rot; return o
P(torus(.24,.022,(.04,.74,.06),(.1,.05,0),chrome)); P(torus(.24,.022,(.05,.75,.09),(.16,-.03,.4),chrome))
P(box('lea',(.3,.85,.05),(.3,1.25,.05),lea,.022)).rotation_euler=(0,0,-.65)
K.rotation_euler=(0,0,.62); K.location=(-.05,-.15,0)
def tablet(m,r=.17,t=.05):
    p=[(1e-4,-t-.03),(r*.5,-t-.022),(r*.88,-t),(r,-t+.03),(r,t-.03),(r*.88,t),(r*.5,t+.022),(1e-4,t+.03)]; return lathe('tab',p,(m,),48)
for x,y,rx in ((-.72,-.62,0),(-.98,-.36,0),(-.46,-.95,.0)): o=tablet(cream); o.location=(x,y,.085); o.rotation_euler=(rx,0,random.random()*3)
o=tablet(cream); o.location=(-.86,-.78,.17); o.rotation_euler=(.5,-.35,0)
# city bokeh
cols=[(1,.5,.12),(1,.75,.4),(1,.12,.08),(.35,1,.75),(1,.6,.2)]
def disc(c,st):
    m=bpy.data.materials.new('d'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=st; tr=t.nodes.new('ShaderNodeBsdfTransparent'); x=t.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=.55; o=t.nodes.new('ShaderNodeOutputMaterial')
    t.links.new(tr.outputs[0],x.inputs[1]); t.links.new(e.outputs[0],x.inputs[2]); t.links.new(x.outputs[0],o.inputs[0]); return m
for i in range(64):
    R=random.uniform(.16,.5); m=disc(cols[i%5],random.uniform(.5,1.6)); n=40
    o=mesh('bk',[(R*math.cos(2*math.pi*k/n),0,R*math.sin(2*math.pi*k/n)) for k in range(n)],[tuple(range(n))],(m,),False); o.location=(random.uniform(-6.5,6.5),13+i*.09,random.uniform(-1.2,6.2))
    if i%5==2: x=o.location.x; o.keyframe_insert('location',frame=1); o.location.x=x+random.choice((-1,1))*1.8; o.keyframe_insert('location',frame=120)
area((-2.4,-1,2.6),(0,0,.1),1.1,85,(1,.72,.42)); area((2.6,1.6,1.6),(0,0,.1),1,70,(.5,1,.85)); area((0,-3.5,2.5),(0,0,0),2,18)
camera([(1,(1.1,-3.6,1.35),(.1,.1,.35)),(120,(.35,-3.0,1.2),(.1,.1,.32))],lens=42,fstop=1.1,focus=(0,-.35,.2))
run('c5',120)
