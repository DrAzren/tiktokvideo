# a cup of tea trembles on its saucer
import sk; from sk import *
s=start(world=(.8,.84,.95),strength=.35,samples=28,bounces=6); sky(8,z=2.2); random.seed(3)
ce=mat('c',(.95,.95,.94),.18,coat=.6); te=mat('t',(.55,.16,.02),.06,coat=.6); st=mat('s',(1,.42,.03),.35,coat=.4); fl=mat('f',(.02,.08,.24),.6,ior=1.02); cw=mat('w',(1,.96,.93),.95,sss=.12); sp=mat('m',(.85,.86,.9),.16,1)
box('fl',(24,12,.2),(0,2.6,-.1),fl,0)
S=lathe('sa',[(1e-4,.05),(.5,.05),(.56,.07),(1.05,.17),(1.13,.22),(1.12,.25),(1.03,.21),(.55,.11),(.48,.09),(1e-4,.09)],(ce,),96)
C=link(bpy.data.objects.new('C',None)); C.location=(0,0,.09)
c=lathe('cu',[(1e-4,.0),(.36,.0),(.38,.05),(.36,.09),(.56,.24),(.72,.52),(.8,.86),(.83,1.14),(.815,1.16),(.79,1.14),(.76,.86),(.68,.54),(.52,.28),(1e-4,.16)],(ce,),96); c.parent=C
b=lathe('bd',[(.823,1.0),(.829,1.0),(.8325,1.07),(.8265,1.07)],(st,),96); b.parent=C
h=tube('hd',[(.76,0,.95),(1.02,0,1.02),(1.24,0,.86),(1.2,0,.58),(.98,0,.42),(.66,0,.42)],.062,ce,res=8); h.parent=C
n=90; V=[(0,0,0)]; R=30
for k in range(1,R+1):
    for i in range(n): a=2*math.pi*i/n; r=.77*k/R; V.append((r*math.cos(a),r*math.sin(a),0))
F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+(k-1)*n+i,1+k*n+i,1+k*n+(i+1)%n,1+(k-1)*n+(i+1)%n) for k in range(1,R) for i in range(n)]
t=mesh('te',V,F,(te,)); t.parent=C; t.location=(0,0,.98)
sk_=t.shape_key_add(name='B'); ph=4
for q in range(ph):
    k=t.shape_key_add(name=f'w{q}',from_mix=False)
    for i,(x,y,z) in enumerate(V): r=math.hypot(x,y); k.data[i].co=(x,y,.02*math.cos(26*r-2*math.pi*q/ph)*(1-.3*r))
kb=t.data.shape_keys.key_blocks
for f in range(1,131,1):
    p=(f/2.2)%ph
    for q in range(ph): d=min(abs(p-q),ph-abs(p-q)); kb[q+1].value=max(0,1-d); kb[q+1].keyframe_insert('value',frame=f)
for f in range(1,131):   # quick irregular tremor
    g=.65+.35*math.sin(f*.11); C.location=(.022*g*math.sin(f*2.1)+.008*math.sin(f*3.7),.012*g*math.sin(f*2.6+1),.09+.012*g*abs(math.sin(f*1.7))); C.rotation_euler=(.018*g*math.sin(f*2.3),.026*g*math.sin(f*1.9+.6),.02*g*math.sin(f*1.3))
    C.keyframe_insert('location',frame=f); C.keyframe_insert('rotation_euler',frame=f)
    S.rotation_euler=(.006*g*math.sin(f*2.3+.5),.008*g*math.sin(f*1.9),0); S.keyframe_insert('rotation_euler',frame=f)
o=sphere('sb',.13,(-.86,-.35,.24),sp,32,(1.25,.8,.3)); tube('sh',[(-.76,-.4,.25),(-.3,-.78,.3),(.35,-1.12,.31)],.024,sp)
for i,(l,q) in enumerate((((-2.9,5.4,.9),1.3),((2.8,5.6,1.2),1.4),((2.1,6.4,4.6),.8),((-2.2,6.4,3.9),.9))): cloud(l,q,cw,i+14)
area((-3,-3.5,4.5),(0,0,.6),2.2,330,(1,.9,.78)); area((3.6,-2.5,2),(0,0,.6),2.4,130,(.78,.9,1)); area((0,4,2.5),(0,0,.6),2.2,200,(1,.72,.45))
camera([(1,(.4,-7.6,3.1),(0.05,0,.72)),(130,(-.3,-6.8,2.8),(0.05,0,.72))],lens=50,fstop=3.2,focus=(0,-.5,.9))
run('t5',110)
