# Lleva nuestra cabeza a la forma de una cara de Meshy. Mismos puntos y mismas costuras; ojos, párpados, orejas, cráneo y cuello no se tocan.
from com import *
from mathutils.bvhtree import BVHTree
import scipy.sparse as sp,scipy.sparse.linalg as sl,sys
HITOS={ # nombre:(x,y) en mm de frente: nuestra cabeza, viejo, joven
'punta':[(0,783),(0,789),(0,791)],'bajo_nariz':[(0,767),(0,770),(0,773)],'puente':[(0,805),(0,808),(0,811)],'raiz':[(0,830),(0,836),(0,838)],'entrecejo':[(0,846),(0,849),(0,853)],
'aleta':[(20,781),(21,787),(19,791)],'aleta_baja':[(16.5,775),(16,782),(16,783.5)],'boca':[(0,749),(0,755),(0,759)],'comisura':[(26.5,747),(28,753.8),(28,757)],'labio_medio':[(13,750),(14,755.5),(14,758.5)],
'labio_alto':[(0,756),(0,759.3),(0,765)],'labio_bajo':[(0,743),(0,750),(0,752)],'labio_alto2':[(12,756),(12,759),(12,763.7)],'labio_bajo2':[(12,743.5),(12,750.5),(12,752.3)],'bajo_labio':[(0,732),(0,735),(0,738)],'barbilla':[(0,715),(0,720),(0,728)],'ceja':[(30,848),(30,849.5),(30,853.5)],'ceja_baja':[(30,836),(30,837.5),(30,841.5)],'ceja_dentro':[(15,846),(15,847.5),(15,851.5)],'ceja_dentro_baja':[(15,838),(15,839),(15,843.5)],'ceja_fuera':[(48,848),(48,848.5),(48,852.5)],'pomulo':[(50,803),(50,803),(50,806)],'frente':[(0,880),(0,880),(0,880)]}
MAS={'punta': [(0, 784), (0, 793), (0, 782), (0, 795)], 'bajo_nariz': [(0, 769.5), (0, 779), (0, 771), (0, 771.5)], 'puente': [(0, 808), (0, 812), (0, 807), (0, 812)], 'raiz': [(0, 833), (0, 833), (0, 836), (0, 838)], 'entrecejo': [(0, 846), (0, 850), (0, 848), (0, 853)], 'aleta': [(27, 794), (26, 794), (22.8, 790), (22, 794)], 'aleta_baja': [(23, 784), (19, 784.5), (19, 784), (16, 786.5)], 'boca': [(0, 756.5), (0, 754), (0, 756), (0, 757)], 'comisura': [(26, 753.5), (33, 753.3), (23, 757), (33, 760.5)], 'labio_medio': [(14, 756.3), (14, 755.3), (12, 756.3), (14, 757.5)], 'labio_alto': [(0, 760.5), (0, 767), (0, 760), (0, 763)], 'labio_bajo': [(0, 750), (0, 733.5), (0, 750), (0, 749.5)], 'labio_alto2': [(12, 760.5), (12, 769.5), (10.5, 760), (12, 763)], 'labio_bajo2': [(12, 750), (13, 735.5), (10.5, 750.5), (12, 750)], 'bajo_labio': [(0, 733), (0, 728.5), (0, 735), (0, 738)], 'barbilla': [(0, 713), (0, 714), (0, 716), (0, 720)], 'ceja': [(30, 846.5), (30, 853), (30, 852), (30, 854)], 'ceja_baja': [(30, 837), (30, 843.5), (30, 842.5), (30, 845)], 'ceja_dentro': [(15, 841.5), (15, 845), (15, 847), (15, 850)], 'ceja_dentro_baja': [(15, 833.5), (15, 837), (15, 838), (15, 841)], 'ceja_fuera': [(48, 847), (48, 855), (48, 851), (48, 854)], 'pomulo': [(50, 805), (50, 804), (50, 807), (50, 805)], 'frente': [(0, 880), (0, 880), (0, 880), (0, 880)]}
for _k in HITOS:HITOS[_k]=HITOS[_k]+MAS[_k]
if ELLA:
    _N=['punta','bajo_nariz','puente','raiz','entrecejo','aleta','aleta_baja','boca','comisura','labio_medio','labio_alto','labio_bajo','labio_alto2','labio_bajo2','bajo_labio','barbilla','ceja','ceja_baja','ceja_dentro','ceja_dentro_baja','ceja_fuera','pomulo','frente']
    _V=[ # en cada fila: nuestra cabeza de ella, mayor, joven_ella, mandibula, labios_ella, afilada, redonda
     [(0,782.5),(0,780),(0,783),(0,784.5),(0,784),(0,776.5),(0,789)],[(0,769.5),(0,764.5),(0,769.5),(0,771.5),(0,770.5),(0,766.5),(0,770.5)],[(0,805),(0,803),(0,801),(0,806),(0,803),(0,805),(0,808)],[(0,826.5),(0,822),(0,819),(0,827),(0,822),(0,828),(0,823)],[(0,844.5),(0,845),(0,843),(0,843),(0,846),(0,846),(0,848)],
     [(16.5,779),(22.8,778),(16.2,780),(22.3,783),(20.5,781),(21.3,783),(22.2,784)],[(12.5,773),(16.5,772.5),(12.5,772.5),(16.5,776),(15,775.5),(17,776.5),(17,779)],[(0,749.5),(0,753),(0,750),(0,752),(0,750),(0,750),(0,756)],[(28,750),(30,744),(25,748.5),(27,752),(30,753),(28,747.5),(37,759.5)],[(14,750),(14,749.8),(13,750.8),(13,751.8),(14,750.5),(13,750),(19,756.8)],
     [(0,759),(0,758),(0,759.5),(0,761),(0,761),(0,757.5),(0,763)],[(0,736),(0,732),(0,735),(0,737),(0,731),(0,731.5),(0,743.5)],[(12,758.3),(12,756),(12,758.5),(12,760.3),(13,761),(12,757),(15,762.5)],[(12,736.5),(12,732),(12,736),(12,737.8),(13,732),(12,732.5),(17,744)],[(0,730.5),(0,728.5),(0,731.5),(0,732.5),(0,727),(0,727),(0,731)],[(0,722),(0,719),(0,719),(0,718),(0,716),(0,715),(0,719.5)],
     [(30,844),(30,841),(30,843),(30,842.5),(30,847),(30,841),(30,849)],[(30,834),(30,832),(30,833.5),(30,832),(30,837),(30,832),(30,839)],[(15,841),(15,838),(15,840),(15,840),(15,843),(15,838),(15,846)],[(15,832),(15,829),(15,831),(15,830.5),(15,834),(15,830),(15,837)],[(48,846),(48,841),(48,844),(48,847),(48,849),(48,849),(48,851)],[(50,800),(50,797),(50,800),(50,800),(50,800),(50,801),(50,800)],[(0,880)]*7]
    HITOS=dict(zip(_N,_V))
# centro del ojo en cada escultura (x,y en mm, medido sobre una cuadrícula). El nuestro está en (34.4,823.9): el ojo entero, con sus párpados, se muda ahí
OJO0=np.array([34.393,823.929,53.209])
if ELLA:OJO0=np.array([34.5,820.929,52.791])
RO=16.6 if ELLA else 14.6
OJO={'viejo':(39,827),'joven':(38,829),'ancho':(41,823.5),'labios':(40,825),'aguileno':(38,829.5),'redondo':(39,830)}
OJO.update({'mayor':(38,815.5),'joven_ella':(37.5,817.5),'mandibula':(38.5,821.5),'labios_ella':(38,817.5),'afilada':(40,823),'redonda':(39,820)})
def mudanza(k,bt):
    x,y=OJO[k];g=[]
    for a in range(-9,10,3):
        for b in range(-6,7,3):
            if a*a+b*b>90:continue
            z_=[]
            for sg in(1,-1):
                h=bt.ray_cast(Vector(((x+a)*sg/1e3,(y+b)/1e3,.3)),Vector((0,0,-1)))[0]
                if h:z_.append(h[2]*1e3)
            g.append(np.mean(z_)-np.sqrt(RO*RO-a*a-b*b))
    return np.array([x-OJO0[0],y-OJO0[1],np.percentile(g,25)-(3.6 if ELLA else 1.1)-OJO0[2]])/1e3
IC={k:i+1 for i,k in enumerate(TODAS)}
def suelda(P):
    k=np.round(P*2e4).astype(int);_,pri,inv=np.unique(k,axis=0,return_index=True,return_inverse=True);return pri,inv.ravel()
def nor(P,F):
    f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P)
    for k in range(3):np.add.at(N,F[:,k],f)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
ss=lambda a,b,t:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1))
def ajusta(k,det=1):
    P0,F0,U,N0=lee('piel');pri,inv=suelda(P0);P=P0[pri];F=inv[F0];F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])];n=len(P)
    z=np.load(f'{DIR}{k}.npz');T=z['P'];TF=z['F'];bt=BVHTree.FromPolygons(T.tolist(),TF.tolist());TN=nor(T,TF);bb=BVHTree.FromPolygons(P.tolist(),F.tolist())
    E=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],axis=1);E,c=np.unique(E,axis=0,return_counts=True);borde=np.unique(E[c==1]);borde=borde[(P[borde,1]>.79)&(P[borde,2]>.02)]
    x,y,zz=P.T;ax=np.abs(x);nor0=nor(P,F)
    # zona: toda la cara; se apaga antes de orejas, cráneo y cuello
    oreja=ss(.060,.068,ax)*(1-ss(.008,.022,zz))*ss(.745,.765,y)
    zona=ss(-.022,.012,zz)*(1-ss(.885,.915,y))*(ss(.684,.706,y+.45*np.clip(.05-zz,0,.06)) if k not in('redondo','redonda') else ss(.664,.690,y+.45*np.clip(.05-zz,0,.06)))*(1-oreja)*(1-ss(.072,.080,ax))
    dOjo=np.sqrt(((ax-OC[0])/np.where(ax>OC[0],.0225,.0195))**2+((y-OC[1])/.0095)**2);ojo=ss(1.1,1.6,dOjo)
    dr=np.min(np.linalg.norm(P[:,None]-P[borde][None],axis=2),axis=1) if len(borde) else np.ones(n);fijo=((dOjo<1.0)&(zz>.02))|(zona<=0)
    print(k,'puntos',n,'zona',(zona>.5).sum(),'borde ojos',len(borde))
    i,j=E.T;l=np.linalg.norm(P[i]-P[j],axis=1);m=len(E);we=1/np.maximum(l,.002);G=sp.csr_matrix((np.r_[we,-we]*.006,(np.r_[np.arange(m)]*1 if 0 else np.r_[np.arange(m),np.arange(m)],np.r_[i,j])),(m,n))
    A=sp.csr_matrix((np.ones(2*m),(np.r_[i,j],np.r_[j,i])),(n,n));L=sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A-sp.eye(n)
    # hitos
    rows=[];cols=[];vals=[];obj=[];r=0
    for nom,v in HITOS.items():
        a,b=v[0],v[IC[k]]
        for s in ((1,) if a[0]==0 else (1,-1)):
            h=bb.ray_cast(Vector((a[0]*s/1e3,a[1]/1e3,.3)),Vector((0,0,-1)));g=bt.ray_cast(Vector((b[0]*s/1e3,b[1]/1e3,.3)),Vector((0,0,-1)))
            q=np.array(h[0]);t=F[h[2]];B=np.linalg.lstsq(np.r_[P[t].T,[[1,1,1]]],np.r_[q,1],rcond=None)[0]
            for c_,w in zip(t,B):rows.append(r);cols.append(c_);vals.append(w)
            obj.append(np.array(g[0])-q);r+=1
    H=sp.csr_matrix((vals,(rows,cols)),(r,n));obj=np.array(obj);MU=mudanza(k,bt);print(' el ojo se muda (mm)',np.round(MU*1e3,1));enojo=(dOjo<1.0)&(zz>.02);Dk=np.zeros((n,3));Dk[enojo]=np.c_[np.sign(x[enojo])*MU[0],np.full(enojo.sum(),MU[1]),np.full(enojo.sum(),MU[2])];D=Dk.copy();libre=np.where(~fijo)[0];S=sp.csr_matrix((np.ones(len(libre)),(libre,np.arange(len(libre)))),(n,len(libre)))
    for it,(lam,bi,wh) in enumerate([(3,3,6)]*2+[(1,2,5)]*4+[(.35,1,3)]*6+[(.15,.8,3)]*8+[(.05,.35,1.5)]*10):
        Q=P+D;N=nor(Q,F);C=np.zeros((n,3));M=np.zeros((n,3));w=np.zeros(n);dist=np.zeros(n);tope=.024 if k in('redondo','redonda') and it<22 else .02 if it<6 else .010
        for v in np.where((zona>.01)&~fijo)[0]:
            # lo más cercano que mire hacia el mismo lado; los de dentro de la nariz no se atan
            best=None
            h=bt.find_nearest(Q[v],tope)
            if h[0] is None:continue
            tn=np.array(h[1]);c_=tn@N[v]
            if c_<.3:
                h2=bt.ray_cast(Vector(Q[v]+N[v]*.008),Vector(-N[v]),.016)
                if h2[0] is None or np.array(h2[1])@N[v]<.3:continue
                h=h2;tn=np.array(h[1]);c_=tn@N[v]
            C[v]=h[0];M[v]=tn;w[v]=c_;dist[v]=h[3]
        w*=zona*ojo
        if it<2:w*=0
        W=sp.diags(w);K=sp.kron(G.T@G*lam+L.T@L*bi+H.T@H*wh,sp.eye(3))
        ro=np.repeat(np.arange(n),3);V=sp.csr_matrix((M.ravel()*np.repeat(np.sqrt(w),3),(ro,np.arange(3*n))),(n,3*n));b=(M*(C-P)).sum(1)*np.sqrt(w)
        pp=.08;S3=sp.kron(S,sp.eye(3));AA=K+V.T@V+sp.kron(W*pp,sp.eye(3));bb_=(H.T@obj*wh).ravel()+V.T@b+((C-P)*w[:,None]*pp).ravel()
        D=Dk+(S3@sl.spsolve((S3.T@AA@S3).tocsc(),S3.T@(bb_-AA@Dk.ravel()))).reshape(-1,3)
    # los puntos resbalaban cada uno por su lado sobre la escultura, y lo pintado en la cabeza de siempre ondulaba: se iguala lo que se mueven a lo largo de la piel y se vuelven a posar
    if ELLA:
        Mr=sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A;kw=(zona*ss(1.3,2.2,dOjo))[:,None]
        for _ in range(3):
            for _ in range(14):
                N_=nor(P+D,F);e_=Mr@D-D;e_-=(e_*N_).sum(1,keepdims=True)*N_;D=D+.5*kw*e_
            Q_=P+D;N_=nor(Q_,F)
            for v in np.where((zona>.3)&(ojo>.5))[0]:
                h=bt.find_nearest(Vector(Q_[v]),.003)
                if h[0] is not None and np.array(h[1])@N_[v]>.3:D[v]+=(np.array(h[0])-Q_[v])*zona[v]
    # entre la nariz y el labio, y en las aletas, los puntos están muy juntos: ahí se alisa lo que se mueve cada uno, para que no se arrugue
    am=ss(.753+DN,.759+DN,y)*(1-ss(.776+DN,.784+DN,y))*(1-ss(.022,.030,ax))*ss(.060,.072,zz);M1=sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
    for _ in range(6):D=D+(am[:,None]*.6)*(M1@D-D)
    # ningún triángulo de la cara puede quedar doblado: se ablanda el sitio hasta que no quede ninguno
    fa=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);fa/=np.linalg.norm(fa,axis=1,keepdims=True)
    for _ in range(200):
        Q=P+zona[:,None]*D;fb=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]);fb/=np.linalg.norm(fb,axis=1,keepdims=True);ma=(fa*fb).sum(1)<.45
        if not ma.any():break
        v=np.zeros(n);v[F[ma].ravel()]=1;v=np.maximum(v,.5*(M1@v>0));v[enojo]=0;D=D+v[:,None]*.5*(M1@D-D)
    R=zona[:,None]*D;Q=P+R
    # el hueco de la nariz va por dentro: lo que asome por fuera de la cara nueva se mete
    dentro=[]
    for v in np.where((ax<.026)&(y>.768+DN)&(y<.798+DN)&(zz>.070))[0]:
        m0=nor0[v];h=bb.ray_cast(Vector(P[v]+m0*.0004),Vector(m0),.014)
        if h[0] is not None:dentro.append(v)
    met=0
    for v in dentro:
        g=bt.find_nearest(Vector(Q[v]));tt=np.array(g[1]);f=(Q[v]-np.array(g[0]))@tt
        if f>-.0012:Q[v]=Q[v]-tt*(f+.0012);met+=1
    # en la cabeza de ella el párpado de abajo y la papada vienen con aristas de serie, que al encoger se volvían arrugas: ahí se alisa la piel, no lo que se mueve
    if ELLA:
        fb=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]);l_=np.linalg.norm(fb,axis=1,keepdims=True);mal=(fa*fb/np.maximum(l_,1e-12)).sum(1)<.4;u=np.zeros(n);u[F[mal].ravel()]=1
        for _ in range(3):u=np.maximum(u,.7*(M1@u))
        an=ss(1.0,1.25,dOjo)*(1-ss(1.9,2.6,dOjo))*(zz>.03)*np.where(y<.832,1,.8)
        we_=np.clip(an+(y<.728)*4*zona*(1-zona)+u*(zona>.02)*(ax>.026),0,1)*(~fijo)
        Q1_=Q.copy()
        for _ in range(30):
            Q=Q+(we_*.5)[:,None]*(M1@Q-Q);e_=Q-Q1_;Q=Q1_+e_*np.minimum(1,.0022/np.maximum(np.linalg.norm(e_,axis=1),1e-9))[:,None]
        # delante de la oreja la cara ancha vuelve a la de siempre en muy poco sitio: se reparte, para que no quede un pliegue
        ba=np.clip(4*zona*(1-zona)+ss(.056,.064,ax)*(zona>0),0,1)*ss(.050,.060,ax)*ss(.690,.715,y)*(1-ss(.845,.870,y))*(~fijo);e_=Q-P
        for _ in range(60 if k=='redonda' else 12):e_=e_+(ba*.5)[:,None]*(M1@e_-e_)
        Q=P+e_
        # bajo la barbilla no puede quedar ninguno doblado: ahí cae el pliegue de la papada
        for _ in range(80):
            fb=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]);fb/=np.maximum(np.linalg.norm(fb,axis=1,keepdims=True),1e-12);ma=((fa*fb).sum(1)<.35)&(Q[F].mean(1)[:,1]<.74)&(Q[F].mean(1)[:,2]>.02)
            if not ma.any():break
            v=np.zeros(n);v[F[ma].ravel()]=1;v=np.maximum(v,.6*(M1@v>0));Q=Q+(v*.5)[:,None]*(M1@Q-Q)
    # el globo del ojo no puede asomar por la piel de alrededor
    Oj=lee('ojos')[0];oj=0
    for sg in (1,-1):
        X_=Oj[Oj[:,0]*sg>0]+np.array([sg*MU[0],MU[1],MU[2]]);s_=np.linalg.lstsq(np.c_[2*X_,np.ones(len(X_))],(X_**2).sum(1),rcond=None)[0];co=s_[:3];ro=np.sqrt(s_[3]+co@co)+.0013
        for vz in range(40):
            NQ=nor(Q,F);v=Q-co;di=np.linalg.norm(v,axis=1);ce_=(dOjo<2.8)&~fijo&(Q[:,2]>co[2])&((NQ*v).sum(1)>.35*di);ma=ce_&(di<ro+.0009)
            if vz%2==0 and vz<36:
                # los de alrededor acompañan, para que no quede un pico
                cer=ce_&(di<ro+.006);e_=Q-P;Q=Q+(cer*.35)[:,None]*(M1@e_-e_);continue
            Q[ma]=co+v[ma]/di[ma,None]*(ro+.0009);oj+=ma.sum()
        # y tampoco a través de un triángulo, entre punto y punto
        Q0_=Q.copy()
        for vz in range(25):
            NQ=nor(Q,F);cara_=((NQ*(Q-co)).sum(1)>0)&(dOjo<2.8)&(Q[:,2]>co[2]-.004);T3=F[cara_[F].all(1)&~fijo[F].all(1)];su=np.zeros(n);malo=0
            for w3 in ((.5,.5,0),(.5,0,.5),(0,.5,.5),(.34,.33,.33),(.7,.15,.15),(.15,.7,.15),(.15,.15,.7)):
                pm=sum(w_*Q[T3[:,i_]] for i_,w_ in enumerate(w3));fa_=ro-.0010-np.linalg.norm(pm-co,axis=1);b_=fa_>0;malo+=b_.sum()
                for i_ in range(3):np.maximum.at(su,T3[b_,i_],fa_[b_])
            su[fijo]=0
            if not malo:break
            v=Q-co;Q=Q+v/np.linalg.norm(v,axis=1,keepdims=True)*(su*.8)[:,None];e_=Q-Q0_;l_=np.linalg.norm(e_,axis=1);Q=Q0_+e_*np.minimum(1,.0022/np.maximum(l_,1e-9))[:,None]
        print('  quedan',malo,'vueltas',vz)
    print(' apartados del ojo',oj)
    R=Q-P;print(' dentro de la nariz',len(dentro),'metidos',met)
    d=np.array([bt.find_nearest(q)[3] for q in Q]);m=(zona>.95)&(ojo>.95);print(' distancia a la cara de Meshy mm: media %.2f, p95 %.2f'%(d[m].mean()*1e3,np.percentile(d[m],95)*1e3),' mueve máx %.1f mm'%(np.linalg.norm(R,axis=1).max()*1e3))
    fa=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);fb=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]);ca=(fa*fb).sum(1)/np.linalg.norm(fa,axis=1)/np.linalg.norm(fb,axis=1);print(' triángulos dados la vuelta',(ca<0).sum(),'casi',(ca<.3).sum())
    return P0,F0,U,N0,R[inv],dict(mu=MU,zona=zona[inv],ojo=ojo[inv],lejos=ss(.66,.92,dOjo)[inv])
if __name__=='__main__':
    for k in sys.argv[1:] or IC:
        P,F,U,N,R,x=ajusta(k);np.savez(f'{DIR}a_{k}.npz',P=P,F=F,U=U,R=R,**x)
