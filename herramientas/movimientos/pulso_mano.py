import json,numpy as np
from scipy.spatial.transform import Rotation as Ro
D=json.load(open('/tmp/mano.json'))['el'];G=np.pi/180
NOM=['indice','medio','anular','menique'];ORD=['pulgar1','pulgar2','pulgar3']+[n+i for n in NOM for i in '123'];ORD=[o+'_r' for o in ORD]
M4=lambda a:np.array(a).reshape(4,4).T
V=np.array(D['v']);T=np.array(D['t']);B=['RightHand','RightForeArm']+ORD;W=np.zeros((len(V),len(B)))
for i,l in enumerate(D['sk']):
    for n,x in l:
        if n in B:W[i,B.index(n)]+=x
        else:W[i,0]+=x
W/=W.sum(1,keepdims=True);INV={b:M4(D['inv'][b]) for b in B};Vh=np.c_[V,np.ones(len(V))];PRE=[(INV[b]@Vh.T).T for b in B]
REP={o:np.array(D['h'][o]['rep'] or D['h'][o]['q']) for o in ORD};POS={o:np.array(D['h'][o]['pos']) for o in ORD}
fa=D['h']['RightHand'];mF=np.eye(4);mF[:3,:3]=Ro.from_quat(fa['q']).as_matrix();mF[:3,3]=fa['pos'];FA=np.linalg.inv(mF)
def pose(q):
    """q: dict hueso -> cuaternión local. Devuelve vértices en las medidas de la mano (cm) y las matrices"""
    MA={'RightHand':np.eye(4),'RightForeArm':FA}
    for o in ORD:
        pa=D['h'][o]['pa'];m=np.eye(4);m[:3,:3]=Ro.from_quat(q[o]).as_matrix();m[:3,3]=POS[o];MA[o]=MA[pa]@m
    P=sum(W[:,k:k+1]*(MA[b]@PRE[k].T).T for k,b in enumerate(B));return P[:,:3],MA
def dedos(ang,pu,abd=(0,0,0,0)):
    """ang: 12 grados, giro en X local; pu: 3 rotvec sobre el reposo (grados); abd: separación del primer nudillo, en Z"""
    q={}
    for i,n in enumerate(NOM):
        for k in range(3):
            o=f'{n}{k+1}_r';r=Ro.from_quat(REP[o])
            if k==0:r=r*Ro.from_euler('z',abd[i]*G)
            q[o]=(r*Ro.from_euler('x',ang[i*3+k]*G)).as_quat()
    for k in range(3):o=f'pulgar{k+1}_r';q[o]=(Ro.from_quat(REP[o])*Ro.from_rotvec(np.array(pu[k])*G)).as_quat()
    return q
if __name__=='__main__':
    print({o:D['h'][o]['rep'] is not None for o in ORD[:4]},D['h']['pulgar1_r']['pa'])
    for a in(0,50):
        P,M=pose(dedos([a]*12,[(0,0,0)]*3));print(a,P.min(0).round(1),P.max(0).round(1),{o:M[o][:3,3].round(1).tolist() for o in['pulgar1_r','pulgar2_r','pulgar3_r','indice1_r','indice3_r','menique1_r','menique3_r']})
    print(Ro.from_quat(fa['q']).as_euler('xyz',degrees=True))
