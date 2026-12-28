"""Guglie di roccia per le correnti d'aria: strati, spigoli consumati, base larga di detriti."""
import bpy, sys, json, numpy as np
from mathutils import Vector, noise
W=sys.argv[sys.argv.index('--')+1];O=[]
for sd in (1,2,3):
    bpy.ops.wm.read_factory_settings(use_empty=True);n,m=110,150;V=[];F=[];q=np.random.default_rng(sd);lean=q.normal(size=2)*2.2
    for j in range(m+1):
        t=j/m;y=-14+66*t;k=max(0,y/52);R=5.2+9.5*(1-k)**2.2+(8*(1-t*5)**2 if t<.2 else 0);led=.55*np.tanh(3*np.sin(y*.55+sd))+.35*np.tanh(4*np.sin(y*1.37+2*sd))
        cap=min(1,((1-t)/.05))**.5 if t>.95 else 1
        for i in range(n):
            a=i/n*6.2832;c,s=np.cos(a),np.sin(a);p=Vector((c*1.7,y*.055,s*1.7+sd*9));g=noise.fractal(p,.9,2.1,5)*2.6;r=abs(noise.noise(Vector((c*2.6+sd,y*.02,s*2.6))))*3.2
            rr=max(.02,(R+g-r+led*(.7+.5*noise.noise(p*2)))*cap);V.append((c*rr+lean[0]*k*k,-(s*rr+lean[1]*k*k),y+(.5*noise.noise(p*4) if t>.95 else 0)))
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m) for i in range(n)];me=bpy.data.meshes.new('g');me.from_pydata(V,[],F);o=bpy.data.objects.new('g',me);bpy.context.scene.collection.objects.link(o)
    d=o.modifiers.new('d','DECIMATE');d.ratio=2600/(2*len(F));me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));me.calc_loop_triangles();P=np.array([tuple(v.co) for v in me.vertices])[:,[0,2,1]]*[1,1,-1];O.append(dict(p=P.round(2).ravel().tolist(),i=[k for t in me.loop_triangles for k in t.vertices]))
p=W+'/js/valle_guglie.js';open(p,'w',newline='\n').write('// generato in Blender (blend/script/planata): non modificare a mano\nexport default '+json.dumps(O,separators=(',',':'))+';\n');print('RISULTATO guglie',[len(o['i'])//3 for o in O])
