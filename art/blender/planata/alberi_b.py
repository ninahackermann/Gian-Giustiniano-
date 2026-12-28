"""Alberi per la valle: abete e latifoglia. Un rametto vero fotografato in Blender diventa la foglia trasparente; la chioma e' fatta di rami disposti a palchi."""
import bpy, sys, math, numpy as np, json, base64, os
from mathutils import Vector, Matrix
W=sys.argv[sys.argv.index('--')+1];r=np.random.default_rng(6)
def lin(h): return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in (1,3,5))
def foto(nome,build,w,h):
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
    def M(n,c,tr=.0):
        m=bpy.data.materials.new(n);m.use_nodes=True;p=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED');p.inputs[0].default_value=(*c,1);p.inputs['Roughness'].default_value=.7;return m
    build(C,M);cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=max(w,h)/512;o=bpy.data.objects.new('c',cam);o.location=(0,0,5);C.objects.link(o);S.camera=o
    wd=bpy.data.worlds.new('w');S.world=wd;wd.use_nodes=True;next(n for n in wd.node_tree.nodes if n.type=='BACKGROUND').inputs[0].default_value=(1,1,1,1)
    S.render.engine='CYCLES';S.cycles.samples=32;S.cycles.use_denoising=False;S.render.film_transparent=True;S.render.resolution_x=w;S.render.resolution_y=h;S.view_settings.view_transform='Standard';S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.filepath=W+'/'+nome+'.png';bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(W+'/'+nome+'.png');a=np.array(im.pixels[:]).reshape(h,w,4);rgb=a[...,:3];al=a[...,3:];mean=(rgb*al).sum((0,1))/al.sum()
    for _ in range(12): # il colore si allarga oltre i bordi: niente aloni chiari
        n=sum(np.roll(rgb*(al>.02),s,x) for s,x in ((1,0),(-1,0),(1,1),(-1,1)));k=sum(np.roll((al>.02)*1.,s,x) for s,x in ((1,0),(-1,0),(1,1),(-1,1)));f=(al<=.02)&(k>0);rgb=np.where(f,n/np.maximum(k,1),rgb);al=np.where(f,.021,al)
    rgb=np.where(al<=.02,mean,rgb);A=a[...,3:];a[...,:3]=rgb;im2=bpy.data.images.new('q',w,h,alpha=True);im2.alpha_mode='CHANNEL_PACKED';im2.pixels.foreach_set(np.concatenate([rgb,A],2).astype(np.float32).ravel());im2.file_format='PNG';im2.filepath_raw=W+'/'+nome+'.png';im2.save();print('RISULTATO',nome,os.path.getsize(W+'/'+nome+'.png')//1024,'KB',flush=True)
def curva(vs,fs,a,b,w0,w1,up=Vector((0,0,1))):
    d=(b-a).normalized();p=d.cross(up).normalized();o=len(vs);vs+=[a-p*w0,a+p*w0,b+p*w1,b-p*w1];fs.append((o,o+1,o+2,o+3))
def abete(C,M):
    V={k:([],[]) for k in range(5)};wood=([],[])
    def ramo(a,ang,L,dep):
        d=Vector((math.cos(ang),math.sin(ang),0));b=a+d*L;curva(*wood,a,b,.008*L+.003,.002)
        n=int(L*190)
        for i in range(n):
            t=i/n;q=a+d*L*t+Vector((0,0,r.uniform(-.01,.03)));s=1 if i%2 else -1;aa=ang+s*(1.0-.25*t+r.normal()*.13);l=.055*(1-.35*t)*r.uniform(.75,1.15);curva(*V[r.integers(5)],q,q+Vector((math.cos(aa)*l,math.sin(aa)*l,r.uniform(-.01,.02))),.0036,.0012)
        if dep:
            for i in range(9):
                t=.12+.8*i/9
                for s in (-1,1): ramo(a+d*L*t,ang+s*(.85+r.normal()*.07),L*(.42*(1-t)+.10)*r.uniform(.85,1.1),dep-1)
    ramo(Vector((0,-.98,0)),math.pi/2,1.92,1)
    for k,c in enumerate(('#2c4a2a','#355632','#3f6337','#27432b','#4c6f3e')):
        me=bpy.data.meshes.new('n');me.from_pydata(*(V[k][0],[],V[k][1]));me.materials.append(M('n%d'%k,lin(c)));C.objects.link(bpy.data.objects.new('n',me))
    me=bpy.data.meshes.new('w');me.from_pydata(wood[0],[],wood[1]);me.materials.append(M('w',lin('#5a4632')));C.objects.link(bpy.data.objects.new('w',me))
def foglie(C,M):
    V={k:([],[]) for k in range(6)};wood=([],[])
    for i in range(16):
        a=i/16*6.28+r.normal()*.15;L=r.uniform(.55,.86);p=Vector((0,0,0));e=Vector((math.cos(a)*L,math.sin(a)*L,0));curva(*wood,p,e,.012,.004)
        for k in range(34):
            t=r.uniform(.2,1.05);q=p.lerp(e,t)+Vector((r.normal()*.055,r.normal()*.055,r.uniform(0,.12)));an=a+r.normal()*.9;l=r.uniform(.07,.12);d=Vector((math.cos(an),math.sin(an),r.normal()*.25));s=Vector((-d.y,d.x,r.normal()*.4)).normalized();vs,fs=V[r.integers(6)];o=len(vs)
            vs+=[q,q+d*l*.35+s*l*.3,q+d*l*.75+s*l*.2,q+d*l,q+d*l*.75-s*l*.2,q+d*l*.35-s*l*.3];fs.append(tuple(range(o,o+6)))
    for k,c in enumerate(('#4a6b2a','#5b7d33','#6f8f3f','#3f5e28','#83994a','#557536')):
        me=bpy.data.meshes.new('n');me.from_pydata(V[k][0],[],V[k][1]);me.materials.append(M('n%d'%k,lin(c)));C.objects.link(bpy.data.objects.new('n',me))
    me=bpy.data.meshes.new('w');me.from_pydata(wood[0],[],wood[1]);me.materials.append(M('w',lin('#5a4a38')));C.objects.link(bpy.data.objects.new('w',me))
foto('ramo_abete',abete,512,1024) if 0 else foto('ramo_abete',abete,512,1024);foto('ramo_foglie',foglie,512,512)
# massi: palla tagliata e consumata
def masso(seed):
    q=np.random.default_rng(seed);bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=1);o=bpy.context.object;pl=[(Vector(q.normal(size=3)).normalized(),q.uniform(.5,.86)) for _ in range(15)];ax=q.uniform(.75,1.25,3)
    for v in o.data.vertices:
        for n,d in pl:
            e=v.co.dot(n)-d
            if e>0: v.co-=n*e*.92
        v.co=Vector((v.co.x*ax[0],v.co.y*ax[1],v.co.z*ax[2]*.85))
    from mathutils import noise
    for v in o.data.vertices: v.co+=v.co.normalized()*(.07*noise.fractal(v.co*2.2+Vector((seed,0,0)),.8,2.,4))
    m=o.modifiers.new('d','DECIMATE');m.ratio=.022;me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));me.calc_loop_triangles();P=np.array([tuple(v.co) for v in me.vertices])[:,[0,2,1]]*[1,1,-1];return dict(p=P.round(3).ravel().tolist(),i=[i for t in me.loop_triangles for i in t.vertices])
im=lambda f:'data:image/png;base64,'+base64.b64encode(open(W+'/'+f,'rb').read()).decode();os.makedirs(W+'/js',exist_ok=True)
O=dict(abete=im('ramo_abete.png'),foglie=im('ramo_foglie.png'),massi=[masso(k) for k in (1,2,3)]);p=W+'/js/valle_alberi.js';open(p,'w',newline='\n').write('// generato in Blender (blend/script/planata): non modificare a mano\nexport default '+json.dumps(O,separators=(',',':'))+';\n');print('RISULTATO valle_alberi',os.path.getsize(p)//1024,'KB')
