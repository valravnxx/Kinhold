"""La carta de marear: pergamino con la costa de verdad (mapa 1728), sondas, tramas de monte y rosa. Recorte de la prueba."""
import numpy as np;from PIL import Image,ImageDraw,ImageFilter,ImageFont
from scipy.ndimage import zoom,gaussian_filter as gf,distance_transform_edt as edt,map_coordinates
H=np.fromfile('/home/claude/k2islas/H1728.f32','<f4').reshape(1300,1300)
X0,X1,Z0,Z1=-12600,900,-12700,-3950;W=1800;K=W/(X1-X0);A=int((Z1-Z0)*K);r=np.random.default_rng(3)
yy,xx=np.mgrid[0:A,0:W];h=map_coordinates(H,[((yy+.5)/K+Z0+13000)/20-.5,((xx+.5)/K+X0+13000)/20-.5],order=1,mode='nearest')
def n(e,s=0):g=np.random.default_rng(s).random((64,64));return map_coordinates(g,[(yy/e)%64,(xx/e)%64],order=1,mode='grid-wrap')
nn=n(260,1)*.5+n(90,2)*.3+n(26,3)*.2;C=np.ones((A,W,3))*np.array([233,214,171]);C*=(.90+.17*nn)[...,None];C*=(1+.02*r.normal(size=(A,W)))[...,None]
b=np.minimum.reduce([xx,yy,W-xx,A-yy]);C*=(1-.33*np.exp(-b/70.)*(.6+.8*n(60,5)))[...,None]
t=gf((h>0).astype(float),1.2)>.5;d=edt(~t);dt=edt(t);tin=np.array([72,48,30.]);tin2=np.array([58,96,112.])
def mz(m,c):
    global C
    C=C*(1-m[...,None])+c*m[...,None]
mz(np.clip(1-d/60,0,1)*(~t)*.34,tin2);mz(t*.30*(.6+.6*nn),np.array([196,165,98.]));gy,gx=np.gradient(gf(h,2.2));lz=np.clip((gx*.7+gy*.7)*.55,-1,1);mz(t*np.clip(-lz,0,1)*.55,tin);mz(t*np.clip(lz,0,1)*.28,np.array([250,236,200.]))
for k in(8,17,28):mz((~t)*np.clip(1.1-abs(d-k-1.5*(n(20,9)-.5)),0,1)*(.60-.014*k),tin2)
mz(np.clip(2.2-np.where(t,dt,d),0,1)*.92,tin)
im=Image.fromarray(C.clip(0,255).astype('u1'));dr=ImageDraw.Draw(im,'RGBA')
F='/usr/share/fonts';import glob;f=[x for x in glob.glob(F+'/**/*.ttf',recursive=True)]
cx,cy=int((-5300-X0)*K),int((-10500-Z0)*K)
for i in range(32):
    a=i*np.pi/16;dr.line([cx,cy,cx+4000*np.sin(a),cy-4000*np.cos(a)],fill=(110,70,40,34 if i%2 else 62),width=2)
for R_,l in((104,3),(96,2),(62,2)):dr.ellipse([cx-R_,cy-R_,cx+R_,cy+R_],outline=(72,48,30,210),width=l)
for i in range(16)[::-1]:
    i=(i*8+i//2*3)%16
for lv,(R_,rr) in enumerate(((66,20),(82,24),(100,30))):
    for i in range(16):
        if (lv==0 and i%2==0) or(lv==1 and i%4!=2) or(lv==2 and i%4):continue
        a=i*np.pi/8;p=lambda q,l:(cx+l*np.sin(q),cy-l*np.cos(q));g=np.pi/(16 if lv==0 else 8);dr.polygon([p(a,R_),p(a+g,rr),(cx,cy)],fill=(72,48,30,235));dr.polygon([p(a,R_),p(a-g,rr),(cx,cy)],fill=(222,190,130,255),outline=(72,48,30,235))
dr.polygon([(cx,cy-146),(cx-13,cy-112),(cx,cy-120),(cx+13,cy-112)],fill=(150,44,32,255))
# escala en km
sx,sy=int(W*.62),A-86
for i in range(4):dr.rectangle([sx+i*K*1000,sy,sx+(i+1)*K*1000,sy+12],fill=(72,48,30,230) if i%2==0 else(236,216,172,255),outline=(72,48,30,240))
dr.rectangle([24,24,W-24,A-24],outline=(72,48,30,200),width=3);dr.rectangle([34,34,W-34,A-34],outline=(72,48,30,150),width=1)
im=im.filter(ImageFilter.GaussianBlur(.5));im.save('rec/carta.webp',quality=82,method=6);im.resize((1100,int(A*1100/W))).save('capt/carta.jpg');print(W,A,X0,X1,Z0,Z1)
