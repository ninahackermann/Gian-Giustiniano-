"""Dalla valle scolpita ai file del gioco: mesh alleggerita in Blender, mappa di normali+ombra, mappa dei materiali, alberi, massi, montagne lontane."""
import bpy, numpy as np, sys, json, base64, os
W=sys.argv[sys.argv.index('--')+1];TRI=int(sys.argv[sys.argv.index('--')+2])
F=np.load(W+'/valle.npz');H=F['H'].astype(float);D=F['D'];SS=F['SS'];U=F['U'];riv=F['riv'];inr=F['inr'];X0,Z0,C=F['meta'];N=len(H);L=(N-1)*C
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));r=np.random.default_rng(4)
def up(a,M): # ingrandimento morbido
    q=np.linspace(0,N-1,M);i=np.minimum(q.astype(int),N-2);f=q-i;f=f
    b=a[i]*(1-f)[:,None]+a[i+1]*f[:,None];return b[:,i]*(1-f)+b[:,i+1]*f
def nz(M,cells,seed):
    g=np.random.default_rng(seed).normal(size=(cells+3,cells+3));q=np.linspace(0,cells,M);i=np.minimum(q.astype(int),cells-1);f=q-i;f=f*f*(3-2*f);b=g[i]*(1-f)[:,None]+g[i+1]*f[:,None];return b[:,i]*(1-f)+b[:,i+1]*f
def box(a,r_):
    for ax in (0,1):
        p=np.pad(a,[(r_+1,r_) if k==ax else (0,0) for k in (0,1)],'edge').cumsum(ax);a=(p[2*r_+1:]-p[:-2*r_-1])/(2*r_+1) if ax==0 else (p[:,2*r_+1:]-p[:,:-2*r_-1])/(2*r_+1)
    return a
M=2048;h=up(H,M);c=L/(M-1);d=up(D,M);sm=up(np.where(D<60,SS,0),M);u=np.abs(up(U,M))
gz,gx=np.gradient(h,c);sl0=np.hypot(gx,gz);rough=ss(.55,1.1,sl0)
fine=sum(nz(M,k,k)*a for k,a in ((190,1.1),(380,.6),(760,.32)))*(.12+.95*rough)*ss(8,26,d);h2=h+fine
gz,gx=np.gradient(h2,c);n=np.stack([-gx,np.ones_like(h),-gz],2);n/=np.linalg.norm(n,axis=2,keepdims=True)
ao=np.ones_like(h)
for k,w in ((3,.05),(9,.022),(28,.010),(70,.005)): ao-=np.clip((box(h2,k)-h2)*w,-.10,.32)
ao=np.clip(ao,.25,1)
rock=ss(.66,1.02,sl0+.16*nz(M,150,5)+.12*nz(M,420,6)+.0008*(h-60));sm_=up(SS,M);ok=(sm_<1378)|(sm_>2296)
tr=4.3+1.0*nz(M,260,8);dirt=ss(tr+2.2,tr-.6,d)*np.where(ok,1,0)*np.where(sm_>2372,0,1);edge=ss(1350,1372,sm_)*ss(1396,1376,sm_)+ss(2276,2294,sm_)*ss(2316,2300,sm_);dirt=np.maximum(dirt,edge*ss(20,6,d)*.75)
scree=ss(.42,.6,sl0+.14*nz(M,120,9))*(1-rock)*.75;rv=up(riv,M);bank=ss(19,9,rv)*up(inr,M);dirt=np.clip(np.maximum(np.maximum(dirt,scree*ss(.1,.7,nz(M,60,10)+.4)),bank),0,1)*(1-rock*.8)
forest=np.clip(ss(-.25,.45,up(np.zeros((N,N)),M)+nz(M,26,12)*.6+.2)*ss(24,50,d)*(1-rock)*(1-dirt),0,1)
def jpg(a,f,q=90):
    im=bpy.data.images.new(f,M,M);b=np.ones((M,M,4),np.float32);b[...,:3]=a;im.colorspace_settings.name='Non-Color';im.pixels.foreach_set(b.ravel());im.file_format='JPEG';im.filepath_raw=W+'/'+f;im.save(quality=q);print('RISULTATO',f,os.path.getsize(W+'/'+f)//1024,'KB',flush=True)
jpg(np.stack([n[...,0]*.5+.5,n[...,2]*.5+.5,ao],2),'m_normali.jpg',86);jpg(np.stack([rock,dirt,forest],2),'m_materiali.jpg',84)
# mesh
bpy.ops.wm.read_factory_settings(use_empty=True);col=bpy.context.scene.collection
def mk(nm,co,f):
    me=bpy.data.meshes.new(nm);me.vertices.add(len(co));me.vertices.foreach_set('co',co.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel().astype(np.int32));me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,f.shape[1]));me.update();o=bpy.data.objects.new(nm,me);col.objects.link(o);return o
j,i=np.mgrid[:N,:N];co=np.column_stack([(X0+i*C).ravel(),-(Z0+j*C).ravel(),H.ravel()]);ix=np.arange(N*N).reshape(N,N);f=np.stack([ix[:-1,:-1],ix[1:,:-1],ix[1:,1:],ix[:-1,1:]],-1).reshape(-1,4);o=mk('valle',co,f)
bj=np.minimum(np.minimum(j,N-1-j),np.minimum(i,N-1-i));w=np.where(bj<3,1,np.clip(1-ss(60,420,D)*.80,.2,1)).ravel();g=o.vertex_groups.new(name='vicino')
for lv in range(1,21):
    q=np.nonzero(np.round(w*20)==lv)[0]
    if len(q): g.add(q.tolist(),lv/20,'REPLACE')
m=o.modifiers.new('d','DECIMATE');m.ratio=TRI/(2*(N-1)**2);m.vertex_group='vicino';m.invert_vertex_group=True;m.vertex_group_factor=1.2
me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));me.calc_loop_triangles();V=np.empty(len(me.vertices)*3);me.vertices.foreach_get('co',V);V=V.reshape(-1,3);T=np.empty(len(me.loop_triangles)*3,int);me.loop_triangles.foreach_get('vertices',T);o.modifiers.clear();o.data=me
print('RISULTATO valle triangoli',len(T)//3,'vertici',len(V),flush=True);V=np.column_stack([V[:,0],V[:,2],-V[:,1]])
from mathutils.bvhtree import BVHTree
bv=BVHTree.FromPolygons(V.tolist(),T.reshape(-1,3).tolist())
def suolo(x,z): q=bv.ray_cast((x,3000,z),(0,-1,0))[0];return q.y if q else None
print('RISULTATO estensione',V.min(0).round(),V.max(0).round(),'attesa',X0,Z0,X0+L,Z0+L,flush=True)
# montagne lontane
cx,cz=X0+L/2,Z0+L/2;A,R=300,44;a=np.arange(A)/A*2*np.pi;hs=L/2-7;ks=hs/np.maximum(np.abs(np.cos(a)),np.abs(np.sin(a)));tr_=np.linspace(0,1,R)**1.25
rr=ks[None,:]*(3700/ks[None,:])**tr_[:,None];aa=np.broadcast_to(a,(R,A));RR=rr;OUT=RR-ks[None,:]
def rn(k,seed,p=1.):
    q=np.random.default_rng(seed).normal(size=(24,k));x=aa/(2*np.pi)*k;y=np.log(RR/700)*6*p;i=x.astype(int);jj=np.minimum(y.astype(int),22);fx=x-i;fy=np.clip(y-jj,0,1);fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);return (q[jj,i%k]*(1-fx)+q[jj,(i+1)%k]*fx)*(1-fy)+(q[jj+1,i%k]*(1-fx)+q[jj+1,(i+1)%k]*fx)*fy
rg=lambda k,s,p=1.:1-np.abs(rn(k,s,p))
def bordo(x,z):
    u=np.clip((x-X0)/C,0,N-1.001);v=np.clip((z-Z0)/C,0,N-1.001);i=u.astype(int);j=v.astype(int);f=u-i;g=v-j
    return (H[j,i]*(1-f)+H[j,i+1]*f)*(1-g)+(H[j+1,i]*(1-f)+H[j+1,i+1]*f)*g
yb=bordo(cx+np.cos(a)*ks,cz+np.sin(a)*ks);ym=sum(np.roll(yb,q)*(9-abs(q)) for q in range(-8,9))/81
picchi=(95+300*np.clip(rg(11,1),0,1)**1.5+170*np.clip(rg(23,2,2),0,1)**1.4+70*np.clip(rg(47,3,2.6),0,1))*(.75+.4*ss(500,1600,OUT))
base=yb+(ym-yb)*ss(0,160,OUT);Y=base*(1-.75*ss(200,1300,OUT))+ss(10,620,OUT)*picchi+16*rn(90,4,3)*ss(20,200,OUT);Y[0]-=1.2
Y[-1]=-20;MV=np.column_stack([(cx+np.cos(aa)*RR).ravel(),Y.ravel(),(cz+np.sin(aa)*RR).ravel()]);ii=np.arange(A*R).reshape(R,A);p,q=ii[:-1],ii[1:];MT=np.stack([p,np.roll(p,-1,1),q,q,np.roll(p,-1,1),np.roll(q,-1,1)],-1).reshape(-1)
# alberi e massi
hh=lambda x,z:float(H[int((z-Z0)/C),int((x-X0)/C)]);gz,gx=np.gradient(H,C);S_=np.hypot(gx,gz);clump=nz(N,30,21)*.6+nz(N,70,22)*.4;TR=[]
while len(TR)<8200:
    x,z=r.uniform(X0+8,X0+L-8),r.uniform(Z0+8,Z0+L-8);jj,i=int((z-Z0)/C),int((x-X0)/C);dd=D[jj,i];pr=ss(1.0,.62,S_[jj,i])*ss(-.15,.30,clump[jj,i])*(1 if dd<230 else .55 if dd<420 else .2)*(ss(19,32,dd))*(ss(17,24,riv[jj,i]) if inr[jj,i]>.1 else 1)
    if (SS[jj,i]>2300 and dd<48) or (SS[jj,i]>1405 and SS[jj,i]<2262 and dd<30): pr*=.06 if SS[jj,i]<2300 and dd>21 else 0
    if r.random()<pr: y=H[jj,i];con=r.random()<ss(12,70,y)*.75+.18;TR.append((x,y-.25,z,r.uniform(.75,1.35),r.uniform(0,6.28),0 if con else 1,dd))
TR=[(x,suolo(x,z)-.25)+tuple(q) for x,_,z,*q in TR for q in [(z,*q)] if suolo(x,z) is not None];TR=np.array(TR);RK=[]
while len(RK)<520:
    x,z=r.uniform(X0+300,X0+L-300),r.uniform(Z0+200,Z0+L-300);jj,i=int((z-Z0)/C),int((x-X0)/C);dd=D[jj,i];near=inr[jj,i]>.5 and 5<riv[jj,i]<20
    pr=(.9 if near else 0)+.10*ss(.35,.7,S_[jj,i])*(dd<200)+.015*(dd<160)
    if dd<22 and not near: pr=0
    if r.random()<pr: k=r.uniform(.5,1.5)*(r.random()<.12 and 2.6 or 1);RK.append((x,H[jj,i]-.25*k,z,k,r.uniform(0,6.28),r.integers(3)))
RK=[(x,suolo(x,z)-.25*k,z,k,q,m_) for x,_,z,k,q,m_ in RK if suolo(x,z) is not None];RK=np.array(RK)
b64=lambda a:base64.b64encode(a.tobytes()).decode()
def pack(V,T):
    mn,mx=V.min(0),V.max(0);wide=len(V)>65535;return dict(min=mn.round(3).tolist(),max=mx.round(3).tolist(),nv=len(V),p=b64(np.round((V-mn)/(mx-mn)*65535).astype('<u2')),i=b64(T.astype('<u4' if wide else '<u2')),w=int(wide))
K=384;q=np.round(np.linspace(0,N-1,K)).astype(int);hq=H[np.ix_(q,q)];lo,hi=hq.min(),hq.max()
im=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open(W+'/'+f,'rb').read()).decode()
quant=lambda A,cs:np.round(np.column_stack(cs)*1).astype('<i2')
tq=np.column_stack([TR[:,0]*10,TR[:,1]*50,TR[:,2]*10,TR[:,3]*1000,TR[:,4]*1000,TR[:,5]]).round().astype('<i2');rq=np.column_stack([RK[:,0]*10,RK[:,1]*50,RK[:,2]*10,RK[:,3]*1000,RK[:,4]*1000,RK[:,5]]).round().astype('<i2')
O=dict(x0=X0,z0=Z0,lato=L,terra=pack(V,T),monti=pack(MV,MT),h=dict(n=K,lo=float(lo),hi=float(hi),d=b64(np.round((hq-lo)/(hi-lo)*65535).astype('<u2'))),alberi=b64(tq),massi=b64(rq))
os.makedirs(W+'/js',exist_ok=True)
def wr(n,o): p=W+'/js/'+n+'.js';open(p,'w',encoding='utf-8',newline='\n').write('// generato in Blender (blend/script/planata): non modificare a mano\nexport default '+json.dumps(o,separators=(',',':'))+';\n');print('RISULTATO',n,os.path.getsize(p)//1024,'KB',flush=True)
wr('valle',O);wr('valle_mappe',dict(normali=im('m_normali.jpg'),materiali=im('m_materiali.jpg')))
if os.path.exists(W+'/prato_n.jpg'): wr('valle_suoli',{k:im(k+'.jpg') for k in ('roccia','roccia_n','prato','prato_n','terra','terra_n')})
o.data.shade_smooth();mm=mk('montagne',np.column_stack([MV[:,0],-MV[:,2],MV[:,1]]),MT.reshape(-1,3));bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=W+'/planata.blend',compress=True)
