# magnifying glass passes over a thought cloud
from common import *
s=reset(world=(.9,.86,.98),strength=.55,samples=28,bounces=7); B=os.path.dirname(os.path.abspath(__file__)); random.seed(4)
s.cycles.transmission_bounces=8
wl=mat('w',(.95,.42,.55),.85); wh=mat('c',(.97,.97,.98),.7,sss=.08); ink=mat('i',(.02,.02,.09),.5); rim=mat('r',(.03,.1,.85),.2,coat=.6); han=mat('h',(1,.66,.02),.3,coat=.5); gl=mat('g',(1,1,1),.0,trans=1,ior=1.42)
box('bk',(30,.2,30),(0,2.6,0),wl,0)
for x,z,r in ((-1.0,.1,.62),(-.45,.55,.72),(.35,.62,.78),(1.02,.15,.64),(.45,-.35,.66),(-.35,-.38,.68),(0,.1,.85)): sphere('c',r,(x,.55,z),wh,64,(1,.62,1))
for x,z,r in ((-1.0,-1.35,.2),(-1.3,-1.8,.12)): sphere('c',r,(x,.4,z),wh,40,(1,.7,1))
F=bpy.data.fonts.load(B+'/nunito-900.ttf')
def text(t,loc,size,m):
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.font=F; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.012; c.materials.append(m); o=link(bpy.data.objects.new('t',c)); o.location=loc; o.rotation_euler=(math.pi/2,0,0); return o
text('"Mesti dia',(0,-.02,.33),.42,ink); text('marah saya"',(0,-.02,-.08),.42,ink)
E=link(bpy.data.objects.new('E',None)); n=72; R=.62
prof=[(1e-4,-.13)]+[(R*k/10,-.13*(1-(k/10)**2)) for k in range(1,11)]; prof+= [(r,-z) for r,z in prof[::-1]][1:]
L=lathe('lens',prof,(gl,),n); L.parent=E
rg=lathe('rim',[(R*.97,-.07),(R*1.13,-.07),(R*1.15,0),(R*1.13,.07),(R*.97,.07),(R*.97,-.07)],(rim,),n); rg.parent=E
h=lathe('hd',[(1e-4,R*1.1),(.06,R*1.1),(.06,R*1.3),(.1,R*1.34),(.12,R*1.6),(.12,R*2.7),(.08,R*2.8),(1e-4,R*2.8)],(han,),40); h.rotation_euler=(math.pi/2,0,0); h.parent=E; 
hh=link(bpy.data.objects.new('hh',None)); h.parent=hh; hh.parent=E; hh.rotation_euler=(0,0,.75)
E.rotation_euler=(math.pi/2,0,0)
for f,x,y,z,ry in ((1,1.9,-1.0,-1.9,.5),(24,.62,-.95,.1,.1),(58,-.6,-.95,.2,-.08),(92,1.0,-1.0,-.95,.12),(125,1.08,-1.0,-1.02,.14)): E.location=(x,y,z); E.rotation_euler=(math.pi/2,ry,0); E.keyframe_insert('location',frame=f); E.keyframe_insert('rotation_euler',frame=f)
area((-3,-4.5,4),(0,0,0),2.2,300,(1,.95,.9)); area((3.5,-3,-.5),(0,0,0),2,90,(.85,.9,1))
camera([(1,(0,-9.4,.1),(0,0,-.35)),(125,(0,-8.5,.1),(0,0,-.32))],lens=55)
s.view_settings.look='AgX - Punchy'; s.view_settings.exposure=.75
run('o4',125)
