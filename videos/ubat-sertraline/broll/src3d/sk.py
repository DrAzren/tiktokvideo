# dawn-sky set shared by the Sertraline object clips
from common import *
B=os.path.dirname(os.path.abspath(__file__))
def sky(y=6,lo=(1,.36,.12),mid=(1,.66,.36),hi=(.13,.45,.82),es=1.0,size=34,z=0):
    """emissive backdrop: peach horizon rising into blue"""
    m=bpy.data.materials.new('sky'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear()
    out=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); r=N.new('ShaderNodeValToRGB'); t=N.new('ShaderNodeTexCoord'); x=N.new('ShaderNodeSeparateXYZ')
    c=r.color_ramp; c.elements[0].position=.3; c.elements[0].color=(*lo,1); c.elements[1].position=.72; c.elements[1].color=(*hi,1); q=c.elements.new(.48); q.color=(*mid,1)
    L.new(t.outputs['Generated'],x.inputs[0]); L.new(x.outputs['Z'],r.inputs[0]); L.new(r.outputs[0],e.inputs[0]); e.inputs[1].default_value=es; L.new(e.outputs[0],out.inputs[0])
    return box('sky',(size,.1,size*.62),(0,y,z),m,0)
def cloud(loc,s,m,seed=0):
    q=random.Random(seed); e=link(bpy.data.objects.new('cl',None))
    for k in range(9):
        x=(k-4)*.34; o=sphere('cp',.34+.24*math.cos(x*1.0)+q.uniform(-.07,.07),(x,q.uniform(-.15,.15),q.uniform(0,.12)+.22*math.cos(x*1.1)),m,40,(1,.8,.82)); o.parent=e
    e.location=loc; e.scale=(s,s,s); return e
def text(t,loc,size,m,ext=.012,parent=None,rx=math.pi/2):
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.font=FNT; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ext; c.materials.append(m)
    o=link(bpy.data.objects.new('t',c)); o.location=loc; o.rotation_euler=(rx,0,0); o.parent=parent; return o
FNT=None
def start(**k):
    global FNT
    s=reset(**k); FNT=bpy.data.fonts.load(B+'/unb.ttf'); s.view_settings.look='None'; s.view_settings.view_transform='Standard'; s.view_settings.exposure=-.1; return s
