"""La carta de marear del mundo entero: rec/carta.webp (general, con marco, rosa y escala) y rec/carta/<i>_<j>.webp (25 hojas de 14,4 x 12 km a 10 m por píxel, para el aumento).
python3 carta.py <carpeta con teselas.json y t0..t3.bin>"""
import numpy as np,json,sys,os
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,map_coordinates
DE=sys.argv[1];K='/home/claude/k/rec/';X0,Z0=-15200,-34200;T=json.load(open(DE+'/teselas.json'));dt=np.dtype([('h','<f4'),('d','u1')]);H=np.full((7500+80,9000+80),-30.,'f4');B=np.zeros(H.shape,'u1')
for q in range(4):
    a=np.fromfile(f'{DE}/t{q}.bin',dt).reshape(-1,67,67)
    for (i,j),t in zip(T[q::4],a):
        s=(slice(j*64,min(j*64+65,H.shape[0])),slice(i*64,min(i*64+65,H.shape[1])));n=(s[0].stop-s[0].start,s[1].stop-s[1].start);H[s]=t['h'][1:1+n[0],1:1+n[1]];B[s]=t['d'][1:1+n[0],1:1+n[1]]
NO=[np.random.default_rng(s).random((64,64)) for s in range(12)]
def hoja(x0,z0,W,A,m,e):
    """x0, z0: esquina (m del juego). m: metros por píxel. e: grosor del dibujo"""
    P=40;yy,xx=np.mgrid[-P:A+P,-P:W+P];wx,wz=x0+(xx+.5)*m,z0+(yy+.5)*m;s=max(1.,m/8/2);src=H if s<=1 else gf(H,s);h=map_coordinates(src,[(wz-Z0)/8,(wx-X0)/8],order=1,mode='constant',cval=-30.);bo=map_coordinates(B if s<=1 else gf(B.astype('f4'),s),[(wz-Z0)/8,(wx-X0)/8],order=1)/255.
    n=lambda l,k:map_coordinates(NO[k],[(wz/m/l)%64,(wx/m/l)%64],order=1,mode='grid-wrap');nn=n(260,1)*.5+n(90,2)*.3+n(26,3)*.2;C=np.ones(h.shape+(3,))*np.array([233,214,171]);C*=(.90+.17*nn)[...,None];C*=(1+.02*np.random.default_rng(3).normal(size=h.shape))[...,None]
    t=gf((h>0).astype(float),.8*e)>.5;d=edt(~t) if t.any() else np.full(t.shape,1e4);de=edt(t);tin=np.array([72,48,30.]);tin2=np.array([58,96,112.])
    def mz(k,c):C[:]=C*(1-k[...,None])+c*k[...,None]
    mz(np.clip(1-d/(46*e),0,1)*(~t)*.34,tin2);mz(t*.34*(.6+.6*nn),np.array([196,165,98.]));mz(t*np.clip((bo-.12)*2.4,0,1)*.34*(.6+.8*n(7*e,6)),np.array([92,104,52.]))
    g=gf(h,1.6*e);gy,gx=np.gradient(g,m);lz=np.clip((gx+gy)*2.1,-1,1);mz(t*np.clip(-lz,0,1)*.60,tin);mz(t*np.clip(lz,0,1)*.32,np.array([250,236,200.]))
    for k in(7,15,25):mz((~t)*np.clip(1.1-abs(d/e-k-1.5*(n(20*e,9)-.5)),0,1)*(.60-.015*k),tin2)
    mz(np.clip(1.6*e+.5-np.where(t,de,d),0,1)*.92,tin);return C[P:-P,P:-P]
def guarda(C,f,q):im=Image.fromarray(C.clip(0,255).astype('u1'));im.filter(ImageFilter.GaussianBlur(.4)).save(f,quality=q,method=6);return os.path.getsize(f)
os.makedirs(K+'carta',exist_ok=True);tot=0
for j in range(5):
    for i in range(5):tot+=guarda(hoja(X0+i*14400,Z0+j*12000,1440,1200,10.,1.5),f'{K}carta/{i}_{j}.webp',72)
# la general: con aire a los lados para que llene la mesa (101,8 x 66 km, la misma forma que la ventana)
W,A=2400,1556;m=66000/A;GX=X0+36000-W*m/2;C=hoja(GX,Z0-3000,W,A,m,1.0);yy,xx=np.mgrid[:A,:W];b=np.minimum.reduce([xx,yy,W-xx,A-yy]);C*=(1-.33*np.exp(-b/70.))[...,None];im=Image.fromarray(C.clip(0,255).astype('u1'));dr=ImageDraw.Draw(im,'RGBA');cx,cy=205,A-250
for i in range(32):a=i*np.pi/16;dr.line([cx,cy,cx+4000*np.sin(a),cy-4000*np.cos(a)],fill=(110,70,40,20 if i%2 else 40),width=1)
for R_,l in((104,3),(96,2),(62,2)):dr.ellipse([cx-R_,cy-R_,cx+R_,cy+R_],outline=(72,48,30,210),width=l)
for lv,(R_,rr) in enumerate(((66,20),(82,24),(100,30))):
    for i in range(16):
        if (lv==0 and i%2==0) or(lv==1 and i%4!=2) or(lv==2 and i%4):continue
        a=i*np.pi/8;p=lambda q,l:(cx+l*np.sin(q),cy-l*np.cos(q));g=np.pi/(16 if lv==0 else 8);dr.polygon([p(a,R_),p(a+g,rr),(cx,cy)],fill=(72,48,30,235));dr.polygon([p(a,R_),p(a-g,rr),(cx,cy)],fill=(222,190,130,255),outline=(72,48,30,235))
dr.polygon([(cx,cy-146),(cx-13,cy-112),(cx,cy-120),(cx+13,cy-112)],fill=(150,44,32,255));dr.rectangle([22,22,W-22,A-22],outline=(72,48,30,200),width=3);dr.rectangle([32,32,W-32,A-32],outline=(72,48,30,150),width=1)
im.filter(ImageFilter.GaussianBlur(.4)).save(K+'carta.webp',quality=84,method=6);print('hojas KB',tot//1024,'general KB',os.path.getsize(K+'carta.webp')//1024,'GX',GX,'ancho',W*m)
