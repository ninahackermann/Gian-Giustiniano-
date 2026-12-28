"""La valle della planata: rilievo naturale scolpito con erosione ad acqua, poi mesh leggera e mappe (normali, ombre, materiali).
blender --background --python valle.py -- cartella_lavoro"""
import numpy as np, sys, json, time
W=sys.argv[sys.argv.index('--')+1]
P=np.array(json.load(open(W+'/percorso.json')),float)   # s,x,z ogni 12 m
CELL=2.5; X0,Z0=330.,260.; NX,NZ=768,768
rng=np.random.default_rng(7)
xs=X0+np.arange(NX)*CELL; zs=Z0+np.arange(NZ)*CELL; X,Z=np.meshgrid(xs,zs);H_=None
def noise(scale,seed,X=X,Z=Z):
    r=np.random.default_rng(seed); G=r.normal(size=(64,64,2)); G/=np.linalg.norm(G,axis=2,keepdims=True)
    x=X/scale+100.3;y=Z/scale+100.7;i=np.floor(x).astype(int);j=np.floor(y).astype(int);fx=x-i;fy=y-j
    f=lambda t:t*t*t*(t*(t*6-15)+10)
    d=lambda a,b:(G[(j+b)%64,(i+a)%64,0]*(fx-a)+G[(j+b)%64,(i+a)%64,1]*(fy-b))
    u=f(fx);v=f(fy);return 1.5*((d(0,0)*(1-u)+d(1,0)*u)*(1-v)+(d(0,1)*(1-u)+d(1,1)*u)*v)
def fbm(s,seed,o=5,g=.5): return sum(noise(s/2**k,seed+k)*g**k for k in range(o))
def ridged(s,seed,o=5,g=.5):
    a=0;w=1
    for k in range(o): n=(1-np.abs(noise(s/2**k,seed+k)))**2; a=a+n*w*g**k; w=np.clip(n*1.6,0,1)
    return a
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# distanza dal percorso e metro piu' vicino
Q=np.concatenate([[np.interp(np.arange(P[0,0],P[-1,0],4),P[:,0],P[:,k])] for k in range(3)]).T
D=np.full(X.shape,1e9);SS=np.zeros(X.shape);SD=np.zeros(X.shape)
for k in range(len(Q)-1):
    d=(X-Q[k,1])**2+(Z-Q[k,2])**2;m=d<D;D[m]=d[m];SS[m]=Q[k,0]
    tx,tz=Q[k+1,1]-Q[k,1],Q[k+1,2]-Q[k,2];SD[m]=((X-Q[k,1])*tz-(Z-Q[k,2])*tx)[m]
D=np.sqrt(D);side=np.sign(SD);U=D*side
def blur(a,r,n=3):
    for _ in range(n):
        for ax in (0,1):
            p=np.pad(a,[(r+1,r) if k==ax else (0,0) for k in (0,1)],'edge').cumsum(ax);a=(p[2*r+1:]-p[:-2*r-1])/(2*r+1) if ax==0 else (p[:,2*r+1:]-p[:,:-2*r-1])/(2*r+1)
    return a
SV=SS.copy();SS=SS+(blur(SS,14)-SS)*ss(14,60,D);mk=ss(-20,40,blur(U,10))
A,B=1370.,2300.;TOP=62.
# fondovalle, versanti larghi e irregolari, montagne
wx=22*noise(170,31);dd=np.maximum(0,D+wx*ss(25,90,D)+10*noise(60,37)*ss(25,60,D))
mean=.86+.14*mk
r1=ridged(330,3,4);f1=fbm(420,11,4);spur=ridged(190,21,3)
floor=5+3*fbm(80,41,3)
hill=ss(26,190,dd)*(62+26*f1)+ss(120,430,dd)*(70+120*r1*mean)+ss(330,640,dd)*90*(.5+f1)
rel=ss(26,130,dd)*(spur-.7)*30
H=floor+hill*(.8+.2*ss(0,200,dd))+rel
# testata e sbocco: terreno alto, con un dirupo irregolare al posto del taglio
e0=A+9+13*noise(46,51)+7*noise(17,52)*ss(6,18,D);e1=B-14-14*noise(50,53)-6*noise(19,54)*ss(6,18,D)
flat=TOP+1.0*fbm(70,61,3)*ss(12,40,D)+ss(40,190,D)*(26+40*r1)*.9
hi0=1-ss(-6,46,SS-e0);hi1=ss(-52,6,SS-e1)
K=np.clip(hi0+hi1,0,1); H=np.maximum(H*(1-K)+np.maximum(flat,H*ss(60,200,D))*K, np.where(K>.5,0,-99))
# torri di roccia per le correnti d'aria
lanes=[0,-6,6,-3.5,5,-6];tower=[]
# --- erosione: acqua che scorre, scava e deposita (modello a tubi), con frane
def erode(h,it=230,rain=.02):
    N8=[(0,1,1.),(0,-1,1.),(1,0,1.),(-1,0,1.),(1,1,1.414),(1,-1,1.414),(-1,1,1.414),(-1,-1,1.414)]
    sh=lambda a,n:np.roll(a,(-n[0],-n[1]),(0,1)); bk=lambda a,n:np.roll(a,(n[0],n[1]),(0,1))
    h=h.astype(np.float32);w=np.zeros_like(h);s=np.zeros_like(h);Qm=np.zeros_like(h)
    for t in range(it):
        w+=rain*rngmap;T=h+w;d=[np.maximum(0,T-sh(T,n))/n[2] for n in N8];tot=sum(d)+1e-6
        mv=np.minimum(w*.75,tot*.5);Qm=Qm*.9+mv*.1
        sl=np.max([np.maximum(0,h-sh(h,n))/(n[2]*CELL) for n in N8],0)
        C=1.1*np.minimum(sl,1.2)*np.sqrt(Qm);e=np.clip((C-s)*.12,-.05,.045);e=np.minimum(e,sl*CELL*.12);h=h-e;s=np.maximum(0,s+e)
        fr=mv/np.maximum(w,1e-6);wo=[mv*q/tot for q in d];so=[s*fr*q/tot for q in d]
        w=(w-mv+sum(bk(q,n) for q,n in zip(wo,N8)))*.985;s=s-s*fr+sum(bk(q,n) for q,n in zip(so,N8))
        if t%4==0:
            m=[np.clip((h-sh(h,n))-TAL*CELL*n[2],0,None)*.06 for n in N8];h=h-sum(m)+sum(bk(q,n) for q,n in zip(m,N8))
    return h,s,Qm
TAL=1.05+.45*ss(-.2,.5,noise(120,88))
IX,IZ=np.meshgrid(np.arange(NX),np.arange(NZ));rngmap=1+.6*noise(40,77)
t0=time.time();H0=H.copy();H,sed,wat=erode(H);print('RISULTATO erosione',round(time.time()-t0),'s delta',round(float((H-H0).min()),1),round(float((H-H0).max()),1),flush=True)
# il campo di partenza e quello di arrivo restano piani dove passa il kart
nearA=ss(1378,1366,SS);nearB=ss(B-6,B+4,SS);M=np.clip(nearA+nearB,0,1)
fl=(ss(34,15,D))*M; fl=np.where(SS>2500,ss(30,14,D),fl); H=H*(1-fl)+(TOP-.12)*fl
big=(np.hypot(X-Q[np.argmin(abs(Q[:,0]-2385)),1],Z-Q[np.argmin(abs(Q[:,0]-2385)),2]));k=ss(62,40,big);H=H*(1-k)+(TOP-.12)*k
# sotto il volo il terreno resta basso
lim=np.where((SS>1425)&(SS<2235),44+0*D,1e9);n=ss(40,22,D);H=np.where((SS>1425)&(SS<2235)&(D<40),np.minimum(H,H*(1-n)+np.minimum(H,30)*n),H)
# letto del fiume
mean_u=11*np.sin(SS/75.)+6*np.sin(SS/31.+1);riv=np.abs(U-mean_u)
inr=ss(1405,1440,SS)*ss(2262,2235,SS);bed=ss(20,7,riv)*inr;H=H*(1-bed)+np.minimum(H,2.2+0*H)*bed
np.savez(W+'/valle.npz',H=H,D=D,SS=SS,U=U,riv=riv,inr=inr,sed=sed,meta=np.array([X0,Z0,CELL]))
c=lambda s,u:0
for s in (1330,1370,1385,1400,1430,1500,1700,1900,2100,2230,2260,2290,2320,2385):
    i=np.argmin(abs(Q[:,0]-s));t=Q[i+1,1:]-Q[i,1:];t/=np.linalg.norm(t);row=[]
    for u in (-200,-120,-70,-40,-20,0,20,40,70,120,200):
        x=Q[i,1]+t[1]*u;z=Q[i,2]-t[0]*u;row.append(round(float(H[int(round((z-Z0)/CELL)),int(round((x-X0)/CELL))])))
    print('RISULTATO s',s,row)
# anteprima ombreggiata
gx,gz=np.gradient(H,CELL)[1],np.gradient(H,CELL)[0];N=np.stack([-gx,np.ones_like(H),-gz],2);N/=np.linalg.norm(N,axis=2,keepdims=True);L=np.array([.6,.6,-.5]);L/=np.linalg.norm(L)
sh=np.clip((N@L),0,1);img=np.ones((NZ,NX,4),np.float32);base=np.where((N[...,1]<.74)[...,None],[.5,.46,.42],[.33,.42,.22]);img[...,:3]=base*(.25+1.1*sh[...,None]);img[D<4,:3]=[1,.2,.1]
import bpy
im=bpy.data.images.new('a',NX,NZ);im.pixels.foreach_set(img[::-1].ravel());im.filepath_raw=W+'/anteprima.png';im.file_format='PNG';im.save()
