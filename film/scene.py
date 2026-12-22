import bpy, math, sys, os
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
frames=[float(x) for x in A[0].split(',')]; W=int(A[1]); SPP=int(A[2]); OUT=A[3]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
def mat(name,build):
    m=bpy.data.materials.new(name); m.use_nodes=True; build(m.node_tree,m.node_tree.nodes['Principled BSDF']); return m
def stone(base,dark,brick,rough=.8):
    def b(t,p):
        n=t.nodes; l=t.links; tc=n.new('ShaderNodeTexCoord'); no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.7; no.inputs['Detail'].default_value=9; l.new(tc.outputs['Object'],no.inputs['Vector'])
        r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.72; r.color_ramp.elements[0].color=(*dark,1); r.color_ramp.elements[1].color=(*base,1); l.new(no.outputs[0],r.inputs[0])
        f=n.new('ShaderNodeTexNoise'); f.inputs['Scale'].default_value=22; f.inputs['Detail'].default_value=6; l.new(tc.outputs['Object'],f.inputs['Vector'])
        bu=n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.35; bu.inputs['Distance'].default_value=.03; l.new(f.outputs[0],bu.inputs['Height'])
        out=r.outputs[0]
        if brick:
            k=n.new('ShaderNodeTexBrick'); k.inputs['Scale'].default_value=1; k.inputs['Brick Width'].default_value=1.05; k.inputs['Row Height'].default_value=.46; k.inputs['Mortar Size'].default_value=.012; k.inputs['Color1'].default_value=(1,1,1,1); k.inputs['Color2'].default_value=(.68,.66,.64,1); k.inputs['Mortar'].default_value=(.18,.17,.16,1); l.new(tc.outputs['Object'],k.inputs['Vector'])
            mx=n.new('ShaderNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.9; l.new(out,mx.inputs[1]); l.new(k.outputs[0],mx.inputs[2]); out=mx.outputs[0]
            b2=n.new('ShaderNodeBump'); b2.invert=True; b2.inputs['Distance'].default_value=.02; l.new(k.outputs[1],b2.inputs['Height']); l.new(bu.outputs[0],b2.inputs['Normal']); l.new(b2.outputs[0],p.inputs['Normal'])
        else: l.new(bu.outputs[0],p.inputs['Normal'])
        l.new(out,p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough
    return b
STONE=mat('stone',stone((.36,.29,.22),(.15,.115,.085),True)); TRIM=mat('trim',stone((.42,.34,.26),(.19,.15,.11),False,.7))
def fl(t,p):
    n=t.nodes;l=t.links; tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.pi/4); l.new(tc.outputs['Object'],mp.inputs[0]); c=n.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value=1.0; c.inputs['Color1'].default_value=(.20,.165,.13,1); c.inputs['Color2'].default_value=(.035,.032,.03,1); l.new(mp.outputs[0],c.inputs[0]); 
    no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.2; no.inputs['Detail'].default_value=8; l.new(tc.outputs['Object'],no.inputs[0]); r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=.35; r.inputs[2].default_value=.7; r.inputs[3].default_value=.1; r.inputs[4].default_value=.38; l.new(no.outputs[0],r.inputs[0]); l.new(r.outputs[0],p.inputs['Roughness']); l.new(c.outputs[0],p.inputs['Base Color'])
FLOOR=mat('floor',fl)
def wood(t,p):
    n=t.nodes;l=t.links; tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(9,.7,9); l.new(tc.outputs['Object'],mp.inputs[0]); no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2; no.inputs['Detail'].default_value=8; no.inputs['Distortion'].default_value=1; l.new(mp.outputs[0],no.inputs[0]); r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.035,.014,.006,1); r.color_ramp.elements[1].color=(.17,.07,.028,1); l.new(no.outputs[0],r.inputs[0]); l.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.38
WOOD=mat('wood',wood)
def brass(t,p): p.inputs['Base Color'].default_value=(.78,.49,.17,1); p.inputs['Metallic'].default_value=1; p.inputs['Roughness'].default_value=.24
BRASS=mat('brass',brass)
def emis(c,s):
    def b(t,p): p.inputs['Base Color'].default_value=(0,0,0,1); p.inputs['Emission Color'].default_value=(*c,1); p.inputs['Emission Strength'].default_value=s
    return b
def add(name,data,m,loc=(0,0,0),rot=(0,0,0),parent=None):
    o=bpy.data.objects.new(name,data); col.objects.link(o); o.location=loc; o.rotation_euler=rot
    if m: data.materials.append(m) if len(data.materials)==0 else None
    if parent: o.parent=parent
    return o
def arch(w,s,n=14):   # equilateral pointed arch: jamb, curve, jamb
    h=w/2; R=w; L=[]
    for i in range(n+1):
        a=math.pi-(math.pi/3)*i/n; L.append((h+R*math.cos(a), s+R*math.sin(a)))
    return L+[(-x,z) for x,z in L[::-1][1:]]
def flat(outer,holes,ext,bev=.0):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=1
    for pts in [outer]+holes:
        s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=True
        for p,q in zip(s.points,pts): p.co=(q[0],q[1],0,1)
    return c
def tube(pts,r,cyc=False,res=5):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=cyc
    for p,q in zip(s.points,pts): p.co=(*q,1)
    return c
def lathe(prof,n=40):
    me=bpy.data.meshes.new('l'); v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in prof for i in range(n)]
    f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]
    me.from_pydata(v,[],f); me.polygons.foreach_set('use_smooth',[True]*len(f)); me.update(); return me
def box(x,y,z): 
    me=bpy.data.meshes.new('b'); v=[(a*x/2,b*y/2,c*z/2) for a in(-1,1) for b in(-1,1) for c in(-1,1)]; me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.update(); return me
HW=3.1; BAY=5.0; N=8; SPR=5.6; LEN=BAY*N
X90=math.pi/2
# side walls: plane local x->world y, local y->world z
hole=[(x,z) for x,z in arch(3.5,2.7)]
def sidewall(x,holes):
    hs=[]
    if holes:
        for i in range(-1,N):
            cy=i*BAY+BAY/2; hs.append([(cy-1.75,.03)]+[(cy+a,b) for a,b in hole]+[(cy+1.75,.03)])
    add('w',flat([(-BAY,0),(LEN,0),(LEN,SPR+.3),(-BAY,SPR+.3)],hs,.42),STONE,(x,0,0),(X90,0,X90))
sidewall(HW+.45,True); sidewall(-HW-.45,False)
# blind arches on the left wall and moulded arches on both sides
for i in range(-1,N):
    cy=i*BAY+BAY/2
    for sx in (1,-1):
        for k,(w,r,o) in enumerate([(3.62,.085,0),(3.95,.07,.05),(3.35,.05,-.06)]):
            pts=[(sx*(HW+.03-(.02*k)),cy-w/2,0)]+[(sx*(HW+.03-.02*k),cy+a,b) for a,b in arch(w,2.7)]+[(sx*(HW+.03-.02*k),cy+w/2,0)]
            add('m',tube(pts,r),TRIM)
# columns: a cluster of shafts at each bay line
prof=lambda r:[(r*1.9,0),(r*1.9,.22),(r*1.55,.3),(r*1.6,.42),(r*1.1,.5),(r,.62),(r,SPR-.72),(r*1.2,SPR-.66),(r*1.08,SPR-.58),(r*1.5,SPR-.3),(r*1.9,SPR-.12),(r*1.95,SPR+.02)]
big,small=lathe(prof(.2)),lathe(prof(.105),24)
big.materials.append(TRIM); small.materials.append(TRIM)
for i in range(-1,N+1):
    for sx in (1,-1):
        add('c',big,None,(sx*(HW-.12),i*BAY,0))
        for dy in (.3,-.3): add('c',small,None,(sx*(HW-.02),i*BAY+dy,0))
        add('cap',box(.75,1.05,.16),TRIM,(sx*(HW-.08),i*BAY,SPR+.06)); add('pl',box(.8,1.1,.2),TRIM,(sx*(HW-.08),i*BAY,.1))
# pointed vault
va=arch(2*HW,SPR+.1,20); v=[];f=[]
for j in range(2): v+=[(x,(-BAY,LEN)[j],z+.12) for x,z in va]
n=len(va); f=[(i,i+1,n+i+1,n+i) for i in range(n-1)]; me=bpy.data.meshes.new('v'); me.from_pydata(v,[],f); me.update(); vo=add('vault',me,TRIM); md=vo.modifiers.new('s','SOLIDIFY'); md.thickness=.4; md.offset=1
me.materials.clear(); me.materials.append(STONE)
for i in range(-1,N+1): add('r',tube([(x*.985,i*BAY,z) for x,z in va],.16),TRIM)
for i in range(-1,N):
    for s in (0,1):
        add('d',tube([(x*.99,i*BAY+BAY*((k/(n-1)) if s else 1-k/(n-1)),z+.03) for k,(x,z) in enumerate(va)],.085),TRIM)
add('ridge',tube([(0,-BAY,va[n//2][1]),(0,LEN,va[n//2][1])],.1),TRIM)
for i in range(-1,N): add('boss',lathe([(0,-.14),(.2,-.1),(.3,0),(.2,.1),(0,.14)],20),BRASS,(0,i*BAY+BAY/2,va[n//2][1]-.06))
# floor
add('floor',box(60,140,.2),FLOOR,(0,30,-.1))
# end wall with door opening
DW=3.6; DS=4.0; da=arch(DW,DS)
add('end',flat([(-9.5,0),(9.5,0),(9.5,17),(-9.5,17)],[[(-DW/2,.02)]+da+[(DW/2,.02)]],.4),STONE,(0,LEN+.4,0),(X90,0,0))
for k in range(4):
    w=DW+.16+k*.3; add('dm',tube([(-w/2,LEN-.02-k*.07,0)]+[(x,LEN-.02-k*.07,z) for x,z in arch(w,DS)]+[(w/2,LEN-.02-k*.07,0)],.085),TRIM)
# doors
hinges=[]
for sx in (-1,1):
    e=bpy.data.objects.new('h',None); col.objects.link(e); e.location=(sx*DW/2,LEN+.45,0); hinges.append((e,sx))
    half=[(0,.03)]+[(x+DW/2,z) for x,z in da if x<=0.0001]+[(DW/2-.012,.03)]
    if sx==1: half=[(-x,z) for x,z in half]
    add('leaf',flat(half,[],.07,.01),WOOD,(0,0,0),(X90,0,0),e)
    for r in range(5):
        for c in range(2):
            z=.62+r*.92; x=-sx*(.46+c*.84)
            if r==4 and c==0: continue
            add('p',box(.66,.09,.76),WOOD,(x,-.08,z),(0,0,0),e); add('p2',box(.44,.09,.54),WOOD,(x,-.115,z),(0,0,0),e)
            add('st',lathe([(0,.05),(.035,.04),(.055,0)],14),BRASS,(x,-.165,z),(X90,0,0),e)
    for z in (.16,1.08,2.0,2.92,3.84):
        for q in range(7): add('s',lathe([(0,.035),(.022,.026),(.034,0)],12),BRASS,(-sx*(.16+q*.25),-.08,z),(X90,0,0),e)
    add('ring',tube([(-sx*1.5+.13*math.cos(a/16*6.2832),-.17,1.55+.13*math.sin(a/16*6.2832)) for a in range(16)],.02,True),BRASS,parent=e)
# hall of the scales
HY=LEN+.8; HL=20; HX=9
WIN=mat('win',emis((1,.60,.27),2.6))
back=[]
for cx,w,s in ((0,3.0,7.4),(-4.3,2.0,6.6),(4.3,2.0,6.6)): back.append([(cx-w/2,3.4)]+[(cx+x,z) for x,z in arch(w,s)]+[(cx+w/2,3.4)])
add('back',flat([(-HX,0),(HX,0),(HX,17),(-HX,17)],back,.5),STONE,(0,HY+HL,0),(X90,0,0))
for (cx,w,s) in ((0,3.0,7.4),(-4.3,2.0,6.6),(4.3,2.0,6.6)):
    add('mm',tube([(cx,HY+HL-.1,3.4),(cx,HY+HL-.1,s+w*.86)],.07),TRIM)
    for o in (.3,.6): add('mm',tube([(cx-w/2-o/2,HY+HL-.55,3.3)]+[(cx+x*(1+o/w),HY+HL-.55,z+o*.2) for x,z in arch(w,s)]+[(cx+w/2+o/2,HY+HL-.55,3.3)],.08),TRIM)
    for z in range(5,int(s+w*.5)): add('mm',tube([(cx-w/2,HY+HL-.1,z-.4),(cx+w/2,HY+HL-.1,z-.4)],.035),TRIM)
add('glow',box(40,.1,30),WIN,(0,HY+HL+7,10))
for sx in (-1,1):
    add('sw',flat([(0,0),(HL,0),(HL,17),(0,17)],[],.3),STONE,(sx*HX,HY,0),(X90,0,X90))
    for i in range(1,4): add('hc',lathe([(.7,0),(.7,.4),(.5,.55),(.42,.8),(.42,11),(.75,12),(.8,17)],32),TRIM,(sx*(HX-1.9),HY+i*5-1,0))
add('roof',box(20,HL+2,.4),STONE,(0,HY+HL/2,17))
# plinth, steps and scales
SY=HY+10.5
for k,(r,h) in enumerate(((3.1,.18),(2.6,.36),(2.1,.54))): add('step',lathe([(0,h),(r,h),(r,0)],72).copy(),TRIM,(0,SY,0)).data.polygons.foreach_set('use_smooth',[False]*144)
add('ped',lathe([(1.0,.5),(1.0,.75),(.82,.85),(.7,1.0),(.7,1.75),(.85,1.9),(.95,1.98),(.95,2.1),(0,2.1)],64),TRIM,(0,SY,0))
add('stem',lathe([(.62,2.1),(.62,2.17),(.5,2.24),(.3,2.32),(.16,2.45),(.1,2.62),(.17,2.76),(.1,2.9),(.065,3.1),(.06,4.0),(.11,4.08),(.13,4.16),(.07,4.25),(.05,4.4),(.05,5.0),(.12,5.08),(.14,5.2),(.12,5.32),(.05,5.4),(.09,5.5),(.1,5.58),(.06,5.68),(0,5.85)],48),BRASS,(0,SY,0))
beam=bpy.data.objects.new('beam',None); col.objects.link(beam); beam.location=(0,SY,5.2)
B=1.65
for s in (-1,1):
    pts=[]
    for i in range(25):
        t=i/24; pts.append((s*B*t,0,.26*math.sin(t*math.pi)*(1-t*.35)-.02*t)); 
    c=tube(pts,.05); 
    for i,p in enumerate(c.splines[0].points): p.radius=1.25-.75*i/24
    add('bm',c,BRASS,parent=beam); add('kn',lathe([(0,-.09),(.07,-.05),(.085,0),(.07,.05),(0,.09)],24),BRASS,(s*B,0,-.02),parent=beam)
    sp=[(s*(.18+.2*math.sin(a*.42)*(1-a/22)),0,-.02-.1*a/22-.16*(1-math.cos(a*.42))*(1-a/22)) for a in range(22)]; add('sc',tube(sp,.022),BRASS,parent=beam)
pans=[]
for s in (-1,1):
    e=bpy.data.objects.new('pan',None); col.objects.link(e); pans.append((e,s))
    add('pn',lathe([(0,-1.98),(.3,-1.95),(.5,-1.87),(.62,-1.74),(.66,-1.73),(.65,-1.71),(.6,-1.72),(.48,-1.83),(.28,-1.91),(0,-1.94)],56),BRASS,parent=e)
    add('hk',tube([(.05*math.cos(a/12*6.283),0,-.12+.07*math.sin(a/12*6.283)) for a in range(12)],.014,True),BRASS,parent=e)
    for k in range(3):
        a=k*2.0944+.5; p0=Vector((0,0,-.18)); p1=Vector((.63*math.cos(a),.63*math.sin(a),-1.73)); m=22
        for q in range(m):   # real chain links
            c=p0.lerp(p1,(q+.5)/m); d=(p1-p0).normalized(); side=d.cross(Vector((0,0,1))).normalized(); 
            if q%2: side=d.cross(side)
            hl=(p1-p0).length/m*.66; add('ln',tube([tuple(c+d*hl*math.cos(t/8*6.283)+side*.018*math.sin(t/8*6.283)) for t in range(8)],.0065,True,1),BRASS,parent=e)
# light
sun=bpy.data.lights.new('sun','SUN'); sun.energy=24; sun.color=(1,.70,.40); sun.angle=.012; so=add('sun',sun,None); so.rotation_euler=Vector((-1,-.5,-.50)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.20,.38,.62,1); w.node_tree.nodes['Background'].inputs[1].default_value=.22
sp=bpy.data.lights.new('spot','SPOT'); sp.energy=16000; sp.color=(1,.80,.52); sp.spot_size=.36; sp.spot_blend=.5; sp.shadow_soft_size=.18; o=add('spot',sp,None,(2.6,SY-3.4,16.3)); o.rotation_euler=(Vector((0,SY,3.4))-o.location).to_track_quat('-Z','Y').to_euler()
fi=bpy.data.lights.new('fill','AREA'); fi.energy=260; fi.size=5; fi.color=(.55,.72,1); o=add('fill',fi,None,(-6,SY-7,6)); o.rotation_euler=(Vector((0,SY,4))-o.location).to_track_quat('-Z','Y').to_euler()
fog=bpy.data.materials.new('fog'); fog.use_nodes=True; t=fog.node_tree; t.nodes.clear(); ou=t.nodes.new('ShaderNodeOutputMaterial'); vs=t.nodes.new('ShaderNodeVolumeScatter'); vs.inputs['Density'].default_value=.0065; vs.inputs['Anisotropy'].default_value=.45; t.links.new(vs.outputs[0],ou.inputs['Volume'])
add('fogbox',box(6.9,LEN+5.2,11.4),fog,(0,LEN/2-2.4,5.6))
fog2=fog.copy(); fog2.node_tree.nodes['Volume Scatter'].inputs['Density'].default_value=.03; fog2.node_tree.nodes['Volume Scatter'].inputs['Anisotropy'].default_value=.6
add('fog2',box(17.3,HL-1.2,16.6),fog2,(0,HY+HL/2,8.4))
add('court',flat([(-30,0),(70,0),(70,5.2),(-30,5.2)],[],.4),STONE,(15,0,0),(X90,0,X90))
bk=bpy.data.lights.new('bk','SPOT'); bk.energy=230000; bk.color=(1,.70,.38); bk.spot_size=1.1; bk.spot_blend=.3; bk.shadow_soft_size=.05; o=add('bk',bk,None,(1.5,HY+HL+6,14.5)); o.rotation_euler=(Vector((-.3,SY-3,0))-o.location).to_track_quat('-Z','Y').to_euler()
# camera move, t in 0..1
cam=bpy.data.cameras.new('cam'); cam.sensor_width=36; co=add('cam',cam,None); sc.camera=co; cam.dof.use_dof=True; cam.dof.aperture_fstop=2.8
sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
def lerp(a,b,t): return a+(b-a)*t
def pose(t):
    m=.35*t+.65*sm(0,1,t); y=lerp(-3.2,SY-7.4,m); hall=sm(.62,1,t)
    co.location=(lerp(-.55,0,sm(0,.5,t)),y,lerp(1.25,1.95,hall)); tgt=Vector((0,lerp(y+20,SY,hall),lerp(3.5,3.95,hall)))
    co.rotation_euler=(tgt-co.location).to_track_quat('-Z','Y').to_euler(); cam.lens=lerp(24,31,hall)
    cam.dof.focus_distance=lerp(12,SY-y,hall)
    op=sm(.42,.68,t)*math.radians(102)
    for e,sx in hinges: e.rotation_euler=(0,0,-sx*op)
    tilt=math.radians(13)*(1-sm(.66,.98,t))*math.cos(t*9); beam.rotation_euler=(0,-tilt,0)
    for e,s in pans: e.location=(s*B*math.cos(tilt)-.02*math.sin(tilt),SY,5.2+s*B*math.sin(tilt)-.02)
r=sc.render; r.engine='CYCLES'; c=sc.cycles; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.04; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.volume_bounces=0; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False
r.use_persistent_data=True; r.resolution_x=W; r.resolution_y=W*9//16; r.threads_mode='FIXED'; r.threads=4
sc.view_settings.view_transform='AgX'; 
try: sc.view_settings.look='AgX - Medium High Contrast'
except Exception as e: print(e)
sc.view_settings.exposure=.1; r.image_settings.file_format='PNG'
if __name__=='__main__':
    if A[4:]:
        SH={'pan':((1.9,SY-2.6,3.0),(1.35,SY,3.75),50,2.6,1.0),'side':((-2.3,9,1.5),(3.4,17.5,2.5),28,9,.1),'vault':((0,6,1.2),(0,17,7.6),22,9,.1),'hall':((-5.2,HY+1.6,1.4),(1.2,SY+2,5.2),24,9,1.0),'poster':((-1.9,12,1.55),(.9,26,2.5),42,1.6,.1)}
        for k in A[4].split(','):
            a,b,l,d,t=SH[k]; pose(t); co.location=a; co.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler(); cam.lens=l; cam.dof.focus_distance=d; cam.dof.aperture_fstop=1.4 if k in('poster','pan') else 4; r.filepath=f'{OUT}/{k}.png'; bpy.ops.render.render(write_still=True)
        sys.exit()
    for fr in frames:
        p=f'{OUT}/{round(fr*1000):04d}.png'
        if os.path.exists(p): continue
        pose(fr); r.filepath=p; bpy.ops.render.render(write_still=True)
