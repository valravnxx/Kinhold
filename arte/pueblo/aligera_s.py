"""Aligera San Telmo pieza a pieza. Todo está hecho de piezas sueltas con cantos (sillares, tablas, tejas: unos 64 triángulos cada una); un aligerador normal las rompe en lascas.
De cerca (_m) las grandes se quedan como son y las pequeñas pasan a ser cajas con su color; a media distancia (_l), casi todo son cajas; lo que no es caja va por gltfpack y se le arreglan las normales."""
import warnings;warnings.filterwarnings('ignore');from scipy.spatial import ConvexHull;import sys,os,subprocess,json,numpy as np
sys.path.insert(0,'/home/claude/st');from glb import *;from multiprocessing import Pool
S='/home/claude/st/pc/';O='/home/claude/st/o/';D='/home/claude/st/d/'
def gp(i,o,*a):subprocess.run(['node','node_modules/gltfpack/cli.js','-i',i,'-o',o,'-kn','-km','-kv','-ke',*a],cwd='/home/claude/herr',check=True,capture_output=True)
def lee2(f):   # en el marco del nodo con nombre más cercano: las puertas giran sobre el suyo
    P=lee(f);b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);M={}
    def baja(i,A):
        q=j['nodes'][i];B=np.eye(4)
        if 'matrix' in q:B=np.array(q['matrix']).reshape(4,4).T
        else:
            x,y,z,w=q.get('rotation',[0,0,0,1]);B[:3,:3]=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])*np.array(q.get('scale',[1,1,1]));B[:3,3]=q.get('translation',[0,0,0])
        A=A@B
        if q.get('name'):M[q['name']]=A
        for c in q.get('children',[]):baja(c,A)
    for i in j['scenes'][0]['nodes']:baja(i,np.eye(4))
    for p in P:p['nombre']=([q for q in p['nom'] if q] or ['todo'])[-1]
    return P,M
def piezas(p,top,nivel,suelo):
    """separa en cajas y resto. nivel: m, l o x"""
    c=partes(p);I=p['I'];k=c[I[:,0]];o=np.argsort(k,kind='stable');I=I[o];k=k[o];cor=np.flatnonzero(np.r_[True,k[1:]!=k[:-1],True]);resto=[];cajas=[];poli=[]
    V=p['P'];a,b,d=V[I[:,0]],V[I[:,1]],V[I[:,2]];cr=np.cross(b-a,d-a);ar=np.linalg.norm(cr,axis=1)+1e-12;fn=cr/ar[:,None];vo=np.einsum('ij,ij->i',a,np.cross(b,d))/6
    teja=p['mat']=='barro'
    for q in range(len(cor)-1):
        s=slice(cor[q],cor[q+1]);J=I[s];n=len(J)
        u=np.unique(J);X=V[u];dm=np.ptp(X,axis=0)
        if CALLE and nivel=='l' and dm.max()<.28:continue
        if n>260 or n<8:resto.append(J);continue
        c0=X.mean(0);vol=abs(np.einsum('ij,ij->i',a[s]-c0,np.cross(b[s]-c0,d[s]-c0)).sum())/6   # desde su centro: muchas piezas están abiertas por debajo
        if suelo and nivel!='m':   # adoquín o losa: su contorno visto desde arriba, con la cara a su altura y el canto en chaflán
            if dm[1]>.6 or max(dm[0],dm[2])>2.5:resto.append(J);continue
            h=ConvexHull(X[:,[0,2]]);H=X[h.vertices][:,[0,2]][::-1];top=(6 if nivel=='l' else 4)
            while len(H)>top:
                e=[abs((H[(z+1)%len(H)][0]-H[z-1][0])*(H[z][1]-H[z-1][1])-(H[(z+1)%len(H)][1]-H[z-1][1])*(H[z][0]-H[z-1][0])) for z in range(len(H))];H=np.delete(H,int(np.argmin(e)),0)
            no=p['N'][u];ma=no[:,1]>.75;ma=ma if ma.sum()>2 else no[:,1]>.2;ma=ma if ma.any() else np.ones(len(u),bool);y1=np.percentile(X[ma][:,1],70);ce=H.mean(0);Uq=p['U'][u][ma];Yq=X[ma];cc=p['C'][u][ma].mean(0);ch=min(.045,np.ptp(H,0).min()*.14)
            uv=encaja(Yq[:,[0,2]],Uq)
            H2=ce+(H-ce)*(1-ch/(np.linalg.norm(H-ce,axis=1,keepdims=True)+1e-6)) if nivel=='l' else H
            poli.append(([(np.array([q[0],y1,q[1]]),uv(q)) for q in H2],[0,1,0],cc))
            if nivel=='l':
                for z in range(len(H)):
                    w=(z+1)%len(H);m=(H[z]+H[w])/2-ce;m/=np.linalg.norm(m)+1e-9;nn=np.array([m[0]*.75,.66,m[1]*.75]);poli.append(([(np.array([q[0],y,q[1]]),uv(q)) for q,y in((H2[z],y1),(H[z],y1-.075),(H[w],y1-.075),(H2[w],y1))],nn/np.linalg.norm(nn),cc*[.82,.82,.82,1]))
            continue
        F=fn[s];A=ar[s];g=np.round(F*8).astype(int);_,iv=np.unique(g,axis=0,return_inverse=True);iv=iv.ravel();w=np.bincount(iv,A);e0=F[iv==w.argmax()].mean(0);e0/=np.linalg.norm(e0)
        if teja and 20<=n<=100:   # una teja: su curva con ocho triángulos de cerca y cuatro de lejos
            Xc=X-X.mean(0);_,_,vt=np.linalg.svd(Xc,full_matrices=False);el=vt[0];su_=(F*A[:,None]*(F[:,1:2]>0)).sum(0);eu=su_-el*(su_@el)
            if np.linalg.norm(eu)>1e-6:
                eu/=np.linalg.norm(eu);ew=np.cross(eu,el);yl,yw,yu=Xc@el,Xc@ew,Xc@eu;W=np.ptp(yw);Lg=np.ptp(yl);rr=vol/(W*Lg*np.ptp(yu)+1e-12)
                if rr<.6 and Lg>.15 and W>.06 and Lg>1.3*W:
                    ks=5 if nivel=='m' else 3;ws=np.linspace(yw.min(),yw.max(),ks);cc=p['C'][u].mean(0);Uq=p['U'][u];ce=X.mean(0);fil=[]
                    for lado in(-1,1):
                        en=np.flatnonzero(yl*lado>Lg*.25);f=[]
                        if len(en)<4:break
                        ex=(yl*lado).max()*lado
                        for w_ in ws:
                            d_=np.abs(yw[en]-w_);ce_=en[d_<=d_.min()+W*.06];h_=yu[ce_].max();f.append((ce+el*ex+ew*w_+eu*h_,Uq[ce_[yu[ce_].argmax()]]))
                        fil.append(f)
                    if len(fil)==2:
                        for z in range(ks-1):
                            v_=[fil[0][z],fil[1][z],fil[1][z+1],fil[0][z+1]];nn=np.cross(v_[1][0]-v_[0][0],v_[3][0]-v_[0][0]);nn/=np.linalg.norm(nn)+1e-12;nn=nn if nn@eu>0 else -nn;poli.append((v_,nn,cc))
                        continue
        pe=np.abs(F@e0)<.25
        if not pe.any():resto.append(J);continue
        w=np.bincount(iv,A*pe);e1=F[(iv==w.argmax())&pe].mean(0);e1-=e0*(e1@e0);e1/=np.linalg.norm(e1)+1e-12;E=np.stack([e0,e1,np.cross(e0,e1)]);Y=X@E.T;lo,hi=Y.min(0),Y.max(0);L=hi-lo;r=vol/(L.prod()+1e-12);mx=L.max()
        if CALLE and mx<(.28 if nivel=='l' else .045) or nivel=='l' and mx<.13 or nivel=='x' and mx<(.0 if suelo else .30):continue
        if teja and r<.6 or r<(0 if mx<.06 else (.9 if CALLE else .80) if nivel=='m' else .5 if mx<1.2 else .93) or (nivel=='m' and (mx>(2.6 if CALLE else .9) or suelo)):resto.append(J);continue
        N=p['N'][u];U=p['U'][u];C=p['C'][u];Ne=N@E.T
        for ax in range(3):
            if min(L[(ax+1)%3],L[(ax+2)%3])<(.05 if nivel=='l' else .1 if nivel=='x' else .012):continue
            for sg in(-1,1):
                nn=E[ax]*sg
                if suelo and (nn[1]<-.5 or nivel=='x' and nn[1]<.6):continue
                ma=Ne[:,ax]*sg>.7;ma=ma if ma.sum()>2 else Ne[:,ax]*sg>.3;ma=ma if ma.any() else np.ones(len(u),bool);x,y=(ax+1)%3,(ax+2)%3;Yq=Y[ma];Uq=U[ma];cc=C[ma].mean(0);qv=[];f_=encaja(Yq[:,[x,y]],Uq)
                for sx,sy in((0,0),(1,0),(1,1),(0,1)) if sg>0 else ((0,0),(0,1),(1,1),(1,0)):
                    t=np.empty(3);t[ax]=hi[ax] if sg>0 else lo[ax];t[x]=hi[x] if sx else lo[x];t[y]=hi[y] if sy else lo[y];qv.append((t@E,f_(t[[x,y]])))
                cajas.append((qv,nn,cc))
    Bs=[];R=dict(p);R['I']=np.concatenate(resto) if resto else np.zeros((0,3),np.int64);R=limpia(R);B=None
    if cajas:
        m=len(cajas);i=np.arange(m)[:,None]*4;B=dict(nombre=p['nombre'],mat=p['mat'],P=np.array([v[0] for c in cajas for v in c[0]]),U=np.array([v[1] for c in cajas for v in c[0]]),N=np.repeat([c[1] for c in cajas],4,0),C=np.repeat([c[2] for c in cajas],4,0),I=np.r_[i+[0,1,2],i+[0,2,3]])
    if B:Bs.append(B)
    if poli:
        PP=[];UU=[];NN=[];CC=[];II=[];o=0
        for v,n,c in poli:
            m=len(v);PP+=[q[0] for q in v];UU+=[q[1] for q in v];NN+=[n]*m;CC+=[c]*m;II+=[[o,o+z,o+z+1] for z in range(1,m-1)];o+=m
        B=dict(nombre=p['nombre'],mat=p['mat'],P=np.array(PP),U=np.array(UU),N=np.array(NN,float),C=np.array(CC),I=np.array(II))
        f=np.cross(B['P'][B['I'][:,1]]-B['P'][B['I'][:,0]],B['P'][B['I'][:,2]]-B['P'][B['I'][:,0]]);g=(f*B['N'][B['I'][:,0]]).sum(1)<0;B['I'][g]=B['I'][g][:,::-1];Bs.append(B)
    return R,Bs
def encaja(Q,U):   # la textura de una cara: la recta que mejor sigue a la que tenía. Coger el punto más cercano la estiraba en rayas
    o=Q.mean(0);A=np.c_[Q-o,np.ones(len(Q))]
    if len(Q)>=3 and np.linalg.matrix_rank(Q-o,tol=.004)==2:
        M,_,_,_=np.linalg.lstsq(A,U,rcond=None);e=np.abs(A@M-U).max();g=np.abs(M[:2]).sum(1)
        if e<.25 and g.max()<8:return lambda q:np.array([q[0]-o[0],q[1]-o[1],1.])@M
    u0=U.mean(0);return lambda q:u0+(np.asarray(q)-o)*.45
def limpia(p):
    u,i=np.unique(p['I'],return_inverse=True);return {**p,**{k:p[k][u] for k in 'PNUC'},'I':i.reshape(-1,3)}
def normales(p):   # donde la normal del punto ya no se parece a la de su cara, se parte y se pone la de la cara
    if not len(p['I']):return p
    V=p['P'];I=p['I'];f=np.cross(V[I[:,1]]-V[I[:,0]],V[I[:,2]]-V[I[:,0]]);f/=np.linalg.norm(f,axis=1,keepdims=True)+1e-12;F=np.repeat(f,3,0);i=I.ravel();N=p['N'][i].copy();m=(N*F).sum(1)<.82;N[m]=F[m];q=np.c_[i,np.round(N*20)].astype(np.int64);_,a,b=np.unique(q,axis=0,return_index=True,return_inverse=True)
    return {**p,'P':V[i[a]],'N':N[a],'U':p['U'][i[a]],'C':p['C'][i[a]],'I':b.reshape(-1,3)}
def tri(P):return sum(len(p['I']) for p in P)
def hace(j):
    o,src,nivel,suelo,si,se=j;global CALLE;CALLE=o in('calle','ar')
    try:
        t='%s%s_%s'%(D,o,nivel);gp(S+src+'.glb',t+'0.glb','-noq');P,M=lee2(t+'0.glb')
        for p in P:
            A=np.linalg.inv(M.get(p['nombre'],np.eye(4)));p['P']=p['P']@A[:3,:3].T+A[:3,3];p['N']=p['N']@np.linalg.inv(A[:3,:3]);p['N']/=np.linalg.norm(p['N'],axis=1,keepdims=True)+1e-9
        R=[];B=[];n0=tri(P)
        for p in P:r,b=piezas(p,0,nivel,suelo);R.append(r);B+=b
        R=[r for r in R if len(r['I'])];nr=tri(R)
        if R and si<1:
            ext=max(np.ptp(np.concatenate([r['P'] for r in R]),axis=0));se=({'m':.09,'l':.3} if CALLE else {'m':.04,'l':.08,'x':.18})[nivel]/ext
            escribe(t+'1.glb',R);gp(t+'1.glb',t+'2.glb','-noq','-si',str(si),'-se',str(se),*(['-sp'] if nivel!='m' or j[0] in CASAS or j[0]=='calle' else []));R=lee2(t+'2.glb')[0]
            R=[normales(r) for r in R]
        F=R+B;escribe(t+'3.glb',F);pon(t+'3.glb',M);gp(t+'3.glb',O+o+'_%s.glb'%nivel,'-cc','-vtf','-vp','16' if src in('calle','ar') else '15' if nivel=='m' else '14')
        for k in '0123':
            if os.path.exists(t+k+'.glb'):os.remove(t+k+'.glb')
        return o+'_'+nivel,(n0,tri(F),tri(B),os.path.getsize(O+o+'_%s.glb'%nivel)//1024)
    except Exception as e:
        import traceback;return o+'_'+nivel,traceback.format_exc()[-400:]
CASAS={q['clave'] for q in json.load(open('/home/claude/st/pueblo.json'))['casas']}
def pon(f,M):   # a cada nodo, su sitio
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n])
    for q in j['nodes']:
        if q['name'] in M and not np.allclose(M[q['name']],np.eye(4)):q['matrix']=[float(x) for x in M[q['name']].T.ravel()]
    s=json.dumps(j).encode();s+=b' '*(-len(s)&3);r=b[20+n:];open(f,'wb').write(struct.pack('<4sII',b'glTF',2,20+len(s)+len(r))+struct.pack('<II',len(s),0x4E4F534A)+s+r)
if __name__=='__main__':
    P=json.load(open('/home/claude/st/pueblo.json'));J=[]
    for k in P['repite']:
        su=k[2:] in('ca','cb','cx','cr','ml','pl','pq');v=k[2]=='v' and k[3:].isdigit();pl=k[2:] in('pa','ab','ma') or k[2:4] in('hu',)
        J.append((k,'rep_%s_glb'%k,'m',su,1 if su else .36,.002));J.append((k,'rep_%s_glb'%k,'l',su,.3 if not v else .16,.006 if not v else .01))
        if su or k[2:] in('bl','mr','mu','gb','gg','pu'):J.append((k,'rep_%s_glb'%k,'x',su,.1,.03))
    for c in sorted({q['clave'] for q in P['casas']}):J+=[(c,c,'m',False,.2,.004),(c,c+'_l','l',False,.1,.01),(c,c+'_l','x',False,.02,.04)]
    J+=[('calle','calle','m',False,.1,.006),('calle','calle','l',False,.08,.015),('ar','ar','m',False,.6,.002),('ar','ar','l',False,.3,.008)]
    if len(sys.argv)>1:J=[j for j in J if j[0] in sys.argv[1:]]
    with Pool(2) as x:R=dict(x.imap_unordered(hace,J))
    f='/home/claude/st/alig2.json';T=json.load(open(f)) if os.path.exists(f) else {};T.update(R);json.dump(T,open(f,'w'))
    for k,v in sorted(R.items()):
        if isinstance(v,str) or len(sys.argv)>1:print(k,v)
    for q in('_m','_l','_x'):l=[v for k,v in R.items() if k.endswith(q) and not isinstance(v,str)];print(q,'triángulos',sum(v[1] for v in l),'kB',sum(v[3] for v in l))
