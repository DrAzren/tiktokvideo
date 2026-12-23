# phone on a desk, message left unanswered
from common import *
s=reset(world=(.7,.68,.66),strength=.35,samples=24,bounces=4); B=os.path.dirname(os.path.abspath(__file__))
desk=mat('d',(.78,.55,.34),.45,coat=.15); blk=mat('k',(.02,.02,.035),.2,1); note=mat('n',(1,.75,.08),.8); mug=mat('m',(.95,.93,.9),.25,coat=.5); cof=mat('c',(.07,.025,.01),.1); pen=mat('p',(.03,.1,.85),.3); pg=mat('g',(.95,.94,.9),.8); cov=mat('cv',(.9,.12,.3),.6)
box('d',(9,9,.2),(0,0,-.1),desk,0)
box('ph',(.86,1.78,.085),(0,0,.045),blk,.11,8)
m=bpy.data.materials.new('scr'); m.use_nodes=True; t=m.node_tree; b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED'); im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(B+'/screen.png'); t.links.new(im.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.0; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Roughness'].default_value=.12
w,h=.79,1.70; r=.075; pts=[]
for cx,cy,a0 in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
    for k in range(9): a=math.radians(a0+k*90/8); pts.append((cx+r*math.cos(a),cy+r*math.sin(a),.0895))
o=mesh('sc',pts,[tuple(range(len(pts)))],(m,),False); uv=o.data.uv_layers.new()
for l in o.data.loops: v=o.data.vertices[l.vertex_index].co; uv.data[l.index].uv=(v.x/w+.5,v.y/h+.5)
box('nt',(.62,.62,.015),(-.95,.75,.01),note,.004).rotation_euler=(0,0,.2)
box('nb',(1.1,1.5,.09),(1.25,.95,.05),cov,.02).rotation_euler=(0,0,-.22); box('np',(1.04,1.44,.02),(1.25,.95,.1),pg,.004).rotation_euler=(0,0,-.22)
c=lathe('pn',[(1e-4,-.62),(.035,-.5),(.042,-.4),(.042,.55),(1e-4,.57)],(pen,),24); c.rotation_euler=(math.pi/2,0,.5); c.location=(-.85,-.35,.045)
c=lathe('mg',[(1e-4,.02),(.25,.02),(.27,.06),(.27,.5),(.245,.5),(.24,.42)],(mug,),64); c.location=(-.85,1.65,0); c=lathe('cf',[(1e-4,.43),(.243,.43)],(cof,),48); c.location=(-.85,1.65,0)
area((-2.6,1.8,3.2),(0,0,0),1.0,110,(1,.9,.76)); area((2.5,-1.5,3),(0,0,0),2,35,(.8,.88,1))
camera([(1,(.25,-2.15,3.3),(.05,.12,0)),(80,(-.1,-1.75,2.85),(.0,.16,0))],lens=46,fstop=4,focus=(0,.1,.09))
s.view_settings.look='AgX - Punchy'; s.view_settings.exposure=.75
run('o2',80)
