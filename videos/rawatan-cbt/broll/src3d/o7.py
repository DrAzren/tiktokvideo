# cosy therapy corner: two armchairs, arc lamp, round window (no plants, no people)
from common import *
s=reset(world=(.55,.5,.5),strength=.35,samples=28,bounces=5); random.seed(6)
wal=mat('w',(.93,.72,.55),.85); arch=mat('a',(.04,.13,.75),.8); flo=mat('f',(.62,.4,.22),.4,coat=.2); rug=mat('r',(.95,.9,.8),.95); c1=mat('c1',(1,.62,.05),.85,sheen=.4); c2=mat('c2',(.92,.16,.34),.85,sheen=.4); wood=mat('wd',(.42,.21,.09),.4); br=mat('b',(.95,.7,.3),.22,1); wh=mat('wh',(.95,.94,.9),.5); lamp=mat('l',(1,.9,.7),.5,emit=(1,.76,.42),es=4); sky=mat('sk',(0,0,0),1,emit=(.8,.9,1),es=2.6); pil=mat('pi',(.95,.94,.9),.9)
box('fl',(9,9,.2),(0,0,-.1),flo,0); box('bw',(9,.2,8),(0,2.4,4),wal,0); box('lw',(.2,9,8),(-3.1,0,4),wal,0); box('rw',(.2,9,8),(3.1,0,4),wal,0)
# painted arch on the wall + round window inside it
n=40; w=1.35; top=1.75; V=[(-w,2.29,0),(w,2.29,0)]+[(w*math.cos(math.pi*k/n),2.29,top+w*math.sin(math.pi*k/n)) for k in range(n+1)]; mesh('ar',V,[tuple(range(len(V)))],(arch,),False)
def disc(r,y,m,z): o=lathe('ds',[(1e-4,0),(r,0)],(m,),64); o.rotation_euler=(math.pi/2,0,0); o.location=(0,y,z); return o
disc(.62,2.27,sky,2.0); o=lathe('rm',[(.6,-.05),(.7,-.05),(.7,.05),(.6,.05),(.6,-.05)],(wh,),64); o.rotation_euler=(math.pi/2,0,0); o.location=(0,2.25,2.0); box('m1',(.045,.05,1.25),(0,2.24,2.0),wh,.005); box('m2',(1.25,.05,.045),(0,2.24,2.0),wh,.005)
o=lathe('rg',[(1e-4,.02),(1.75,.02),(1.78,0)],(rug,),80); o.location=(0,.35,0)
def chair(x,rz,m):
    e=link(bpy.data.objects.new('ch',None)); L=[box('se',(.78,.74,.24),(0,0,.36),m,.09,6),box('ba',(.8,.2,.78),(0,.36,.72),m,.09,6),box('a1',(.17,.72,.42),(-.44,.03,.45),m,.075,6),box('a2',(.17,.72,.42),(.44,.03,.45),m,.075,6),box('pl',(.44,.14,.42),(0,.18,.68),pil,.065,6)]
    L[1].rotation_euler=(-.16,0,0); L[4].rotation_euler=(-.3,.12,0); L+=[tube('lg',[(sx*.3,sy*.27,.26),(sx*.36,sy*.33,0)],.028,wood) for sx in (-1,1) for sy in (-1,1)]
    for o in L:o.parent=e
    e.location=(x,.75,0); e.rotation_euler=(0,0,rz)
chair(-.98,.72,c1); chair(.98,-.72,c2)
o=lathe('tb',[(1e-4,.0),(.2,0),(.2,.02),(.03,.04),(.03,.46),(.34,.47),(.34,.5),(1e-4,.5)],(wood,),56); o.location=(0,.55,0)
o=lathe('mg',[(1e-4,.5),(.05,.5),(.055,.6),(.048,.6),(.045,.52)],(wh,),32); o.location=(-.12,.5,0); box('nb',(.22,.28,.03),(.1,.55,.517),arch,.006).rotation_euler=(0,0,.3)
tube('al',[(1.9,1.6,0),(1.95,1.6,1.4),(1.8,1.5,2.5),(1.0,1.2,2.75),(.62,1.05,2.5)],.022,br); o=lathe('ab',[(1e-4,.05),(.2,.05),(.22,0)],(br,),40); o.location=(1.9,1.6,0)
o=lathe('sh',[(.26,-.2),(.24,-.08),(.12,.02),(.03,.05)],(c1,),48); o.location=(.62,1.05,2.48); sphere('bu',.09,(.62,1.05,2.36),lamp,24); point((.62,1.05,2.2),28,(1,.76,.45),.09)
for x,z,m in ((-2.35,2.0,c2),(-2.35,1.3,arch)): box('fr',(.52,.05,.6),(x,2.27,z+.2),wh,.01); box('fp',(.4,.02,.48),(x,2.24,z+.2),m,0)
area((-2.6,-2.8,3.6),(0,.6,.5),2.2,190,(1,.93,.82)); area((2.6,-3,2.4),(0,.6,.6),2,70,(.85,.92,1)); area((0,2.1,2.0),(0,0,.2),1.0,40,(.85,.92,1))
camera([(1,(-.75,-5.3,1.75),(0,.8,1.3)),(190,(.45,-4.5,1.55),(0,.8,1.28))],lens=31)
s.view_settings.look='AgX - Punchy'; s.view_settings.exposure=.75
run('o7',190)
