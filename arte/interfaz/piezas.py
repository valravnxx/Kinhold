from lib import *
import bmesh
OCRE=(.50,.27,.055);AZUL=(.012,.030,.050);ORO=(1.,.60,.17);CREMA=(.80,.68,.46)
E=lambda o:bpy.context.scene.collection.objects.link(o)
def malla(n,V,F,m=None):
    me=bpy.data.meshes.new(n);me.from_pydata(V,[],F);me.update();o=bpy.data.objects.new(n,me);E(o)
    if m:me.materials.append(m)
    return o
def prisma(n,P,z0,z1,m,bis=.03,seg=4):
    """contorno cerrado (antihorario) → pieza maciza con canto redondeado"""
    k=len(P);V=[(x,y,z0) for x,y in P]+[(x,y,z1) for x,y in P];F=[list(range(k))[::-1],[k+i for i in range(k)]]+[[i,(i+1)%k,k+(i+1)%k,k+i] for i in range(k)]
    o=malla(n,V,F,m);b=o.modifiers.new('b','BEVEL');b.width=bis;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=math.radians(35);b.harden_normals=True
    for p in o.data.polygons:p.use_smooth=True
    return o
def moldura(n,P,r,m,z=0,cerrada=True,aplasta=1.):
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;s=c.splines.new('POLY');s.points.add(len(P)-1)
    for q,(x,y) in zip(s.points,P):q.co=(x,y,0,1)
    s.use_cyclic_u=cerrada;s.use_smooth=True;c.use_fill_caps=True;o=bpy.data.objects.new(n,c);E(o);o.location.z=z;o.scale.z=aplasta;c.materials.append(m);return o
def texto(s,f,tam,x,y,z,m,alto=.03,bis=.012,al='LEFT',sep=1.,seg=3):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.font=bpy.data.fonts.load(f'/tmp/ui3/f/{f}.ttf',check_existing=True);c.size=tam;c.extrude=alto;c.bevel_depth=bis;c.bevel_resolution=seg;c.offset=-bis*.6;c.align_x=al;c.space_character=sep;c.resolution_u=10;o=bpy.data.objects.new('t',c);E(o);o.location=(x,y,z);c.materials.append(m);return o
def oro(rug=(.22,.50)):return mat('bronce',ORO,box=1.1,metal=1.,rug=rug,relieve=.35)
def islas(o):
    """parte un objeto en piezas sueltas: lista de (indices de cara, min, max)"""
    b=bmesh.new();b.from_mesh(o.data);bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-4);b.faces.ensure_lookup_table();vis=set();R=[]
    for f in b.faces:
        if f.index in vis:continue
        p=[f];vis.add(f.index);g=[]
        while p:
            q=p.pop();g.append(q)
            for e in q.edges:
                for h in e.link_faces:
                    if h.index not in vis:vis.add(h.index);p.append(h)
        P=np.array([v.co[:] for q in g for v in q.verts]);R.append((g,P.min(0),P.max(0)))
    return b,R
def talla():
    """la talla dorada de la popa del cúter del juego, como piezas sueltas en un objeto plano (x, y)"""
    R=trae('cuter',('casco',));o=R['casco'];b,L=islas(o);V=[];F=[];M=o.matrix_world
    for g,a,c in L:
        d=c-a
        if a[1]>6 and abs(a[0])>.3 and a[2]>2.45 and c[2]<3.55 and d[1]<.35 and d[0]<1.2 and d[2]<.9 and c[0]*a[0]>0 and max(abs(a[0]),abs(c[0]))<2.1:
            ix={}
            for q in g:
                for v in q.verts:
                    if v not in ix:ix[v]=len(V);w=v.co;V.append((-w.x,w.z,w.y))
                F.append([ix[v] for v in q.verts])
    b.free();bpy.data.objects.remove(o)
    if not V:raise SystemExit('sin talla')
    A=np.array(V);print('@@ talla',len(V),A.min(0),A.max(0));
    # quitar la inclinación de la popa
    K=np.c_[A[:,1],np.ones(len(A))];s=np.linalg.lstsq(K,A[:,2],rcond=None)[0];A[:,2]-=K@s;A[:,1]-=(A[:,1].min()+A[:,1].max())/2
    import pickle;pickle.dump((A.tolist(),F),open('/tmp/ui3/talla.pk','wb'))
def medias():
    import pickle
    if not os.path.exists('/tmp/ui3/talla.pk'):talla()
    V,F=pickle.load(open('/tmp/ui3/talla.pk','rb'));R=[]
    for s in(-1,1):
        G=[f for f in F if all(V[i][0]*s>0 for i in f)];u=sorted({i for f in G for i in f});q={i:k for k,i in enumerate(u)};A=np.array([V[i] for i in u]);A[:,0]-=(A[:,0].min()+A[:,0].max())/2
        o=malla('talla',A.tolist(),[[q[i] for i in f] for f in G],oro())
        for p in o.data.polygons:p.use_smooth=True
        R.append(o)
    return R
def estudio(f=1.):
    """luz de mañana como la del juego: sol cálido arriba a la izquierda, cielo frío y un panel grande para que el metal tenga qué reflejar"""
    mundo((.42,.58,.85),.55*f);luz('SUN',(-5,7,9),(0,0,0),3.6*f,.06,(1,.90,.74));luz('AREA',(-3,6,5),(0,0,0),260*f,7,(1,.95,.86),2.2);luz('AREA',(6,-3,6),(0,0,0),90*f,5,(.6,.75,1))
from PIL import ImageDraw,ImageFont
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter,zoom
def mascara(w,h,ppu,T,ss=3):
    """T: (texto, fuente, tamaño, x, y de la línea base, alineación l/m/r, separación). Coordenadas en unidades, centro en 0,0 → máscara ss veces más fina"""
    k=ppu*ss;im=Image.new('L',(int(w*k),int(h*k)),0);d=ImageDraw.Draw(im)
    for s,f,t,x,y,al,sp in T:
        F=ImageFont.truetype(f'/tmp/ui3/f/{f}.ttf',int(t*k));an=[F.getlength(s[:i+1])-F.getlength(s[i]) +i*sp*k for i in range(len(s))];W=an[-1]+F.getlength(s[-1]);x0=(x+w/2)*k-{'l':0,'m':W/2,'r':W}[al];yb=(h/2-y)*k
        for c,a in zip(s,an):d.text((x0+a,yb),c,font=F,fill=255,anchor='ls')
    return np.asarray(im)>127
def relieve(n,w,h,ppu,masc,prof,m_base,m_letra,ss=3,alto=None,signo=-1,ondas=0.,recorte=None,extra=None,pintura=None,solo=False):
    """placa w×h con la máscara tallada en uve (signo -1) o en realce (+1): malla densa con altura de verdad"""
    d=edt(masc)/(ppu*ss);d=d[:d.shape[0]//ss*ss,:d.shape[1]//ss*ss];H,W=d.shape[0]//ss,d.shape[1]//ss;dd=d.reshape(H,ss,W,ss).mean((1,3));cu=masc[:H*ss,:W*ss].reshape(H,ss,W,ss).mean((1,3))
    z=dd*prof
    if alto:z=alto*(1-np.exp(-z/alto))
    z=z*signo
    if ondas:z=z+gaussian_filter(np.random.default_rng(2).standard_normal((H,W)),ppu*.12)*ppu*.12*ondas
    x=(np.arange(W)+.5)/ppu-w/2;y=h/2-(np.arange(H)+.5)/ppu;X,Y=np.meshgrid(x,y);z=z+extra(X,Y) if extra else z;V=np.stack([X,Y,z],-1).reshape(-1,3).astype('f4');i=np.arange(H*W).reshape(H,W);q=np.stack([i[1:,:-1],i[1:,1:],i[:-1,1:],i[:-1,:-1]],-1).reshape(-1,4)
    mi=(np.maximum.reduce([cu[1:,:-1],cu[1:,1:],cu[:-1,1:],cu[:-1,:-1]])>.45).astype('i4').ravel()
    if pintura:mi=np.where((mi==1)&(Y[1:,1:].ravel()<pintura[1]),2,mi)
    if solo:q=q[mi>0];mi=mi[mi>0]
    if recorte is not None:
        k=recorte(X,Y);k=(k[1:,:-1]&k[1:,1:]&k[:-1,1:]&k[:-1,:-1]).ravel();q=q[k];mi=mi[k]
    me=bpy.data.meshes.new(n);me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(len(q)*4);me.loops.foreach_set('vertex_index',q.astype('i4').ravel());me.polygons.add(len(q));me.polygons.foreach_set('loop_start',np.arange(len(q))*4);me.materials.append(m_base);me.materials.append(m_letra);pintura and me.materials.append(pintura[0]);me.polygons.foreach_set('material_index',mi);me.polygons.foreach_set('use_smooth',np.ones(len(q),bool));me.update(calc_edges=True);o=bpy.data.objects.new(n,me);E(o);return o
