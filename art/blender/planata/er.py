def erode(h,it=330,rain=.02):
    N8=[(0,1,1.),(0,-1,1.),(1,0,1.),(-1,0,1.),(1,1,1.414),(1,-1,1.414),(-1,1,1.414),(-1,-1,1.414)]
    sh=lambda a,n:np.roll(a,(-n[0],-n[1]),(0,1)); bk=lambda a,n:np.roll(a,(n[0],n[1]),(0,1))
    w=np.zeros_like(h);s=np.zeros_like(h);Qm=np.zeros_like(h)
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
