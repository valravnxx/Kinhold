"""Suelo y plantas de alrededor de un puerto nuevo, sacados del mapa del juego (rec/mundo y rec/mundo.bin). python3 arte/puerto/suelo.py G <carpeta de salida>
Escribe terreno_<ID>.bin y puerto_<ID>.json en el formato de siempre; después, arte/pueblo/datos.py cose encima el suelo del pueblo."""
import sys,json,struct,numpy as np
from scipy.ndimage import map_coordinates
ID,SAL=sys.argv[1:3];PT=dict(G=dict(x=-645.3,z=4325.7,rumbo=np.radians(20),sem=41),C=dict(x=3037.,z=-21060.,rumbo=np.radians(-90),sem=43),K=dict(x=-8208.,z=10494.5,rumbo=np.radians(180),sem=47),S=dict(x=8255.,z=-8090.,rumbo=np.radians(76),sem=53),T=dict(x=18559.,z=822.,rumbo=np.radians(-15),sem=59),V=dict(x=8340.,z=2867.,rumbo=0.,sem=61),B=dict(x=18590.,z=-8066.,rumbo=0.,sem=67))[ID];OX,OZ=PT['x'],PT['z'];cr,sr=np.cos(PT['rumbo']),np.sin(PT['rumbo'])
X0,Z0,L,F=-15200,-34200,67,17
def suma(u,n,lado):
    b=u[:n*lado*lado].astype(int)|u[n*lado*lado:2*n*lado*lado].astype(int)<<8;d=((b>>1)^-(b&1)).reshape(n,lado,lado);d[:,:,0]=np.cumsum(d[:,:,0],1);return np.cumsum(d,2)
# altura a 8 m y bosque a 32 m, en una ventana de 3 km alrededor
N=384;i0=int((OX-1536-X0)//8);j0=int((OZ-1536-Z0)//8);H=np.full((N,N),-8.);D=np.zeros((N//4+1,N//4+1))
for a in range(i0//512,(i0+N)//512+1):
    for b in range(j0//512,(j0+N)//512+1):
        try:u=np.fromfile(f'rec/mundo/{a}_{b}.bin','u1')
        except FileNotFoundError:continue
        n=int(u[0]);q=suma(u[1+n:],n,L)
        for k,t in enumerate(u[1:1+n].astype(int)):
            I=a*512+(t%8)*64-i0;J=b*512+(t//8)*64-j0
            for r in range(64):
                if 0<=J+r<N:
                    c0,c1=max(0,-I),min(64,N-I)
                    if c1>c0:H[J+r,I+c0:I+c1]=q[k,r+1,1+c0:1+c1]/10
u=np.fromfile('rec/mundo.bin','u1');n=int(np.frombuffer(u[:4].tobytes(),'<u4')[0]);T=u[4:4+2*n].reshape(-1,2).astype(int);B=u[4+2*n+n*F*F*2:].reshape(n,F,F)
i4,j4=i0//4,j0//4
for k,(a,b) in enumerate(T):
    I,J=a*16-i4,b*16-j4
    for r in range(17):
        for c in range(17):
            if 0<=J+r<D.shape[0] and 0<=I+c<D.shape[1]:D[J+r,I+c]=B[k,r,c]/255
A=np.asarray;ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));NG=np.random.default_rng(7).random((64,64))
def ruido(x,z,e):return map_coordinates(NG,[(A(z)/e)%64,(A(x)/e)%64],order=1,mode='grid-wrap')
def fb(x,z,e):return ruido(x,z,e)*.5+ruido(x+31,z+7,e/2.1)*.28+ruido(x+5,z+53,e/4.3)*.15+ruido(x+17,z+3,e/9)*.07
mu=lambda x,z:(OX+cr*x+sr*z,OZ-sr*x+cr*z)
def alto(x,z):
    x,z=np.broadcast_arrays(np.atleast_1d(A(x,float)),np.atleast_1d(A(z,float)));wx,wz=mu(x,z);h=map_coordinates(H,[(wz-Z0)/8-j0,(wx-X0)/8-i0],order=3,mode='nearest');return h+(fb(x,z,22)-.5)*np.clip(h,0,14)*.10
def bosque(x,z):
    wx,wz=mu(A(x,float),A(z,float));return map_coordinates(D,[(wz-Z0)/32-j4,(wx-X0)/32-i4],order=1,mode='nearest')
def lineas(c,l,fino,grueso,d):
    o=[0.]
    while o[-1]<l:o.append(o[-1]+np.interp(max(o[-1]-c,0),[0,d],[fino,grueso]))
    return A(o)
xp=lineas(170,560,4.,16,300);xs=np.r_[-xp[:0:-1],xp];zs=np.r_[-lineas(190,640,4.,16,300)[:0:-1],lineas(130,165,4.,16,300)];XX,ZZ=np.meshgrid(xs,zs);YY=alto(XX,ZZ);n0,m0=XX.shape
e=2.;gx=(alto(XX+e,ZZ)-alto(XX-e,ZZ))/(2*e);gz=(alto(XX,ZZ+e)-alto(XX,ZZ-e))/(2*e);NN=np.stack([-gx,np.ones_like(gx),-gz],-1);NN/=np.linalg.norm(NN,axis=-1,keepdims=True);pen=np.hypot(gx,gz)
q=fb(XX,ZZ,46);roca=ss(.50,.85,pen+(q-.5)*.5)*ss(2,6,YY);arena=(1-ss(1.15,2.4,YY+(q-.5)*1.6))*(1-roca)
rg=lambda h:(lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4))(A([int(h[i:i+2],16)/255 for i in(1,3,5)]));mz=lambda a,b,k:a*(1-k[...,None])+b*k[...,None]
c=mz(rg('#6f7f3c'),rg('#949a4c'),ss(.35,.65,fb(XX,ZZ,60)));c=mz(c,rg('#4f692f'),ss(.52,.72,fb(XX+90,ZZ,31))*.6);c=mz(c,rg('#a99a5c'),ss(.45,.70,fb(XX,ZZ+40,85))*.8);c=mz(c,rg('#a08c70'),roca);c=mz(c,rg('#d9be88'),arena);c=mz(c,rg('#8b7a5c'),ss(.25,-.4,YY))
PE=np.stack([roca,arena,0*roca,0*roca+1],-1);ID_=lambda j,i:j*m0+i;tri=[]
for j in range(n0-1):
    for i in range(m0-1):
        pass
        tri+=[(ID_(j,i),ID_(j+1,i),ID_(j+1,i+1)),(ID_(j,i),ID_(j+1,i+1),ID_(j,i+1))]
tri=A(tri);us=np.unique(tri);re=np.full(n0*m0,-1);re[us]=np.arange(len(us));tri=re[tri];V=np.stack([XX,YY,ZZ],-1).reshape(-1,3)[us]
b=struct.pack('<II',len(us),len(tri))+V.astype('<f4').tobytes()+np.round(NN.reshape(-1,3)[us]*127).astype('i1').tobytes()+np.round(np.sqrt(np.clip(c.reshape(-1,3)[us],0,1))*255).astype('u1').tobytes()+np.round(PE.reshape(-1,4)[us]*255).astype('u1').tobytes();b+=b'\0'*(-len(b)&3)+tri.astype('<u4').tobytes();open(f'{SAL}/terreno_{ID}.bin','wb').write(b)
print('puntos',len(us),'triángulos',len(tri),'altura',V[:,1].min().round(1),V[:,1].max().round(1),'orilla en el pie',alto(0,-2),alto(0,60))
rn=np.random.default_rng(PT['sem']);VE=dict(palmera=[],arbol=[],mata=[],roca=[])
for z in np.arange(-590,125,9.):
    for x in np.arange(-510,511,9.):
        a,b_=x+rn.random()*8,z+rn.random()*8;h=float(alto(a,b_)[0]);r,k,g=rn.random(3)
        if h<-.9:continue
        d=float(bosque([a],[b_])[0]);p=float(np.hypot(alto(a+3,b_)-alto(a-3,b_),alto(a,b_+3)-alto(a,b_-3))[0]/6);o=lambda s,y=0:[round(a,2),round(h+y,2),round(b_,2),round(s,2),round(g*6.283,2)]
        if (p>.5 and h<14 and r<.22) or (h<1.4 and r<.03):VE['roca'].append(o(.5+k*k*1.6))
        elif 1.7<h<9 and p<.3 and r<.07:VE['palmera'].append(o(.95+k*.6))
        elif h>2.6 and p<.75 and d>.12 and r<(.55 if d>.24 else .28):VE['arbol'].append(o(.8+k*.55))
        elif h>1.9 and p<.8 and r<.20:VE['mata'].append(o(.7+k*.7))
print({k:len(v) for k,v in VE.items()});json.dump(dict(x=OX,z=OZ,rumbo=PT['rumbo'],veg=VE,cajas=[],circ=[],norays=[],faroles=[]),open(f'{SAL}/puerto_{ID}.json','w'))
