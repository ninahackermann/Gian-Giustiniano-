"""Superfici ripetibili per la planata, modellate e fotografate dall'alto in Blender: roccia, prato, terra con sassi.
blender --background --python suoli.py -- cartella nome lato_px"""
import bpy, sys, math, numpy as np
from mathutils import Vector, Matrix
W,NOME,PX=sys.argv[sys.argv.index('--')+1:][:3];PX=int(PX);T=4.0;r=np.random.default_rng({'roccia':3,'prato':5,'terra':8}[NOME])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
def pn(n,k,seed):      # rumore periodico a k celle
    q=np.random.default_rng(seed);G=q.normal(size=(k,k,2));G/=np.linalg.norm(G,axis=2,keepdims=True);u=np.arange(n)/n*k;x,y=np.meshgrid(u,u);i=x.astype(int);j=y.astype(int);a=x-i;b=y-j;f=lambda t:t*t*t*(t*(t*6-15)+10)
    d=lambda p,o:G[(j+o)%k,(i+p)%k,0]*(a-p)+G[(j+o)%k,(i+p)%k,1]*(b-o);u,v=f(a),f(b);return 1.5*((d(0,0)*(1-u)+d(1,0)*u)*(1-v)+(d(0,1)*(1-u)+d(1,1)*u)*v)
def fb(n,k,seed,o=6,g=.5,rid=False): return sum((((1-abs(pn(n,k*2**i,seed+i)))**2 if rid else pn(n,k*2**i,seed+i))*g**i) for i in range(o))
def warp(a,dx,dy):
    n=len(a);j,i=np.mgrid[:n,:n];return a[(j+(dy*n).astype(int))%n,(i+(dx*n).astype(int))%n]
def lin(h): return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in (1,3,5))
def ground(H,col,rough=.95):
    n=len(H);v=[(i/n*T-T/2,j/n*T-T/2) for j in range(n+1) for i in range(n+1)];h=H[np.ix_(np.arange(n+1)%n,np.arange(n+1)%n)].ravel();c=col[np.ix_(np.arange(n+1)%n,np.arange(n+1)%n)].reshape(-1,3)
    me=bpy.data.meshes.new('g');co=np.column_stack([np.array(v),h]);ix=np.arange((n+1)**2).reshape(n+1,n+1);f=np.stack([ix[:-1,:-1],ix[:-1,1:],ix[1:,1:],ix[1:,:-1]],-1).reshape(-1,4)
    me.vertices.add(len(co));me.vertices.foreach_set('co',co.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,4));me.update();me.shade_smooth()
    a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.column_stack([c,np.ones(len(c))]).ravel());m=mat('g',rough,True);me.materials.append(m)
    for i in (-1,0,1):
        for j in (-1,0,1): o=bpy.data.objects.new('g',me);o.location=(i*T,j*T,0);C.objects.link(o)
def mat(n,rough,vc,col=None):
    m=bpy.data.materials.new(n);m.use_nodes=True;p=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED');p.inputs['Roughness'].default_value=rough;p.inputs['Specular IOR Level'].default_value=.25
    if vc: a=m.node_tree.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';m.node_tree.links.new(a.outputs[0],p.inputs[0])
    else: p.inputs[0].default_value=(*col,1)
    return m
def scatter(protos,n,zf,sc,tilt):
    for k in range(n):
        x,y=r.uniform(-T/2,T/2,2);o0=protos[r.integers(len(protos))];s=r.uniform(*sc);R=Matrix.Rotation(r.uniform(0,6.28),4,'Z')@Matrix.Rotation(r.normal()*tilt,4,'X')
        for i in (-1,0,1):
            for j in (-1,0,1):
                X,Y=x+i*T,y+j*T
                if abs(X)>T/2+.35 or abs(Y)>T/2+.35: continue
                o=bpy.data.objects.new('s',o0);o.matrix_world=Matrix.Translation((X,Y,zf(x,y)))@R@Matrix.Diagonal((s,s,s,1));C.objects.link(o)
N=640
if NOME=='roccia':
    dx,dy=.03*fb(N,3,1,3),.03*fb(N,3,9,3);a=fb(N,3,20,7,.52,True);b=fb(N,2,40,5);strat=np.sin((np.mgrid[:N,:N][0]/N*7+1.1*warp(b,dx,dy)*.5)*2*math.pi)
    q=np.random.default_rng(77);pt=q.uniform(0,1,(46,2));gy,gx=np.mgrid[:N,:N]/N;gx=gx+dx*1.6;gy=gy+dy*1.6;f1=np.full((N,N),9.);f2=f1.copy();idn=np.zeros((N,N));tl=q.normal(size=(46,3))
    for k,(px,py) in enumerate(pt):      # blocchi di roccia spaccata: piani inclinati con fessure sottili
        ex=(gx-px+.5)%1-.5;ey=((gy-py+.5)%1-.5)*1.7;dd=np.hypot(ex,ey);m=dd<f1;f2=np.where(m,f1,np.minimum(f2,dd));pl=tl[k,0]*ex*.9+tl[k,1]*ey*.7+tl[k,2]*.035;idn=np.where(m,pl,idn);f1=np.where(m,dd,f1)
    cr=np.exp(-((f2-f1)/.010)**2);H=.16*warp(a,dx,dy)+.10*b+.035*np.sign(strat)*np.abs(strat)**.4+idn*.9-.05*cr
    t=np.clip(.5+.5*fb(N,3,70,5),0,1)[...,None];k=(H-H.min())/(H.max()-H.min());col=np.array(lin('#7d746a'))*(1-t)+np.array(lin('#a39a8c'))*t;og=np.clip(fb(N,4,90,4)*1.6-.35,0,1)[...,None];col=col*(1-og*.45)+np.array(lin('#8a6a48'))*og*.45
    li=(np.clip(fb(N,9,95,3)*2.2-.9,0,1)*(k>.55))[...,None];col=col*(1-li*.5)+np.array(lin('#8f9a6a'))*li*.5;col=col*(.55+.55*k[...,None]);ground(H,col)
elif NOME=='prato':
    H=.05*fb(N,3,4,4);t=np.clip(.5+.6*fb(N,3,14,4),0,1)[...,None];ground(H,np.array(lin('#3c3a20'))*(1-t)+np.array(lin('#4d4526'))*t)
    pal=['#4d6a26','#5d7a2e','#6d8636','#7f8c40','#94924e','#456022'];P=[]
    for c in pal:
        for q in range(4):
            vs=[];fs=[]
            for b in range(16):
                a=r.uniform(0,6.28);L=r.uniform(.07,.17);w=r.uniform(.0035,.007);bx,by=r.normal(size=2)*.045;d=Vector((math.cos(a),math.sin(a),0));p=Vector((-d.y,d.x,0));o=len(vs)
                for i in range(5): u=i/4;z=L*(u-.32*u*u);cc=Vector((bx,by,z))+d*L*.75*u*u;ww=w*(1-u**1.6)+.0004;vs+=[cc-p*ww,cc+p*ww]
                fs+=[(o+2*i,o+2*i+1,o+2*i+3,o+2*i+2) for i in range(4)]
            me=bpy.data.meshes.new('b');me.from_pydata(vs,[],fs);me.shade_smooth();v=np.array(lin(c))*r.uniform(.8,1.2);me.materials.append(mat('b',.6,False,v));P.append(me)
    scatter(P,6500,lambda x,y:float(H[int((y/T+.5)*N)%N,int((x/T+.5)*N)%N])-.005,(.7,1.25),.12)
    F=[]
    for c in ('#f4f1e4','#e9d25a','#c9a7d8'): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=.011);o=bpy.context.object;me=o.data;me.materials.append(mat('f',.7,False,lin(c)));C.objects.unlink(o) if o.name in C.objects else None;F.append(me)
    scatter(F,90,lambda x,y:.12,(.7,1.2),.1)
else:
    H=.05*fb(N,3,4,6)+.012*fb(N,24,6,3);t=np.clip(.5+.7*fb(N,3,14,5),0,1)[...,None];ground(H,np.array(lin('#7a5d3e'))*(1-t)+np.array(lin('#a08259'))*t);P=[]
    for c in ('#8d8272','#a59a88','#6f665a','#94765a','#b5aa98'):
        for q in range(3):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1);o=bpy.context.object;me=o.data;ax=r.uniform(.6,1.1,3)*[1,1,.6];pl=[(Vector(r.normal(size=3)).normalized(),r.uniform(.62,.85)) for _ in range(9)]
            for v in me.vertices:
                for n,d in pl:
                    e=v.co.dot(n)-d
                    if e>0: v.co-=n*e*.85
                v.co=Vector((v.co.x*ax[0],v.co.y*ax[1],v.co.z*ax[2]))
            me.shade_smooth();me.materials.append(mat('p',.85,False,lin(c)));bpy.data.objects.remove(o);P.append(me)
    zf=lambda x,y:float(H[int((y/T+.5)*N)%N,int((x/T+.5)*N)%N]);scatter(P,2600,zf,(.006,.02),.3);scatter(P,320,zf,(.02,.05),.3);scatter(P,26,zf,(.05,.1),.25)
cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=T;o=bpy.data.objects.new('c',cam);o.location=(0,0,6);C.objects.link(o);S.camera=o
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;next(n for n in w.node_tree.nodes if n.type=='BACKGROUND').inputs[0].default_value=(1,1,1,1)
S.render.engine='CYCLES';S.cycles.samples=40;S.cycles.use_denoising=True;S.cycles.max_bounces=3;S.render.resolution_x=S.render.resolution_y=PX;S.view_settings.view_transform='Standard';S.render.threads_mode='FIXED';S.render.threads=5
S.view_layers[0].use_pass_normal=True;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=88;S.render.filepath=W+'/'+NOME+'.jpg';bpy.ops.render.render(write_still=True)
# seconda foto: le normali (stesso inquadramento), con un materiale che mostra l'orientamento
m=bpy.data.materials.new('N');m.use_nodes=True;t=m.node_tree;t.nodes.clear();g=t.nodes.new('ShaderNodeNewGeometry');a=t.nodes.new('ShaderNodeVectorMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=(.5,.5,.5);a.inputs[2].default_value=(.5,.5,.5);e=t.nodes.new('ShaderNodeEmission');ou=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(g.outputs['Normal'],a.inputs[0]);t.links.new(a.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],ou.inputs[0])
S.view_layers[0].material_override=m;S.view_settings.view_transform='Raw';S.cycles.samples=12;S.render.filepath=W+'/'+NOME+'_n.jpg';bpy.ops.render.render(write_still=True);print('RISULTATO',NOME,'fatto',flush=True)
