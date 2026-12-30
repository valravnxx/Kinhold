"""Texturas pintadas propias de Kinhold 2: cada capa se hace a pinceladas (con sus cerdas) y se repite sin costura.
RGB: multiplica el color de la pieza (128 = igual). A: relieve de la pincelada (para que la luz la note)."""
import numpy as np,sys
from PIL import Image
S=512
def ruido(r,fx,fy,oct=4):
    o=np.zeros((S,S));a=1.;t=0
    for k in range(oct):
        gx,gy=max(1,int(fx*2**k)),max(1,int(fy*2**k))
        if gx>S or gy>S:break
        g=r.random((gy,gx));y=np.arange(S)/S*gy;x=np.arange(S)/S*gx;i=y.astype(int);j=x.astype(int);u=y-i;v=x-j;u=u*u*(3-2*u);v=v*v*(3-2*v)
        A=g[i%gy][:,j%gx];B=g[i%gy][:,(j+1)%gx];C=g[(i+1)%gy][:,j%gx];D=g[(i+1)%gy][:,(j+1)%gx];q=(A*(1-v)+B*v)*(1-u)[:,None]+(C*(1-v)+D*v)*u[:,None];o+=q*a;t+=a;a*=.5
    return o/t
def pincel(T,r,n,L,W,ang,dang,val,op,tinte=.0):
    """n pinceladas de largo L y ancho W (px); val: función que da el tono"""
    for _ in range(n):
        l=L*r.uniform(.6,1.4)/2;w=W*r.uniform(.6,1.4)/2;a=ang+r.normal(0,dang);cx,cy=r.random(2)*S;R=int(np.hypot(l,w))+3
        yy,xx=np.mgrid[-R:R+1,-R:R+1];c,s=np.cos(a),np.sin(a);u=(xx*c+yy*s)/l;v=(-xx*s+yy*c)/w
        cur=r.normal(0,.18);v=v+cur*(u*u-.3)
        nb=max(3,int(w*1.3));ce=r.random(nb+2);cerda=np.interp((v+1)/2*nb,np.arange(nb+2),ce)
        m=np.clip((1-np.abs(v))*w*.7,0,1)*np.clip((1-np.abs(u)+(cerda-.5)*.35)*l*.35,0,1)*(.55+.45*cerda)*op
        iy=(yy+int(cy))%S;ix=(xx+int(cx))%S;t=val(r,int(cy),int(cx));t3=t*(1+r.normal(0,tinte,3)) if tinte else np.full(3,t)
        for k in range(3):T[iy,ix,k]=T[iy,ix,k]*(1-m)+t3[k]*m
        h=(.5+.35*(cerda-.5)+.25*(1-np.abs(v)));T[iy,ix,3]=T[iy,ix,3]*(1-m)+h*m
def base(v=1.):T=np.full((S,S,4),v);T[...,3]=.5;return T
def capa(i,seed):
    r=np.random.default_rng(seed);T=base()
    if i==0:   # madera: veta a lo largo (x), vetas oscuras y nudos
        g=ruido(r,2,22,3);yy=np.arange(S)[:,None]/S;w=ruido(r,3,3,3)
        # nudos: la veta se abre alrededor
        warp=np.zeros((S,S))
        for _ in range(3):
            cx,cy=r.random(2)*S;X=(np.arange(S)[None]-cx+S/2)%S-S/2;Y=(np.arange(S)[:,None]-cy+S/2)%S-S/2;d=np.exp(-(X/46)**2-(Y/16)**2);warp+=np.sign(Y)*d*.05;T[...,:3]*=(1-.45*np.exp(-(X/9)**2-(Y/6)**2))[...,None]
        fr=(yy+warp+.035*w)*26;v=.5+.5*np.sin(2*np.pi*fr);T[...,:3]*=(1.04-.16*v**3-.16*(g-.5))[...,None]
        pincel(T,r,900,150,7,0,.03,lambda r,y,x:float(np.clip(1.+.17*r.normal(),.62,1.32)),.5,.025);pincel(T,r,170,170,2.2,0,.02,lambda r,y,x:r.uniform(.42,.66),.75);pincel(T,r,160,110,2.4,0,.02,lambda r,y,x:r.uniform(1.15,1.38),.6)
    if i==1:   # madera pintada: capa cubriente con pinceladas y desconchones
        pincel(T,r,800,120,15,0,.05,lambda r,y,x:1+.075*r.normal(),.55,.02);pincel(T,r,60,150,2.5,0,.02,lambda r,y,x:r.uniform(.68,.85),.5);n=ruido(r,5,16,4);m=np.clip((n-.69)*26,0,1);T[...,:3]=T[...,:3]*(1-m[...,None])+A([1.18,1.02,.84])*m[...,None]*(.9);T[...,3]-=.22*m
    if i==2:   # hierro
        pincel(T,r,1500,30,13,.6,.9,lambda r,y,x:1+.10*r.normal(),.6,.02);n=ruido(r,7,7,4);m=np.clip((n-.6)*9,0,1)[...,None];T[...,:3]=T[...,:3]*(1-.4*m)+A([1.35,.98,.72])*.4*m
    if i==3:   # cabo: tres cordones retorcidos (x a lo largo, y alrededor)
        x=np.arange(S)[None]/S;y=np.arange(S)[:,None]/S;f=(x*8+y*3)%1;h=np.sin(np.pi*f)**.7;f2=((x*8+y*3)*7-y*26)%1
        T[...,:3]=(.44+.72*h-.16*(np.abs(f2-.5)<.17)*h)[...,None];T[...,3]=h*.9;pincel(T,r,700,26,3,-.9,.12,lambda r,y,x:r.uniform(.75,1.25),.28,.03)
    if i==4:   # lona: brochazos anchos y trama fina
        pincel(T,r,900,150,30,1.5,.25,lambda r,y,x:1+.055*r.normal(),.5,.018);pincel(T,r,260,120,9,1.4,.3,lambda r,y,x:r.choice([.86,1.10]),.32,.02);x=np.arange(S)[None];y=np.arange(S)[:,None];T[...,:3]*=(1+.03*np.sin(x*np.pi/2)*1+.03*np.sin(y*np.pi/2))[...,None]
    if i==5:   # cal
        pincel(T,r,1500,75,24,.5,1.2,lambda r,y,x:1+.045*r.normal(),.6,.016);n=ruido(r,4,2,5);m=np.clip((n-.60)*8,0,1)[...,None];T[...,:3]*=1-m*A([.16,.21,.30]);n=ruido(r,9,9,4);m=np.clip((n-.71)*30,0,1)[...,None];T[...,:3]=T[...,:3]*(1-m)+A([.86,.74,.60])*m;T[...,3]-=.3*m[...,0]
    if i==6:   # teja
        pincel(T,r,1300,46,14,0,.4,lambda r,y,x:1+.14*r.normal(),.6,.05);n=ruido(r,8,8,4);m=np.clip((n-.6)*9,0,1)[...,None];T[...,:3]*=1-m*A([.22,.30,.34])
    if i==7:   # piedra
        n=ruido(r,5,5,5);T[...,:3]*=(.72+.56*n)[...,None];pincel(T,r,1500,50,20,.3,.8,lambda r,y,x:float(.80+.40*n[y%S,x%S]+.09*r.normal()),.62,.03);pincel(T,r,90,70,3,1.1,.6,lambda r,y,x:r.uniform(.45,.62),.6)
    if i==8:   # arena y tierra
        pincel(T,r,1500,60,12,.1,.35,lambda r,y,x:1+.055*r.normal(),.5,.02);pincel(T,r,700,6,5,0,1.5,lambda r,y,x:r.choice([.72,.8,1.2]),.45)
    if i==9:   # hierba: pinceladas cortas y apretadas, claras encima de oscuras
        T[...,:3]*=.74;n=ruido(r,5,5,4)
        for a,b,c in((1400,.80,.10),(1500,.98,.12),(900,1.20,.12)):pincel(T,r,a,30,7,1.45,.45,lambda r,y,x:float(b+c*r.normal()+.35*(n[y%S,x%S]-.5)),.75,.05)
    if i==10:  # agua: trazos tumbados
        T[...,:3]=.5;pincel(T,r,900,120,16,0,.12,lambda r,y,x:float(np.clip(.5+.30*r.normal(),0,1)),.6)
        from scipy.ndimage import gaussian_filter as gf;h=gf(T[...,0],1.2,mode='wrap');gy=(np.roll(h,-1,0)-np.roll(h,1,0));gx=(np.roll(h,-1,1)-np.roll(h,1,1));T[...,0]=1+gx*3;T[...,1]=1+gy*3;T[...,2]=h*2;T[...,3]=h
    if i==11:  # espuma: encaje de burbujas
        r2=r;P=r2.random((170,2))*S;yy,xx=np.mgrid[0:S,0:S];d1=np.full((S,S),9e9);d2=d1.copy()
        for p in P:
            dx=(xx-p[0]+S/2)%S-S/2;dy=(yy-p[1]+S/2)%S-S/2;d=np.hypot(dx,dy)+5*0;m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));d1=np.minimum(d1,d)
        b=np.clip(1-(d2-d1)/15,0,1);n=ruido(r,6,6,5);e=np.clip(b*.55+n*.62-.05,0,1);T[...,:3]=(2*e)[...,None];T[...,3]=n
    if i not in(10,11):m=T[...,:3].mean((0,1));T[...,:3]/=m.mean()
    return np.clip(np.dstack([T[...,:3]/2,T[...,3:]]),0,1)
A=np.asarray;N=12
if __name__=='__main__':
    C=[capa(i,1710+i) for i in range(N)];rgb=np.concatenate([c[...,:3] for c in C]);a=np.concatenate([np.repeat(c[...,3:],3,-1) for c in C])
    Image.fromarray((rgb*255).round().astype('u1')).save('rec/trazos.webp',quality=90,method=6);Image.fromarray((a*255).round().astype('u1')).convert('L').save('rec/relieve.webp',quality=82,method=6)
    h=Image.new('RGB',(4*384,3*384))
    for i in range(N):h.paste(Image.fromarray((C[i][...,:3]*255).astype('u1')).resize((384,384)),((i%4)*384,(i//4)*384))
    h.save('capt/trazos.jpg')
