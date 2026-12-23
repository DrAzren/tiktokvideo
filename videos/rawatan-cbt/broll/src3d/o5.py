# a door in a dark corridor opens onto warm light
from common import *
s=reset(world=(.02,.03,.09),strength=.8,samples=28,bounces=6)
wal=mat('w',(.05,.08,.28),.8); flo=mat('f',(.09,.09,.2),.25,coat=.4); dr=mat('d',(.9,.12,.28),.4,coat=.3); fr=mat('fr',(.9,.88,.84),.5); br=mat('br',(1,.7,.2),.2,1); sky=mat('sk',(0,0,0),1,emit=(1,.8,.42),es=6); hill=mat('h',(1,.75,.3),.9,emit=(1,.62,.22),es=1.6)
box('fl',(4,14,.2),(0,-2,-.1),flo,0); 
for x in (-1.75,1.75): box('sw',(.2,14,4),(x,-2,2),wal,0); box('sk',(.06,14,.16),(x*.93,-2,.08),fr,.01)
box('ce',(4,14,.2),(0,-2,3.5),wal,0)
DW,DH=1.16,2.35
for x in (-1,1): box('bw',(1.3,.2,4),(x*(DW/2+.65),2,2),wal,0); box('jf',(.11,.3,DH+.1),(x*(DW/2+.05),1.95,(DH+.1)/2),fr,.012)
box('tw',(DW+.1,.2,1.5),(0,2,DH+.75),wal,0); box('tf',(DW+.21,.3,.11),(0,1.95,DH+.05),fr,.012)
box('sky',(7,.05,7),(0,6,2),sky,0); box('of',(7,5,.2),(0,4.4,-.1),hill,0)
E=link(bpy.data.objects.new('E',None)); E.location=(-DW/2,1.92,0)
L=[box('dr',(DW-.02,.07,DH-.01),(DW/2,0,DH/2),dr,.01)]
for z,h in ((.62,.8),(1.68,1.0)):
    for y in (-.04,.04): L.append(box('pn',(.8,.03,h),(DW/2,y,z),dr,.02))
for y in (-.1,.1): L.append(sphere('kb',.055,(DW-.12,y,1.1),br,32))
for o in L:o.parent=E
for f,a in ((1,0),(18,0),(110,-1.35),(190,-1.5)): E.rotation_euler=(0,0,a); E.keyframe_insert('rotation_euler',frame=f)
area((0,4.2,2.2),(0,-1.5,.2),1.5,420,(1,.8,.45)); area((0,-5,3),(0,2,1),2,130,(.6,.7,1))
for y in (-3.5,-.5): point((0,y,3.2),6,(.4,.55,1),.1)
camera([(1,(.0,-5.4,1.35),(0,2,1.2)),(190,(0,-2.6,1.4),(0,2,1.24))],lens=30)
s.view_settings.look='AgX - Punchy'; s.view_settings.exposure=.45
run('o5',190)
