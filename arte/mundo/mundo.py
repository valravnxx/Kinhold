"""Del terreno a 8 m (teselas.mjs) a lo que lee el juego: rec/mundo/<i>_<j>.bin (hojas de 4 km), rec/mundo.bin (todo a 32 m), rec/costa.png y src/logica/costa.bin.gz.
python3 mundo.py <carpeta con teselas.json y t0..t3.bin> <costa.bin.gz de antes, para que A y D no cambien ni un metro>"""
import numpy as np,json,sys,gzip,os,glob
from scipy import ndimage as nd
from PIL import Image
DE,VIEJA=sys.argv[1:3];K='/home/claude/k/';X0,Z0,AN,AL=-15200,-34200,72000,60000;L=67
T=json.load(open(DE+'/teselas.json'));dt=np.dtype([('h','<f4'),('d','u1')]);H=np.zeros((len(T),L,L),'f4');D=np.zeros((len(T),L,L),'u1')
for q in range(4):a=np.fromfile(f'{DE}/t{q}.bin',dt).reshape(-1,L,L);H[q::4]=a['h'];D[q::4]=a['d']
Q=np.clip(np.round(H*10),-80,32000).astype('<i2')
# hojas: teselas que tienen, y sus alturas en diferencias (bajo y alto por separado: comprime el doble)
os.makedirs(K+'rec/mundo',exist_ok=True);[os.remove(f) for f in glob.glob(K+'rec/mundo/*')];hojas={}
for n,(i,j) in enumerate(T):hojas.setdefault((i//8,j//8),[]).append(n)
def dif(a):
    a=a.astype('i4');b=a.copy();b[:,:,1:]-=a[:,:,:-1];b[:,1:,0]-=a[:,:-1,0];z=((b<<1)^(b>>31)).astype('<u2');return (z&255).astype('u1').tobytes()+(z>>8).astype('u1').tobytes()
tot=0
for (i,j),l in sorted(hojas.items()):b=np.array([len(l)]+[(T[n][0]%8)+(T[n][1]%8)*8 for n in l],'u1').tobytes()+dif(Q[l]);open(f'{K}rec/mundo/{i}_{j}.bin','wb').write(b);tot+=len(gzip.compress(b,9))
s=slice(1,66,4);l=Q[:,s,s];d=D[:,s,s];b=np.array([len(T)],'<u4').tobytes()+np.array(T,'u1').tobytes()+dif(l)+d.tobytes();open(K+'rec/mundo.bin','wb').write(b);print('teselas',len(T),'hojas',len(hojas),'KB finas',tot//1024,'KB lejos',len(gzip.compress(b,9))//1024)
# costa: metros a tierra (negativo dentro), 50 m por casilla
E=16;M=np.zeros((AL//E+40,AN//E+40),bool)
for n,(i,j) in enumerate(T):M[j*32:j*32+33,i*32:i*32+33]=H[n,1:66:2,1:66:2]>0
f,g=nd.distance_transform_edt(~M)*E,nd.distance_transform_edt(M)*E;S=np.where(M,-g+E/2,f-E/2).astype('f4');W,A=AN//50,AL//50;v,u=np.mgrid[0:A,0:W]*50.+25;c=nd.map_coordinates(S,[v/E,u/E],order=1)
# alrededor de A y D, la costa de siempre: solo cuentan sus islas en la rejilla vieja; las nuevas se suman
o=np.frombuffer(gzip.open(VIEJA).read(),'u1').reshape(520,520)*2.-60;lab,_=nd.label(o<0);i0,j0=(-13000-X0)//50,(-13000-Z0)//50;ce=lambda x,z:lab[int((z+13000)/50),int((x+13000)/50)]
ad=[];
for x,z in((-8900,-8306),(-2790,-6300)):
    k=ce(x,z);assert k,(x,z);ad.append(k)
_,ix=nd.distance_transform_edt(lab==0,return_indices=True);due=lab[ix[0],ix[1]];mia=np.isin(due,ad)&(o<450)
nue=np.zeros_like(M);nue[:]=M;yy,xx=np.mgrid[:M.shape[0],:M.shape[1]]*E;wx,wz=xx+X0,yy+Z0;pa=(np.clip((wz+13000)//50,0,519).astype(int),np.clip((wx+13000)//50,0,519).astype(int));den=(wx>-13000)&(wx<13000)&(wz>-13000)&(wz<13000);nue&=~(den&nd.binary_dilation(np.isin(lab,ad),iterations=3)[pa])
otra=nd.map_coordinates((nd.distance_transform_edt(~nue)*E-E/2).astype('f4'),[v/E,u/E],order=1);r=(slice(j0,j0+520),slice(i0,i0+520));sub=c[r].copy();x=np.where(mia,np.minimum(o,otra[r]),sub);dif_=np.abs(x-sub)[mia&(o<400)];c[r]=x;k_=mia&(o<300)&(o>-40);print('vieja menos recalculada, m: mediana',np.median((x-sub)[k_]),'dispersion',np.abs((x-sub)[k_]-np.median((x-sub)[k_])).mean())
B=np.clip(np.round((c+60)/2),0,255).astype('u1');ig=(B[r]==np.round((o+60)/2))[mia];print('casillas de A y D iguales que antes: %.3f %% de %d'%(100*ig.mean(),ig.size));Image.fromarray(B).save(K+'rec/costa.png',optimize=True);open(K+'src/logica/costa.bin.gz','wb').write(gzip.compress(B.tobytes(),9,mtime=0));print(B.shape,os.path.getsize(K+'rec/costa.png'))
