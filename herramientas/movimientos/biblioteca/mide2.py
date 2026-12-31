from pasa import *;import json,sys
def lee(n):return json.load(open(f'pr/clip_{n}.json'))
def fk(c):
    N=len(c['t']);out=[];Q={h:np.array(v).reshape(-1,4) for h,v in c['q'].items()};P=np.array(c['p']).reshape(-1,3)/100
    rel={n:BR[PAD[n]].inv().apply(B[n]-B[PAD[n]]) for n in MAPA if PAD[n] in B}
    for k in range(N):
        R={};p={}
        for i in m.ord:
            n=m.nom[i]
            if n not in MAPA:continue
            if n=='Hips':R[n]=Ro.from_quat(Q[n][k]);p[n]=P[k]
            else:a=PAD[n];R[n]=R[a]*Ro.from_quat(Q[n][k]);p[n]=p[a]+R[a].apply(rel[n])
        out.append((R,p))
    return out
if __name__=='__main__':
    for n in('walk','llevar_saco'):
        c=lee(n);F=fk(c);dt=c['dur']/(len(F)-1);V=[];
        for S in('Left','Right'):
            b=np.array([p[S+'ToeBase'] for _,p in F]);v=np.gradient(b,dt,axis=0);on=(b[:,1]<b[:,1].min()+.012);V+=list(v[on,2])
        V=np.array(V);print(n,'velocidad m/s',-np.median(V).round(3),'dispersión',np.percentile(V,[10,50,90]).round(2),'cierre del ciclo',max(np.degrees((F[0][0][h].inv()*F[-1][0][h]).magnitude()) for h in MAPA).round(2),'grados')
    for n in('walk','llevar_saco','recoger_saco','jarro'):
        F=fk(lee(n));tw=[];fl=[]
        for R,p in F:
            for S in('Left','Right'):
                a=(BR[S+'Hand'].inv().apply(U(B[S+'Hand']-B[S+'ForeArm'])));rr=BR[S+'ForeArm'].inv()*BR[S+'Hand'];d=(rr.inv()*(R[S+'ForeArm'].inv()*R[S+'Hand']));q=d.as_quat();tw.append(np.degrees(2*np.arctan2(q[:3]@a,q[3])))
                fl.append(np.degrees(d.magnitude()))
        tw=(np.array(tw)+180)%360-180;print(n,'giro de muñeca máx',abs(tw).max().round(0))
