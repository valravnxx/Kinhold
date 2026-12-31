# Cómo cierra la mano un cabo: ángulo de cada falange y sitio de la palma por donde pasa. python3 herramientas/movimientos/agarre.py
import json,struct,numpy as np
from scipy.spatial.transform import Rotation as R
from scipy.optimize import least_squares
f=open('rec/marinero.glb','rb').read();n=struct.unpack('<I',f[12:16])[0];j=json.loads(f[20:20+n]);N={x['name']:x for x in j['nodes'] if 'name' in x}
r=1.35;F=['indice','medio','anular','menique'];g=.82
def fk(q,k,an):
    M=R.identity();p=np.array(N[f'{k}1_{q}']['translation']);P=[p]
    for i in range(3):
        x=N[f'{k}{i+1}_{q}'];M=M*R.from_quat(x['extras']['reposo'])*R.from_rotvec([np.radians(an[i]),0,0]);L=N[f'{k}{i+2}_{q}']['translation'][1] if i<2 else 2.3*(.8 if k=='menique' else 1);p=p+M.apply([0,L,0]);P.append(p)
    return P
def dist(p,c,d):v=p-c;return np.linalg.norm(v-d*(v@d))
for q in 'lr':
    s=-1 if q=='l' else 1
    def des(x):c=np.array([0,x[0],x[1]]);d=np.array([1,x[2],x[3]]);return c,d/np.linalg.norm(d),x[4:].reshape(4,3)
    def res(x):
        c,d,A=des(x);o=[]
        for i,k in enumerate(F):
            P=fk(q,k,A[i]);t=r+g
            for a,b,w in((P[0],P[1],.4),(P[1],P[2],1),(P[2],P[3],1)):o.append(w*(dist((a+b)/2,c,d)-t))
            o.append(.8*(dist(P[2],c,d)-t*1.12));o.append(.6*(dist(P[3],c,d)-t*1.05));o+=list(.004*(A[i]-[62,80,42]))
        o+=[.5*(x[1]-2.75),3*x[2],2*x[3]];return o
    x0=np.r_[11.5,2.8,0,0,np.tile([62,80,42],4)];S=least_squares(res,x0,bounds=(np.r_[8,2.5,-.35,-.25,np.tile([20,30,10],4)],np.r_[13.5,3.6,.35,.25,np.tile([95,108,75],4)]))
    c,d,A=des(S.x);print(q,'centro',c.round(2),'eje',d.round(3),'\n',A.round(0),'coste',round(S.cost,3))
    for i,k in enumerate(F):P=fk(q,k,A[i]);print(k,[round(dist((P[a]+P[a+1])/2,c,d),2) for a in range(3)],'punta',round(dist(P[3],c,d),2), 'antes',[round(dist((Q[a]+Q[a+1])/2,np.array(N['agarre_'+q]['translation']),np.array([1,0,0])),2) for Q in [fk(q,k,[b*v-e for b,e in zip({'indice':(72,95,55),'medio':(76,98,58),'anular':(78,96,58),'menique':(80,92,56)}[k],(2,6,5))]) for v in [{'indice':.8,'medio':.84,'anular':.88,'menique':.92}[k]]] for a in range(3)])
