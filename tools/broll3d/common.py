import bpy, bmesh, math, random, sys, os
from mathutils import Vector, Matrix, noise
def reset(w=1080,h=1920,samples=32,fps=30,world=(0.01,0.012,0.04),strength=1.0,bounces=6):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles
    c.samples=int(os.environ.get('SPP',samples)); c.use_denoising=True; c.denoising_quality='FAST'; c.denoising_prefilter='FAST'; c.use_adaptive_sampling=True; c.adaptive_threshold=0.04
    c.max_bounces=bounces; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False
    c.sample_clamp_indirect=4
    s.render.use_persistent_data=True; s.render.resolution_x=w; s.render.resolution_y=h; s.render.fps=fps
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    W=bpy.data.worlds.new('w'); s.world=W; W.use_nodes=True
    bg=W.node_tree.nodes.get('Background') or W.node_tree.nodes.new('ShaderNodeBackground')
    bg.inputs[0].default_value=(*world,1); bg.inputs[1].default_value=strength
    return s
def mat(name,col,rough=.4,metal=0,emit=None,es=0,trans=0,coat=0,sss=0,sheen=0,alpha=1,ior=1.45):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); I=b.inputs
    I['Base Color'].default_value=(*col,1); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['IOR'].default_value=ior
    I['Transmission Weight'].default_value=trans; I['Coat Weight'].default_value=coat; I['Sheen Weight'].default_value=sheen; I['Alpha'].default_value=alpha
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.1,.04,.02)
    if emit: I['Emission Color'].default_value=(*emit,1); I['Emission Strength'].default_value=es
    return m
def link(o): bpy.context.scene.collection.objects.link(o); return o
def mesh(name,v,f,mats=(),smooth=True,mi=None):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); 
    for m in mats: me.materials.append(m)
    for i,p in enumerate(me.polygons):
        p.use_smooth=smooth
        if mi: p.material_index=mi[i]
    me.update(); return link(bpy.data.objects.new(name,me))
def lathe(name,prof,mats,seg=48,pmi=None):
    """prof: [(r,z)], pmi: material index per profile segment"""
    v=[];f=[];mi=[]
    for r,z in prof:
        for i in range(seg):
            a=2*math.pi*i/seg; v.append((r*math.cos(a),r*math.sin(a),z))
    for k in range(len(prof)-1):
        for i in range(seg):
            j=(i+1)%seg; f.append((k*seg+i,k*seg+j,(k+1)*seg+j,(k+1)*seg+i)); mi.append(pmi[k] if pmi else 0)
    o=mesh(name,v,f,mats,True,mi); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def sphere(name,r,loc,m,seg=48,scale=(1,1,1)):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=r); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons:p.use_smooth=True
    me.materials.append(m); o=link(bpy.data.objects.new(name,me)); o.location=loc; o.scale=scale; return o
def box(name,size,loc,m,bev=.02,seg=4):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); me=bpy.data.meshes.new(name)
    for v in bm.verts: v.co=Vector((v.co.x*size[0],v.co.y*size[1],v.co.z*size[2]))
    bm.to_mesh(me); bm.free(); me.materials.append(m); o=link(bpy.data.objects.new(name,me)); o.location=loc
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg
    for p in me.polygons:p.use_smooth=True
    return o
def tube(name,pts,r,m,radii=None,res=3):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.use_fill_caps=True
    sp=c.splines.new('NURBS'); sp.points.add(len(pts)-1); sp.use_endpoint_u=True; sp.order_u=min(4,len(pts))
    for i,p in enumerate(pts): sp.points[i].co=(*p,1); sp.points[i].radius=radii[i] if radii else 1
    c.materials.append(m); return link(bpy.data.objects.new(name,c))
def area(loc,target,size,power,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=col; o=link(bpy.data.objects.new('a',l)); o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def point(loc,power,col,r=.05):
    l=bpy.data.lights.new('p','POINT'); l.energy=power; l.color=col; l.shadow_soft_size=r; o=link(bpy.data.objects.new('p',l)); o.location=loc; return o
def camera(keys,lens=50,fstop=2.8,focus=None):
    """keys: [(frame,loc,target)]"""
    c=bpy.data.cameras.new('c'); c.lens=lens; o=link(bpy.data.objects.new('c',c)); bpy.context.scene.camera=o; o.rotation_mode='QUATERNION'
    for f,l,t in keys:
        o.location=l; o.rotation_quaternion=(Vector(t)-Vector(l)).to_track_quat('-Z','Y'); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
    if focus: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; e=link(bpy.data.objects.new('foc',None)); e.location=focus; c.dof.focus_object=e
    return o
def run(name,frames):
    """argv: still F PCT | range A B STEP PCT"""
    s=bpy.context.scene; a=sys.argv[1:]; d=os.path.dirname(os.path.abspath(__file__)); s.render.image_settings.file_format='PNG'
    if a[0]=='still':
        s.render.resolution_percentage=int(a[2]); s.frame_set(int(a[1])); s.render.filepath=f'{d}/{name}_still{a[1]}.png'; bpy.ops.render.render(write_still=True); return
    if a[0]=='sub':   # sub FIRST LAST COUNT PCT [SKIP]: COUNT real frames spread over FIRST..LAST (no optical-flow warping)
        import time; s.render.resolution_percentage=int(a[4]); n=int(a[3]); os.makedirs(f'{d}/{name}_sub',exist_ok=True)
        for i in range(n):
            p=f'{d}/{name}_sub/{i:04d}.png'
            if os.path.exists(p): continue
            x=int(a[1])+(int(a[2])-int(a[1]))*i/(n-1); t=time.time(); s.frame_set(int(x),subframe=x-int(x)); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FRAME',i,round(time.time()-t,1),flush=True)
        return
    s.render.resolution_percentage=int(a[4]); os.makedirs(f'{d}/{name}',exist_ok=True)
    for f in range(int(a[1]),int(a[2])+1,int(a[3])):
        p=f'{d}/{name}/{f:04d}.png'
        if os.path.exists(p): continue
        import time; t=time.time(); s.frame_set(f); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FRAME',f,round(time.time()-t,1),flush=True)
