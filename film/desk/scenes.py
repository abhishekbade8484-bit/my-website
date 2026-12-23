import bpy,sys,math,random,bmesh
from mathutils import Vector
S,which,out,W,H,SP=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
name,cam=which.split(':'); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; random.seed(3)
def mat(n,col,rough=.5,metal=0,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    for a,b in k.items(): p.inputs[a.replace('_',' ')].default_value=b
    return m
def bump(m,scale,st,kind='ShaderNodeTexNoise',dist=.01):
    t=m.node_tree; n=t.nodes.new(kind); n.inputs['Scale'].default_value=scale; b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=dist; c=t.nodes.new('ShaderNodeTexCoord'); t.links.new(c.outputs['Object'],n.inputs['Vector']); t.links.new(n.outputs[0],b.inputs['Height']); t.links.new(b.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']); return m
def pic(f,rough=.7):
    m=mat(f,(1,1,1),rough); t=m.node_tree; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f'{S}/obj/tex/{f}.png'); t.links.new(i.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
leather=bump(mat('lea',(.018,.075,.052),.42),16,.35,'ShaderNodeTexVoronoi',.012); brass=bump(mat('brass',(.80,.50,.17),.24,1),6,.04); gold=mat('gold',(1,.66,.28),.13,1); steel=bump(mat('steel',(.62,.62,.63),.24,1),5,.05); resin=mat('resin',(.006,.007,.008),.16); teak=bump(mat('teak',(.12,.05,.02),.4),3,.2); card=bump(mat('card',(.42,.25,.12),.85),40,.1); tape=mat('tape',(.55,.40,.22),.3); plain=mat('plain',(.86,.84,.79),.75)
def ob(n,me,m,loc=(0,0,0),rot=(0,0,0),smooth=True,bev=0):
    o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=[math.radians(a) for a in rot]
    if m: me.materials.append(m)
    if smooth and hasattr(me,'polygons'):
        for p in me.polygons: p.use_smooth=True
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'; b.harden_normals=False
    return o
def lathe(n,prof,m,loc=(0,0,0),rot=(0,0,0),seg=72,caps=True):   # prof: (radius,z)
    v=[];f=[]
    for r,z in prof:
        for i in range(seg): a=2*math.pi*i/seg; v.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(seg): k=(i+1)%seg; f.append((j*seg+i,j*seg+k,(j+1)*seg+k,(j+1)*seg+i))
    if caps: f+= [tuple(range(seg))[::-1],tuple(range((len(prof)-1)*seg,len(prof)*seg))]
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); return ob(n,me,m,loc,rot)
def box(n,s,m,loc=(0,0,0),rot=(0,0,0),bev=.01):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); me=bpy.data.meshes.new(n); bm.to_mesh(me)
    for v in me.vertices: v.co=Vector((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))
    return ob(n,me,m,loc,rot,False,bev)
def curve(n,pts,r,m,loc=(0,0,0),rot=(0,0,0),cyc=False,flat=None):
    c=bpy.data.curves.new(n,'CURVE'); c.dimensions='3D'; c.resolution_u=12; s=c.splines.new('POLY'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_cyclic_u=cyc
    if flat:
        b=bpy.data.curves.new(n+'b','CURVE'); q=b.splines.new('POLY'); w,h=flat; e=min(w,h)*.3; P=[(-w+e,-h),(w-e,-h),(w,-h+e),(w,h-e),(w-e,h),(-w+e,h),(-w,h-e),(-w,-h+e)]; q.points.add(7); q.use_cyclic_u=True
        for p,a in zip(q.points,P): p.co=(*a,0,1)
        bo=bpy.data.objects.new(n+'b',b); sc.collection.objects.link(bo); bo.hide_render=True; c.bevel_mode='OBJECT'; c.bevel_object=bo; c.use_fill_caps=True
    else: c.bevel_depth=r; c.bevel_resolution=6; c.use_fill_caps=True
    return ob(n,c,m,loc,rot)
def sheet(n,w,h,m,loc,rz=0,curl=.05,seed=0,z0=.004):
    N=40; v=[];f=[];uv=[]; r=random.Random(seed); a,b,c=[r.uniform(0,6) for _ in range(3)]
    for j in range(N+1):
        for i in range(N+1):
            u,t=i/N,j/N; d=max(0,u+t-1.55)**2*1.1+max(0,(1-u)+(1-t)-1.7)**2*.9; v.append(((u-.5)*w,(t-.5)*h,z0+d*curl*8*min(w,h)/3+.006*(1+math.sin(u*5+a)*math.sin(t*4+b)))); uv.append((u,t))
    for j in range(N):
        for i in range(N): k=j*(N+1)+i; f.append((k,k+1,k+N+2,k+N+1))
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f); l=me.uv_layers.new()
    for p in me.polygons:
        for q in p.loop_indices: l.data[q].uv=uv[me.loops[q].vertex_index]
    return ob(n,me,m,loc,(0,0,rz))
def circ(r,n=96,a0=0,a1=360): return [(r*math.cos(math.radians(a0+(a1-a0)*i/n)),r*math.sin(math.radians(a0+(a1-a0)*i/n)),0) for i in range(n+(a1-a0<360))]
def pen(loc,rz,open_=True):
    e=bpy.data.objects.new('pen',None); sc.collection.objects.link(e); e.location=loc; e.rotation_euler=(0,math.radians(90),math.radians(rz)); P=[]
    P.append(lathe('body',[(.02,-.95),(.075,-.93),(.088,-.6),(.095,0),(.094,.42)],resin)); P.append(lathe('band',[(.0955,.42),(.0985,.43),(.0985,.47),(.0955,.48)],gold)); P.append(lathe('grip',[(.074,.48),(.066,.62),(.06,.76),(.068,.80),(.03,.81)],resin))
    v=[(-.045,0,.80),(.045,0,.80),(.062,.012,.93),(.004,0,1.17),(-.004,0,1.17),(-.062,.012,.93),(0,-.055,.80),(0,-.055,.95)]; me=bpy.data.meshes.new('nib'); me.from_pydata(v,[],[(0,6,7,5),(6,1,2,7),(5,7,4),(7,2,3),(7,3,4)]); q=ob('nib',me,gold); s=q.modifiers.new('s','SOLIDIFY'); s.thickness=.008; P.append(q)
    for p in P: p.parent=e
# desk
box('desk',(40,40,.2),leather,(0,0,-.1),bev=0)
box('edge',(40,1.4,.5),teak,(0,7.2,-.12),bev=.04); curve('trim',[(-20,6.25,.004),(20,6.25,.004)],.018,brass)
T=(0,0,.2); focus=T
if name=='criminal':
    sheet('n2',2.1,2.97,plain,(.35,.12,0),-13,.03,2); sheet('n',2.1,2.97,pic('notice'),(-.25,-.1,.012),7,.09,5)
    def cuff(loc,rz,openA):
        e=bpy.data.objects.new('c',None); sc.collection.objects.link(e); e.location=loc; e.rotation_euler=(0,0,math.radians(rz)); R=.5
        a=curve('fix',circ(R,60,150,395),0,steel,(0,0,.075),flat=(.03,.065)); a.parent=e; b=curve('fix2',circ(R,60,150,395),0,steel,(0,0,.075),flat=(.045,.018)); b.parent=e
        p=Vector((R*math.cos(math.radians(150)),R*math.sin(math.radians(150)),.075)); h=bpy.data.objects.new('h',None); sc.collection.objects.link(h); h.parent=e; h.location=p; h.rotation_euler=(0,0,math.radians(openA))
        arm=curve('arm',[(x-p.x,y-p.y,0) for x,y,_ in circ(R*.985,40,150,28)],0,steel,flat=(.026,.03)); arm.parent=h
        for k in range(13):
            an=math.radians(30+k*4.2); t=box('t',(.05,.028,.056),steel,(R*1.05*math.cos(an)-p.x,R*1.05*math.sin(an)-p.y,0),(0,0,math.degrees(an)+20),.004); t.parent=h
        k=box('lock',(.30,.40,.15),steel,(R*.98,.05,.077),(0,0,4),.035); k.parent=e; q=lathe('rv',[(.055,0),(.055,.012),(.03,.022)],steel,(p.x,p.y,.142)); q.parent=e
        kh=lathe('kh',[(.028,0),(.028,.003)],resin,(R*1.0,.12,.152)); kh.parent=e
    cuff((.95,-.62,.0),65,48); cuff((1.85,.65,.0),245,0)
    for i,(x,y,a) in enumerate(((1.27,-.13,57),(1.37,.02,57),(1.48,.16,57))): curve('l',[(math.copysign(abs(math.cos(t))**.7,math.cos(t))*.105,math.sin(t)*.055,0) for t in [2*math.pi*k/40 for k in range(40)]],.018,steel,(x,y,.07+.02*(i%2)),(70 if i%2 else 0,0,a),True)
    key=(-.2,-.95,.05); curve('kr',circ(.12),.022,steel,key,cyc=True); lathe('ks',[(.026,0),(.026,.42)],steel,(key[0]+.12,key[1],.05),(0,90,0)); box('kb',(.07,.09,.03),steel,(key[0]+.5,key[1]-.05,.05),bev=.004)
    T=(.55,-.15,.1); C={'a':((1.5,-4.4,3.3),T,46),'b':((3.3,-3.0,1.45),(1.15,0,.15),60)}
if name=='property':
    sheet('p',4.6,3.45,pic('plan'),(-.1,.3,0),-9,.05,8)
    def key(loc,rz,s=1,tag=False):
        e=bpy.data.objects.new('k',None); sc.collection.objects.link(e); e.location=loc; e.rotation_euler=(0,0,math.radians(rz)); e.scale=(s,s,s); P=[]
        for a in (90,210,330): P.append(curve('b',circ(.155),.042,brass,(.17*math.cos(math.radians(a)),.17*math.sin(math.radians(a)),0),cyc=True))
        P.append(lathe('col',[(.05,.27),(.095,.29),(.095,.35),(.065,.37),(.065,.42),(.085,.43),(.085,.47),(.055,.49),(.052,1.55),(.062,1.56),(.062,1.62),(.04,1.64)],brass,rot=(0,90,0)))
        for x,w,d in ((1.28,.1,.34),(1.47,.1,.27)): P.append(box('bit',(w,d,.045),brass,(x,-d/2-.02,0),bev=.008))
        P.append(box('bit',(.29,.1,.045),brass,(1.375,-.09,0),bev=.008))
        for p in P: p.parent=e
    key((-.75,-.75,.085),24,1.15); key((.15,.35,.075),-38,.95)
    curve('ring',circ(.42),.02,steel,(-.55,-.35,.09),(6,4,0),True)
    T=(-.05,-.15,.05); C={'a':((.9,-4.6,3.1),T,46),'b':((-2.7,-3.0,1.4),(-.1,-.35,.08),58)}
if name=='family':
    def ring(loc,rot,r=.34):
        pr=[]
        for k in range(24): a=2*math.pi*k/24; pr.append((r+.028*math.cos(a),.07*math.sin(a)))
        lathe('r',pr+[pr[0]],gold,loc,rot,128,False)
    ring((-.55,-.25,.075),(0,0,0),.36); ring((.95,.35,.335),(0,82,34),.31)
    sheet('d',2.1,2.97,plain,(1.1,1.5,0),24,.03,3); T=(.15,.0,.1); C={'a':((-.3,-3.7,1.75),(.2,.05,.12),56),'b':((-2.6,-2.0,1.1),(.05,0,.12),62)}
if name=='cheque':
    sheet('q2',2.0*1.5,.9*1.5,plain,(.4,.75,0),10,.02,6); sheet('q',2.0*1.5,.9*1.5,pic('cheque'),(-.1,0,.012),-7,.07,9); pen((.35,-.98,.1),12)
    T=(.05,-.12,.05); C={'a':((.5,-4.3,3.1),T,45),'b':((-2.6,-2.5,1.25),(-.1,-.1,.05),58)}
if name=='consumer':
    w,d,h=2.1,1.5,1.0; r=-24; e=bpy.data.objects.new('bx',None); sc.collection.objects.link(e); e.location=(-.35,.65,0); e.rotation_euler=(0,0,math.radians(r)); t=.03; P=[]
    for s,l in (((w,t,h),(0,-d/2,h/2)),((w,t,h),(0,d/2,h/2)),((t,d,h),(-w/2,0,h/2)),((t,d,h),(w/2,0,h/2)),((w,d,t),(0,0,t))): P.append(box('w',s,card,l,bev=.006))
    for s,l,a in (((w,d/2,t),(0,-d/2-.27,h-.22),(48,0,0)),((w,d/2,t),(0,d/2+.2,h+.24),(52,0,0)),((.55,d,t),(-w/2-.2,0,h+.16),(0,38,0)),((.55,d,t),(w/2+.2,0,h-.16),(0,38,0))): P.append(box('fl',s,card,l,a,.006))
    for x in (-.6,-.2,.25,.6):
        for y in (-.4,0,.4): P.append(sheet('cr',.8,.75,plain,(x,y,h-.32+random.uniform(-.06,.1)),random.uniform(0,90),.6,random.randint(0,99)))
    P.append(box('tp',(.28,.012,.5),tape,(0,-d/2-.02,h-.25),bev=0))
    for p in P: p.parent=e
    sheet('rc',.98,2.1,pic('receipt'),(1.35,-.75,0),16,.12,12)
    T=(.2,.1,.4); C={'a':((1.0,-5.2,3.2),(.25,.05,.35),46),'b':((2.4,-4.2,1.9),(.7,-.2,.35),58)}
if name=='employment':
    for i in range(3): sheet('u%d'%i,2.1,2.97,plain,(.06*i-.1,.05*i,.008*i),-10+3*i,.02,i)
    sheet('c',2.1,2.97,pic('contract'),(0,0,.03),-3,.06,21); pen((.55,-.72,.14),-152); lathe('cap',[(.02,-.36),(.105,-.34),(.112,.3),(.118,.31),(.118,.36),(.108,.37)],resin,(1.55,-.55,.118),(0,90,62)); 
    T=(.1,-.45,.05); C={'a':((.9,-4.3,2.9),(.15,-.35,.05),48),'b':((2.7,-3.0,1.3),(.25,-.6,.08),58)}
# window light: pointed arches cut in a wall, sun behind
sun=bpy.data.lights.new('s','SUN'); sun.energy=9; sun.color=(1,.74,.46); sun.angle=.016; so=ob('s',sun,None,smooth=False); D=Vector((.80,-.42,-.50)).normalized(); so.rotation_euler=D.to_track_quat('-Z','Y').to_euler()
u=Vector((-D.y,D.x,0)).normalized(); vv=u.cross(D).normalized()*-1; vv=vv if vv.z>0 else -vv; O=Vector((.15,.1,0))-D*11
def P2(a,b): return O+u*a+vv*b
bm=bmesh.new(); outer=[bm.verts.new(P2(a,b)) for a,b in ((-14,-14),(14,-14),(14,14),(-14,14))]; E=[bm.edges.new((outer[i],outer[(i+1)%4])) for i in range(4)]
def win(cx,w,z0,s):
    pts=[(cx-w/2,z0)]+[(cx-w/2+w-w*math.cos(t),s+w*math.sin(t)) for t in [math.pi/3*i/14 for i in range(15)]]+[(cx+w/2-w+w*math.cos(t),s+w*math.sin(t)) for t in [math.pi/3*(13-i)/14 for i in range(14)]]+[(cx+w/2,z0)]
    vs=[bm.verts.new(P2(*p)) for p in pts]; E.extend(bm.edges.new((vs[i],vs[(i+1)%len(vs)])) for i in range(len(vs)))
for cx in (-3.05,0,3.05):
    for k in (-.53,.53): win(cx+k*1.05,1.0,-1.9,.75)
bmesh.ops.triangle_fill(bm,use_beauty=True,edges=E); me=bpy.data.meshes.new('wall'); bm.to_mesh(me); wl=ob('wall',me,mat('w',(.05,.05,.05),1),smooth=False); wl.visible_camera=False; wl.visible_glossy=False
ar=bpy.data.lights.new('f','AREA'); ar.energy=70; ar.size=5; ar.color=(.62,.80,.86); ao=ob('f',ar,None,(-4,3,5),smooth=False); ao.rotation_euler=(Vector((0,0,0))-ao.location).to_track_quat('-Z','Y').to_euler()
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(.10,.13,.13,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.5
loc,tg,lens=C[cam]; c=bpy.data.cameras.new('c'); c.lens=lens; c.dof.use_dof=True; c.dof.focus_distance=(Vector(tg)-Vector(loc)).length; c.dof.aperture_fstop=.45 if cam=='b' else .9; c.sensor_width=36; co=ob('c',c,None,loc,smooth=False); co.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.camera=co
sc.render.engine='CYCLES'; sc.cycles.samples=SP; sc.cycles.use_denoising=True; sc.cycles.max_bounces=6; sc.cycles.sample_clamp_indirect=4; sc.render.resolution_x=W; sc.render.resolution_y=H; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.1; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
