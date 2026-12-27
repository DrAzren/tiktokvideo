# hourglass at dawn: golden sand runs through
import sk; from sk import *
s=start(world=(.8,.82,.95),strength=.3,samples=30,bounces=8); sky(8,z=1.6)
gl=mat('g',(.97,.99,1),.0,trans=1,ior=1.3); sand=mat('s',(1,.42,.03),.8,emit=(1,.38,.02),es=.18); wood=mat('w',(.05,.09,.2),.32,coat=.5); br=mat('b',(1,.72,.3),.2,1); fl=mat('f',(1,.6,.38),.6); cw=mat('c',(1,.96,.93),.95,sss=.12)
box('fl',(24,12,.2),(0,2.6,-1.75),fl,0)
NT=gl.node_tree; LP=NT.nodes.new('ShaderNodeLightPath'); TR=NT.nodes.new('ShaderNodeBsdfTransparent'); MX=NT.nodes.new('ShaderNodeMixShader'); OU=next(n for n in NT.nodes if n.type=='OUTPUT_MATERIAL'); PB=next(n for n in NT.nodes if n.type=='BSDF_PRINCIPLED')
NT.links.new(LP.outputs['Is Shadow Ray'],MX.inputs[0]); NT.links.new(PB.outputs[0],MX.inputs[1]); NT.links.new(TR.outputs[0],MX.inputs[2]); NT.links.new(MX.outputs[0],OU.inputs[0])
H=1.35; R=.78; N=.055
prof=[(R*.98,H),(R,H*.86),(R*.93,H*.66),(R*.66,H*.38),(R*.3,H*.15),(N,.03),(N,-.03),(R*.3,-H*.15),(R*.66,-H*.38),(R*.93,-H*.66),(R,-H*.86),(R*.98,-H)]
sm=[]
for i in range(len(prof)-1):
    for k in range(5): q=k/5; sm.append(tuple(prof[i][j]*(1-q)+prof[i+1][j]*q for j in (0,1)))
sm.append(prof[-1]); inn=[(r-.03,z) for r,z in sm[::-1]]
lathe('gl',sm+inn+[sm[0]],(gl,),96)
for z in (1,-1):
    lathe('cap',[(1e-4,z*H*1.0),(1.0,z*H*1.0),(1.04,z*(H+.05)),(1.04,z*(H+.15)),(.96,z*(H+.21)),(1e-4,z*(H+.21))],(wood,),72); lathe('rg',[(.8,z*H*.985),(.87,z*H*.985),(.87,z*H*1.0),(.8,z*H*1.0)],(br,),72)
for a in (.5,2.09+.5,4.19+.5): x,y=.93*math.cos(a),.93*math.sin(a); lathe('po',[(.045,-H),(.045,-.12),(.08,-.06),(.08,.06),(.045,.12),(.045,H)],(br,),24).location=(x,y,0)
# upper sand hugs the inner wall, sinking; a disc-topped solid rebuilt for each key as shape keys
def rad(z):
    for (r0,z0),(r1,z1) in zip(sm,sm[1:]):
        if min(z0,z1)-1e-6<=z<=max(z0,z1)+1e-6: q=0 if z0==z1 else (z-z0)/(z1-z0); return r0+(r1-r0)*q-.045
    return .01
def upper(h): return [(max(.004,rad(h*k/24+.001)),h*k/24) for k in range(25)]+[(rad(h)*.55,h-.05*min(1,h)),(1e-4,h-.13*min(1,h))]
def lower(h): b=-H+.01; return [(1e-4,b),(rad(b+.02),b)]+[(min(rad(b+h*.35*k/8+.001),9),b+h*.35*k/8) for k in range(1,9)]+[(rad(b+h*.35)*(1-k/10)+1e-4,b+h*.35+h*.65*(k/10)**.9) for k in range(1,11)]
def morph(fn,vals,name):
    seg=72; o=None
    for n,(f,h) in enumerate(vals):
        co=[(r*math.cos(2*math.pi*i/seg),r*math.sin(2*math.pi*i/seg),z) for r,z in fn(h) for i in range(seg)]
        if o is None:
            m=len(fn(h)); fa=[(k*seg+i,k*seg+(i+1)%seg,(k+1)*seg+(i+1)%seg,(k+1)*seg+i) for k in range(m-1) for i in range(seg)]; o=mesh(name,co,fa,(sand,)); o.shape_key_add(name='B')
        else:
            k=o.shape_key_add(name=f'k{n}',from_mix=False)
            for i,c in enumerate(co): k.data[i].co=c
    ks=o.data.shape_keys.key_blocks
    for n,(f,h) in enumerate(vals):
        for j in range(1,len(vals)): ks[j].value=1 if j==n else 0; ks[j].keyframe_insert('value',frame=f)
    for c in (o.data.shape_keys.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if hasattr(o.data.shape_keys.animation_data.action,'layers') else o.data.shape_keys.animation_data.action.fcurves):
        for p in c.keyframe_points: p.interpolation='LINEAR'
    return o
morph(upper,[(1,.86),(50,.72),(100,.56),(150,.38)],'up'); morph(lower,[(1,.35),(50,.55),(100,.72),(150,.86)],'lo')
lathe('st',[(1e-4,.06),(.018,.05),(.014,-.6),(.02,-1.0),(1e-4,-1.02)],(sand,),16)
for i,(l,c) in enumerate((((-2.9,5.5,-.7),1.3),((2.8,5.8,-.5),1.5),((2.4,6.6,3.6),.9),((-2.3,6.6,4.3),1.0))): cloud(l,c,cw,i+3)
area((3.2,-4,4),(0,0,0),2.2,380,(1,.88,.72)); area((-4,-2.5,1.5),(0,0,0),2.6,150,(.75,.88,1)); area((0,4.5,2.5),(0,0,0),2.5,220,(1,.75,.5))
camera([(1,(.9,-8.9,.9),(0,0,-.02)),(150,(-.5,-7.9,.55),(0,0,-.02))],lens=52,fstop=3.2,focus=(0,-.6,0))
run('t2',150)
