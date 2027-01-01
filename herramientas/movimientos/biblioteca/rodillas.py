"""Las rodillas: doblan como una bisagra. El muslo y la espinilla giran lo mismo sobre sí, y se elige hacia dónde apunta la rodilla sin forzar ni la cadera ni el tobillo."""
from pasa import *
X_=np.array([1.,0,0]);Zr=np.array([0,0,1.])
def torsion(Q,ax):
    """grados que gira Q sobre ax (parte de torsión)"""
    q=Ro.from_matrix(Q).as_quat();s=q[:3]@U(ax);g=np.degrees(2*np.arctan2(s,q[3]));return (g+180)%360-180
def base(o,S):
    """la pierna sin doblar hacia ningún lado: u, cadera-tobillo; e0,e1, el plano en que puede girar la rodilla; r,h, su radio y su altura"""
    H,K,T=(o['pos'][S+x] for x in('UpLeg','Leg','Foot'));u=U(T-H);a=K-H;h=a@u;r=np.linalg.norm(a-h*u);M=giro(np.array([0,-1.,0]),np.linalg.solve(o['D']['Hips'],u));e0=o['D']['Hips']@M@Zr;e0=U(e0-u*(e0@u));e1=np.cross(u,e0);return H,T,u,h,r,e0,e1
def angulo(o,S):
    H,T,u,h,r,e0,e1=base(o,S);K=o['pos'][S+'Leg'];a=K-H-h*u
    if r<.02:a=o['D'][S+'UpLeg']@Zr;a=a-u*(a@u)
    return np.degrees(np.arctan2(a@e1,a@e0))
def pon(o,S,g):
    """la rodilla hacia g grados (0: al frente de la cadera); devuelve los giros del muslo, la espinilla y el sitio de la rodilla"""
    H,T,u,h,r,e0,e1=base(o,S);g=np.radians(g);p=e0*np.cos(g)+e1*np.sin(g);K=H+h*u+r*p;n=np.cross(p,u);v1,v2=B[S+'Leg']-B[S+'UpLeg'],B[S+'Foot']-B[S+'Leg']
    return marco(K-H,n)@marco(v1,X_).T,marco(T-K,n)@marco(v2,X_).T,K
def mide(o,S,D1,D2):
    cad=torsion(o['D']['Hips'].T@D1,B[S+'Leg']-B[S+'UpLeg']);rod=torsion(D1.T@D2,B[S+'Foot']-B[S+'Leg']);tob=torsion(D2.T@o['D'][S+'Foot'],B[S+'Foot']-B[S+'Leg']);return cad,rod,tob
def tabla(nom,O,c=6):
    for S in('Left','Right'):
        M=np.array([mide(o,S,o['D'][S+'UpLeg'],o['D'][S+'Leg']) for o in O]);N=[];A=[]
        for o in O:
            a=angulo(o,S);A.append(a);d1,d2,_=pon(o,S,a);N.append(mide(o,S,d1,d2))
        N=np.array(N);print(nom,S,'| torsión cadera',M[::c,0].round().astype(int),'\n   rodilla',M[::c,1].round().astype(int),'\n   tobillo',M[::c,2].round().astype(int),'\n   rumbo de la rodilla',np.array(A)[::c].round().astype(int),'\n   en bisagra: cadera',N[::c,0].round().astype(int),'\n   tobillo',N[::c,2].round().astype(int))
def arregla(O,ini=None,fin_=None,bucle=False,lc=35.,lt=22.,pie=18.,abre=0.):
    """ini, fin_: posturas con las que tiene que casar. pie: lo que pase de estos grados en el tobillo lo gira el pie, poco a poco"""
    from scipy.ndimage import gaussian_filter1d as gf
    G=np.arange(-100,101,2.5);sal={}
    for S,s in(('Left',1),('Right',-1)):
        C=[]
        for o in O:
            lat=o['D']['Hips']@X_;lat=U(lat*[1,0,1])
            a0=angulo(o,S);f=[]
            for g in G:
                d1,d2,K=pon(o,S,g);c,_,t=mide(o,S,d1,d2);ot=o['pos'][('Right' if s>0 else 'Left')+'Leg'];x=(o['D']['Hips'].T@(K-o['pos']['Hips']))[0]*s
                suel=max(0,SUELO+.045-K[1]);f.append((c/lc)**2+(t/lt)**2+.15*(min(abs((g-a0+180)%360-180),60)/30)**2+(suel/.015)**2+(max(0,.06-x)/.03)**2+(max(0,((o['pos'][S+'Foot']-K)@lat)*s-.03)/.05)**2)
            C.append(f)
        C=np.array(C)
        for o,k in((ini,0),(fin_,-1)):
            if o is not None:a=angulo(o,S);C[k]=((G-a)/2.)**2*10
        if bucle:n0=len(C)-1;C=np.concatenate([C[:-1]]*3+[C[:1]])
        P=(G[:,None]-G[None,:])**2/14.;V=C[0];W=[]
        for c in C[1:]:
            q=V[None,:]+P;k=q.argmin(1);W.append(k);V=c+q.min(1)
        k=int(V.argmin());r=[k]
        for w in W[::-1]:k=int(w[k]);r.append(k)
        A=G[np.array(r[::-1])];A=gf(A,2.2,mode='nearest')
        if bucle:A=A[n0:2*n0+1]
        n=len(A);w=np.clip(np.arange(n)/8,0,1);w=w*w*(3-2*w)
        if ini is not None:A=A*w+angulo(ini,S)*(1-w)
        if fin_ is not None:A=A*w[::-1]+angulo(fin_,S)*(1-w[::-1])
        ex=[]
        for o,g in zip(O,A):
            d1,d2,K=pon(o,S,g);t=mide(o,S,d1,d2)[2];ex.append(np.sign(t)*max(0,abs(t)-pie));o['n_'+S]=(d1,d2,K)
        ex=gf(np.array(ex),3.,mode='wrap' if bucle else 'nearest')
        for o,e in zip(O,ex):
            d1,d2,K=o.pop('n_'+S);o['D'][S+'UpLeg'],o['D'][S+'Leg']=d1,d2;ax=d2@U(B[S+'Foot']-B[S+'Leg']);y=Ro.from_rotvec(np.array([0,1.,0])*np.sign(ax[1])*np.radians(-e)*abs(ax[1])).as_matrix()
            for h in(S+'Foot',S+'ToeBase'):o['D'][h]=y@o['D'][h]
            o['pos'][S+'Leg']=K;cola(o,S+'UpLeg')
        sal[S]=(A,ex)
    return sal
def flexion(o,S,K=None):
    sh=U(o['pos'][S+'Foot']-o['pos'][S+'Leg']);r0=U(B[S+'Foot']-B[S+'Leg']);f=o['D'][S+'Foot']@Zr
    return np.degrees(np.arccos(np.clip(Zr@-r0,-1,1))-np.arccos(np.clip(f@-sh,-1,1)))
def apoya(O,W,tope=34.,pies=('Left','Right'),fps=30,puntas=True):
    """los pies que cargan: la punta en la cubierta y el talón, arriba lo que haga falta para que el tobillo no doble más de «tope». W: en qué proporción, cuadro a cuadro"""
    from scipy.ndimage import gaussian_filter1d as gf
    for S in pies:
        v=B[S+'ToeBase']-B[S+'Foot'];P=np.array([o['pos'][S+'ToeBase'] for o in O]);vel=np.linalg.norm(np.gradient(gf(P,1.5,axis=0),axis=0)[:,[0,2]],axis=1)*fps;mv=gf(np.clip((vel-.12)/.5,0,1),2.)
        yaw=np.unwrap([np.arctan2(*(o['D'][S+'Foot']@Zr)[[0,2]]) for o in O]);tal=np.zeros(len(O));D0=[o['D'][S+'Foot'].copy() for o in O];T0=[o['D'][S+'ToeBase'].copy() for o in O];A0=[o['pos'][S+'Foot'].copy() for o in O]
        for it in range(7):
            ex=[]
            for i,o in enumerate(O):
                w=W[i];Y=Ro.from_euler('y',yaw[i]).as_matrix()
                if puntas:pl=Y@Ro.from_rotvec(X_*np.radians(tal[i])).as_matrix();tp=P[i].copy();tp[1]=SUELO+.022+.045*mv[i]
                else:pl=Ro.from_rotvec(Y@X_*np.radians(tal[i])).as_matrix()@D0[i];tp=P[i].copy()
                r=Ro.from_matrix(D0[i]);o['D'][S+'Foot']=(r*Ro.from_rotvec((r.inv()*Ro.from_matrix(pl)).as_rotvec()*w)).as_matrix()
                pu=Y if puntas else T0[i];r=Ro.from_matrix(T0[i]);o['D'][S+'ToeBase']=(r*Ro.from_rotvec((r.inv()*Ro.from_matrix(pu)).as_rotvec()*w)).as_matrix()
                o['pie']={q:o['pos'][q+'Foot'].copy() for q in('Left','Right')};o['pie'][S]=A0[i]*(1-w)+(tp-pl@v)*w;F=o['D'][S+'Foot'].copy();T=o['D'][S+'ToeBase'].copy();miembro(o,S+'UpLeg',S+'Leg',S+'Foot',o['pie'][S],o['D'][S+'UpLeg']@Zr);o['D'][S+'Foot'],o['D'][S+'ToeBase']=F,T;cola(o,S+'UpLeg');ex.append(flexion(o,S)-tope)
            tal=np.clip(gf(tal+np.array(ex)*.8,2.5),0,60)
