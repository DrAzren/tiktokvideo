# dose dial turns slowly from 25 to 200, lamps lighting on the way
import sk; from sk import *
s=start(world=(.7,.75,.9),strength=.3,samples=28,bounces=5); s.view_settings.exposure=-.1
pn=mat('p',(.02,.07,.22),.75); kn=mat('k',(.97,.95,.91),.35,coat=.4); br=mat('b',(1,.72,.3),.2,1); tx=mat('t',(1,.95,.86),.5,emit=(1,.93,.8),es=.35); mk=mat('m',(1,.4,.02),.35,emit=(1,.35,.02),es=.8)
box('pn',(30,.2,30),(0,.5,0),pn,0)
lathe('ri',[(1.12,0),(1.2,0),(1.2,.12),(1.12,.12),(1.12,0)],(br,),96).rotation_euler=(math.pi/2,0,0); bpy.data.objects['ri'].location=(0,.4,0)
K=link(bpy.data.objects.new('K',None)); n=120; V=[];F=[]; pr=[(1.02,0),(1.02,.5),(.97,.6),(.86,.66),(.0001,.62)]
for r,z in pr:
    for i in range(n): a=2*math.pi*i/n; q=r-(.035 if (i//2)%2 and r>.95 else 0); V.append((q*math.cos(a),-z,q*math.sin(a)))
for k in range(len(pr)-1):
    for i in range(n): j=(i+1)%n; F.append((k*n+i,(k+1)*n+i,(k+1)*n+j,k*n+j))
o=mesh('kn',V,F,(kn,),True); o.location=(0,.4,0); o.parent=K; m=box('mk',(.1,.06,.42),(0,-.26,.62),mk,.025); m.parent=K
a0,a1=2.25,-2.25; D={25:0,50:.18,100:.5,200:1}
keys=((1,0),(14,0),(30,.18),(42,.18),(60,.5),(70,.5),(97,1),(162,1))
def prog(f):
    for (f0,v0),(f1,v1) in zip(keys,keys[1:]):
        if f0<=f<=f1: q=(f-f0)/(f1-f0); q=q*q*(3-2*q); return v0+(v1-v0)*q
    return 1
for f in range(1,162,2): K.rotation_euler=(0,-(a0+(a1-a0)*prog(f)),0); K.keyframe_insert('rotation_euler',frame=f)
T=33
for i in range(T):
    q=i/(T-1); a=a0+(a1-a0)*q; c=(1-q)*Vector((1,.78,.2))+q*Vector((1,.26,.04)); mm=mat(f'l{i}',(.16,.2,.3),.4,emit=tuple(c),es=0); b=box('tk',(.055,.06,.2),(1.42*-math.sin(a),.37,1.42*math.cos(a)),mm,.02); b.rotation_euler=(0,-a,0)
    I=next(n for n in mm.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength']
    on=next((f for f in range(1,162) if prog(f)>=q-1e-3),161); I.default_value=0 if on>1 else 3.4; I.keyframe_insert('default_value',frame=max(1,on-3)); I.default_value=3.4; I.keyframe_insert('default_value',frame=on+1)
for d,q in D.items(): a=a0+(a1-a0)*q; text(str(d),(1.86*-math.sin(a),.36,1.86*math.cos(a)),.27,tx,.01)
text('mg',(0,.36,-1.75),.34,tx,.01)
area((-3,-4,4),(0,0,0),1.8,300,(1,.9,.78)); area((3.5,-3,-1),(0,0,0),2,90,(.7,.85,1)); area((0,-3.5,-3.5),(0,0,0),2,50,(1,.6,.35))
camera([(1,(-1.9,-11.2,-.7),(0,0,.12)),(160,(.5,-10.4,.3),(0,0,.12))],lens=50)
run('t4',160)
