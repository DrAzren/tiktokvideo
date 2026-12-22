from common import *
s=reset(world=(.004,.008,.03),samples=24,bounces=3); random.seed(11)
def fres(name,core,rim,st):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; L=t.links.new
    lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.45; r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*core,1); r.color_ramp.elements[1].color=(*rim,1); r.color_ramp.elements[0].position=.15
    ns=N('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=9; ns.inputs['Detail'].default_value=5; bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.04
    L(ns.outputs[0],bp.inputs['Height']); L(bp.outputs[0],lw.inputs['Normal']); L(lw.outputs['Facing'],r.inputs[0]); e=N('ShaderNodeEmission'); e.inputs[1].default_value=st; L(r.outputs[0],e.inputs[0])
    d=N('ShaderNodeBsdfPrincipled'); d.inputs['Base Color'].default_value=(*core,1); d.inputs['Roughness'].default_value=.35; L(bp.outputs[0],d.inputs['Normal']); a=N('ShaderNodeAddShader'); L(e.outputs[0],a.inputs[0]); L(d.outputs[0],a.inputs[1]); o=N('ShaderNodeOutputMaterial'); L(a.outputs[0],o.inputs[0]); return m
def orb():
    m=bpy.data.materials.new('orb'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; L=t.links.new
    lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; iv=N('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; pw=N('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=6
    L(lw.outputs['Facing'],iv.inputs[1]); L(iv.outputs[0],pw.inputs[0]); e=N('ShaderNodeEmission'); e.inputs[0].default_value=(1,.27,.04,1); e.inputs[1].default_value=3; tr=N('ShaderNodeBsdfTransparent'); mx=N('ShaderNodeMixShader')
    L(pw.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); o=N('ShaderNodeOutputMaterial'); L(mx.outputs[0],o.inputs[0]); return m
blue=fres('b',(.01,.03,.16),(.2,.75,1),1.5); vio=fres('v',(.05,.01,.14),(.62,.35,1),1.3); far=fres('f',(.004,.015,.07),(.06,.22,.5),.7)
gold=orb(); part=mat('pt',(.4,.8,1),.3,emit=(.35,.8,1),es=5)
paths=[]
def branch(p,d,r,n,depth,m,keep,root=False):
    pts=[p.copy()]; q=p.copy(); d=d.normalized()
    for i in range(n):
        d=(d+Vector([random.gauss(0,.2) for _ in range(3)])).normalized(); q=q+d*.26; pts.append(q.copy())
        if depth>0 and i>1 and random.random()<.36: branch(q-d*.05,(d+Vector([random.gauss(0,.6) for _ in range(3)])),r*max(.2,1-.8*(i+1)/(n+1))*.82,max(4,n-3),depth-1,m,False)
    tube('br',pts,r,m,[1.9 if k==0 and root else max(.18,1-.8*k/len(pts)) for k in range(len(pts))])
    if keep: paths.append((pts,r))
def soma(c,R,m,k,n,depth=2,keep=True):
    o=sphere('soma',R,c,m,64)
    for v in o.data.vertices: v.co*=1+.22*noise.noise(v.co*2.1/R*.8+c)
    for i in range(k):
        a=2*math.pi*i/k+random.uniform(-.25,.25); d=Vector((math.cos(a),random.uniform(-.45,.45),math.sin(a)*1.25)); branch(c+d.normalized()*R*.8,d,R*.23,n,depth,m,keep,True)
soma(Vector((-.35,0,-.75)),.5,blue,8,10); soma(Vector((.85,1.1,1.75)),.42,vio,7,9); soma(Vector((-1.7,3.2,2.3)),.4,far,6,9,1,False); soma(Vector((1.9,3.6,-1.7)),.45,far,6,9,1,False)
def along(p,t):
    x=t*(len(p)-1); i=min(int(x),len(p)-2); return p[i].lerp(p[i+1],x-i)
for pi,(p,R0) in enumerate(paths):
    for k in range(2):
        o=sphere('pulse',1,p[0],gold,24); T=44; st=int(random.uniform(-40,30))+k*45
        for f in range(st,st+T+1,2):
            u=(f-st)/T; o.location=along(p,u); sc=R0*max(.18,1-.8*u)*2.3*min(1,8*u+.01,8*(1-u)+.01); o.scale=(sc,)*3; o.keyframe_insert('location',frame=f); o.keyframe_insert('scale',frame=f)
base=sphere('d0',.012,(0,0,-50),part,8)
for i in range(260):
    o=link(bpy.data.objects.new('d',base.data)); a=Vector((random.uniform(-2.4,2.4),random.uniform(-2.6,4),random.uniform(-3.6,3.8))); sc=random.uniform(.25,.9); o.scale=(sc,)*3
    o.location=a; o.keyframe_insert('location',frame=1); o.location=a+Vector([random.uniform(-.3,.3) for _ in range(3)]); o.keyframe_insert('location',frame=100)
area((-3,-3,3),(0,0,0),2,90,(.4,.7,1)); area((3,-1,-3),(0,0,0),2,70,(.7,.3,1))
camera([(1,(.9,-7.2,.5),(.1,0,.35)),(100,(-.5,-5.6,.1),(.1,0,.25))],lens=45,fstop=.9,focus=(-.2,-.3,-.2))
run('neuron',100)
