"""Pueblo costero -> datos del juego. python3 arte/pueblo/datos.py A|D <carpeta con lo sacado de «Pueblo costero.html»>
Lee pueblo.json, pc/<edificio>.json, puerto_A.json y terreno_A.bin (los de antes del pueblo) y escribe:
  src/logica/pueblo_A.json  por dónde se anda (servidor y navegador)     src/logica/puerto_A.json  norays, faroles y plantas
  rec/terreno_A.bin         el suelo de la isla con el del pueblo cosido  rec/pueblo_casas.json     lo que hace falta para dibujar los edificios"""
import sys,json,base64,io,math,numpy as np
from PIL import Image
from scipy.interpolate import LinearNDInterpolator,NearestNDInterpolator
ID=sys.argv[1];D=sys.argv[2]+'/';J=lambda f:json.load(open(f));PU=J(D+'pueblo.json');YM=1.655
RX,RZ,Q,W,H=PU['red'];A=np.frombuffer(base64.b64decode(PU['alturas']),np.int16).reshape(H,W)/500+YM
im=np.asarray(Image.open(io.BytesIO(base64.b64decode(PU['mezcla'].split(',')[1]))).convert('RGB'))[:,:,:3]/255.
# ---------------- el suelo de antes
b=open(D+'terreno_%s.bin'%ID,'rb').read();nv,nt=map(int,np.frombuffer(b,np.uint32,2));o=8
P=np.frombuffer(b,np.float32,nv*3,o).reshape(-1,3);o+=nv*12;N=np.frombuffer(b,np.int8,nv*3,o).reshape(-1,3);o+=nv*3;C=np.frombuffer(b,np.uint8,nv*3,o).reshape(-1,3);o+=nv*3;PE=np.frombuffer(b,np.uint8,nv*4,o).reshape(-1,4);o+=nv*4;o+=-o&3;I=np.frombuffer(b,np.uint32,nt*3,o).reshape(-1,3)
ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# hasta dónde manda el suelo del pueblo [X0, X1, Z0, Z1], en cuántos metros se funde con el de la isla por cada lado, y la rejilla por la que se anda
(X0,X1,Z0,Z1),FU,(BX0,BX,BZ0,BZ1)={'A':((-106,106,-106,42),(29,29,31,24),(-86,86,-82,20)),'D':((-159,99,-117,66),(16,12,18,20),(-152,92,-106,20)),'G':((-128,128,-166,128),(16,16,20,14),(-112,88,-88,20)),'C':((-128,128,-166,128),(16,16,20,14),(-112,100,-96,24)),'K':((-128,128,-166,128),(16,16,20,14),(-112,104,-102,24)),'T':((-128,128,-166,128),(16,16,20,14),(-112,104,-102,24)),'S':((-262,226,-220,70),(18,18,18,14),(-250,214,-196,20))}[ID]
xs=np.arange(X0,X1+1.);zs=np.arange(Z0,Z1+1.);X,Z=np.meshgrid(xs,zs);xz=np.c_[X.ravel(),Z.ravel()]
def rej(M,x,z,q=Q):u=(x-RX)/q;v=(z-RZ)/q;i=np.clip(u.astype(int),0,M.shape[1]-2);j=np.clip(v.astype(int),0,M.shape[0]-2);a=u-i;c=v-j;a,c=(a[...,None],c[...,None]) if M.ndim>2 else (a,c);return (M[j,i]*(1-a)+M[j,i+1]*a)*(1-c)+(M[j+1,i]*(1-a)+M[j+1,i+1]*a)*c
L=LinearNDInterpolator(P[:,[0,2]],np.c_[P[:,1],C,PE]);V=L(xz).reshape(X.shape+(8,));viejo=V[...,0]
w=ss(X,X0+1,X0+1+FU[0])*(1-ss(X,X1-1-FU[1],X1-1))*ss(Z,Z0+1,Z0+1+FU[2])*(1-ss(Z,Z1-2-FU[3],Z1-2));A1=rej(A,X,Z);Y=viejo+(A1-viejo)*w
# el escalón de la terraza se mete bajo sus losas: a un metro por cuadro, asomaba como una rampa delante del muro
from scipy.ndimage import minimum_filter
te=(np.abs(X)<20)&(Z>-56)&(Z<-36);Y=np.where(te,minimum_filter(Y,3),Y) if ID=='A' else Y
im1=im if im.shape[0]>=H-1 else np.asarray(Image.fromarray((im*255).astype(np.uint8)).resize((W,H)))/255.
if im1.shape[:2]!=(H,W):im1=np.asarray(Image.fromarray((im1*255).astype(np.uint8)).resize((W,H)))/255.
mz=rej(im1,X,Z)
YV=Y.copy()   # por dónde se pisa: en San Telmo, encima del empedrado; el suelo de tierra, debajo, baja un palmo para no asomar
if ID=='S':
    for v in PU['vias']:
        a,c,co,si=X-v[0],Z-v[2],math.cos(v[3]),math.sin(v[3]);u,t=a*co-c*si,a*si+c*co;k=(np.abs(u)<v[4]+.01)&(np.abs(t)<v[5]+.01);YV[k]=np.maximum(YV[k],(v[1]+v[6]*u+v[7]*t+.016+YM)[k])
    for a in PU['bajo']:Y[(X>a[0]+.1)&(Z>a[1]+.1)&(X<a[2]-.1)&(Z<a[3]-.1)]-=.13
gz,gx=np.gradient(Y);n=np.stack([-gx,np.ones_like(gx),-gz],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)
dentro=(P[:,0]>X0+.01)&(P[:,0]<X1-.01)&(P[:,2]>Z0+.01)&(P[:,2]<Z1-.01);bc=P[I].mean(1);fuera=~((P[I][:,:,0]>=X0).all(1)&(P[I][:,:,0]<=X1).all(1)&(P[I][:,:,2]>=Z0).all(1)&(P[I][:,:,2]<=Z1).all(1))
P2=P.copy();P2[dentro,1]-=.6          # lo que sobra del suelo viejo por debajo del nuevo
I2=I[fuera]
# los triángulos viejos que cruzan el borde se parten contra la rejilla: se subdividen y se quita lo de dentro
def parte(tri):
    out=[tri]
    for ax,lim,s in((0,X1,1),(0,X0,-1),(2,Z0,-1),(2,Z1,1)):
        r=[];resto=[]
        for t in out:
            d=(t[:,ax]-lim)*s
            if (d>=-1e-6).all():r.append(t);continue
            if (d<=1e-6).all():resto.append(t);continue
            # polígono de fuera
            for sg,li in((1,r),(-1,resto)):
                po=[]
                for k in range(3):
                    a,b_=t[k],t[(k+1)%3];da,db=d[k]*sg,d[(k+1)%3]*sg
                    if da>=0:po.append(a)
                    if da*db<0:po.append(a+(b_-a)*(da/(da-db)))
                for k in range(1,len(po)-1):li.append(np.array([po[0],po[k],po[k+1]]))
        F.extend(r);out=resto
    return
F=[];cr=[]
todo=np.c_[P,N/127.,C,PE].astype(np.float64);tr=P[I2];din=((np.abs(tr[:,:,0])<X1-1e-6)&(tr[:,:,2]>Z0+1e-6)&(tr[:,:,2]<Z1-1e-6)).any(1);caja=(tr[:,:,0].min(1)<X1)&(tr[:,:,0].max(1)>X0)&(tr[:,:,2].max(1)>Z0)&(tr[:,:,2].min(1)<Z1)
for t in I2[caja]:parte(todo[t])
I3=I2[~caja];FF=np.array(F).reshape(-1,todo.shape[1]) if F else np.zeros((0,todo.shape[1]))
# faldón: el borde de la rejilla baja un poco para que no se abra una rendija
k=X.size;G=np.c_[X.ravel(),Y.ravel(),Z.ravel(),n.reshape(-1,3),V[...,1:].reshape(-1,7)];ww,hh=X.shape[1],X.shape[0];id=np.arange(k).reshape(hh,ww);a,b2,c,d=id[:-1,:-1].ravel(),id[:-1,1:].ravel(),id[1:,:-1].ravel(),id[1:,1:].ravel();IG=np.r_[np.c_[a,c,b2],np.c_[b2,c,d]]
per=np.r_[id[0,:],id[1:,-1],id[-1,::-1][1:],id[::-1,0][1:]];fa=G[per].copy();fa[:,1]-=1.;nf=len(per);IF=[]
for q in range(nf-1):IF+=[[per[q],per[q+1],k+q],[per[q+1],k+q+1,k+q]]
G=np.r_[G,fa];MZ=np.r_[np.c_[mz.reshape(-1,3),w.ravel()],np.zeros((nf,4))]
T=np.r_[todo,FF,G];M4=np.r_[np.zeros((len(todo)+len(FF),4)),MZ];off=len(todo);I4=np.r_[I3,np.arange(len(FF)).reshape(-1,3)+off,np.r_[IG,np.array(IF)]+off+len(FF)].astype(np.uint32)
usa=np.unique(I4);re_=np.full(len(T),-1);re_[usa]=np.arange(len(usa));T=T[usa];M4=M4[usa];I4=re_[I4].astype(np.uint32)
out=np.uint32([len(T),len(I4)]).tobytes()+T[:,:3].astype(np.float32).tobytes()+np.clip(np.round(T[:,3:6]*127),-127,127).astype(np.int8).tobytes()+np.clip(np.round(T[:,6:9]),0,255).astype(np.uint8).tobytes()+np.clip(np.round(T[:,9:13]),0,255).astype(np.uint8).tobytes()
out+=b'\0'*(-len(out)&3)+I4.tobytes()+np.clip(np.round(M4*255),0,255).astype(np.uint8).tobytes();open('rec/terreno_%s.bin'%ID,'wb').write(out);print('suelo',len(T),'puntos',len(I4),'triángulos',len(out))
# ---------------- por dónde se anda. Aquí las alturas son las del pueblo: 0 es la plaza
jx=(xs>=BX0)&(xs<=BX);jz=(zs>=BZ0)&(zs<=BZ1);h=np.round((YV[np.ix_(jz,jx)]-YM)*500).astype(np.int16)
def fuera_(c):
    x,z=c[0],c[1]
    if ID!='A':return abs(abs(x)-1.86)<.05 and z in(46.,56.)
    if abs(abs(x)-1.86)<.05 and z in(47.,56.):return True
    return (.7<x<1.85 and 60.3<z<62.7) or (abs(x+1.45)<.5 and abs(z-51)<.5)
ch=[]
for c in PU['choques']:
    if fuera_(c):continue
    c=list(c)
    if abs(abs(c[0])-1.86)<.05 and c[1] in(38.,64.,65.):c[1]=36. if c[1]==38 else 60.2
    if ID=='G' and abs(c[0]+1.05)<.02 and abs(c[1]-58)<.02:c[0]=1.05   # la grúa, al otro lado (parte.mjs)
    ch.append(c)
E=[];V_={}
for q in PU['casas']:
    d=J(D+'pc/%s.json'%q['clave']);d['nombre']=d['nombre'].replace('Casa en venta A, la mayor','Casa grande con patio');co,si=math.cos(q['ry']),math.sin(q['ry']);mun=lambda x,z:(q['x']+x*co+z*si,q['z']-x*si+z*co)
    # un tabique que cruza una escalera (pasa en seis casas de San Telmo) no dejaba subir: el trozo que pisa la escalera se queda a la altura de los peldaños
    if ID=='S':
        r=[]
        for c in d['choques']:
            hecho=False
            for e in d['escaleras']:
                if c[5]>.5 or min(c[2],c[3])>.13:continue
                vert=abs(math.cos(c[4]))<.5;hx,hz=(c[3],c[2]) if vert else (c[2],c[3]);lx=abs(e[2]-e[0])>abs(e[3]-e[1]);m=e[4]/2+.22
                cu,ha,ce,hb=(c[0],hx,c[1],hz) if lx else (c[1],hz,c[0],hx);q0,q1,eje=(e[0],e[2],e[1]) if lx else (e[1],e[3],e[0])   # cu: a lo largo de la escalera; ce: de través
                if ha>.13 or not min(q0,q1)+.1<cu<max(q0,q1)-.1 or abs(ce-eje)>hb+m:continue
                y=e[5]+(e[6]-e[5])*(cu-q0)/(q1-q0);hecho=True
                for a0,a1,t in((ce-hb,min(ce+hb,eje-m),c[6]),(max(ce-hb,eje-m),min(ce+hb,eje+m),max(.02,y-.35)),(max(ce-hb,eje+m),ce+hb,c[6])):
                    if a1-a0>.02:u,g=(a0+a1)/2,(a1-a0)/2;r.append([cu,u,ha,g,0,c[5],t] if lx else [u,cu,g,ha,0,c[5],t])
                print('tabique bajo la escalera',q['clave'],round(y,2));break
            if not hecho:r.append(c)
        d['choques']=r
    for c in d['choques']:x,z=mun(c[0],c[1]);ch.append([x,z,c[2],c[3],c[4]+q['ry'],c[5]+q['y'],c[6]+q['y']])
    pw,pf=d['planta'][2],d['planta'][3];cx,cz=mun(0,-pf/2)
    E.append(dict(c=q['clave'],n=d['nombre'],x=round(q['x'],4),y=q['y'],z=round(q['z'],4),ry=round(q['ry'],6),cx=round(cx,3),cz=round(cz,3),r=round(math.hypot(pw,pf)/2,3),salas=[s['r'] for s in d['salas'] if s['y']==0],piso=d['piso'],esc=d['escaleras']))
    V_[q['clave']]={k:d[k] for k in('planta','pisos','libre','balcon','huellas','nombre','nombres','puertas','luces','caja','alto','huecos','redonda') if k in d}|dict(salas=d['salas'],gente=d.get('gente'),campo=d.get('campo'))
rd=lambda v:[round(float(x),3) for x in v]
if ID=='A':   # el tablado de esgrima (arte/duelo/tablado.py): por dónde se pisa, el armero y los dos pilotes, su farol, y la barca que estaba ahí, apartada
    PU['llano']=PU['llano']+[[13.3,-1.8,17.9,12.15,.02]];ch+=[[17.42,.05,.20,.62,0,0,1.7],[17.5,11.78,.10,.10,0,0,2.6],[13.7,11.78,.10,.10,0,0,1.2],[56.6,-8.72,.62,.20,0,-.1,1.7]];PU['luces']=PU['luces']+[[16.94,2.05,11.78,.9]];PU['aparta']={'bote_1':-3.3}
if ID=='T':PU['aparta']={'bote_1':-74};PU['barro']=1   # estaba donde fondean los barcos
json.dump(dict(red=[BX0,BZ0,1,int(jx.sum()),int(jz.sum())],alturas=base64.b64encode(h.tobytes()).decode(),llano=PU['llano'],rampas=PU['rampas'],**{k:PU[k] for k in('placas','rampasx','lugares') if k in PU},casas=E,choques=[rd(c) for c in ch]),open('src/logica/pueblo_%s.json'%ID,'w'),separators=(',',':'),ensure_ascii=False)
json.dump(dict(casas=V_,luces=PU['luces'],botes=PU['botes'],**({k:PU[k] for k in('repite','tejados','tapan','fino')} if 'repite' in PU else {}),**({'barro':1} if PU.get('barro') else {}),**({'serrin':1} if PU.get('serrin') else {}),**({'aparta':PU['aparta']} if 'aparta' in PU else {}),**({'bueyes':PU['bueyes']} if PU.get('bueyes') else {}),**({'humos':PU['humos'],'polvo':[PU['red'][0],PU['red'][1],(PU['red'][3]-1)*PU['red'][2],(PU['red'][4]-1)*PU['red'][2],PU['polvo']]} if 'polvo' in PU else {})),open('rec/pueblo_casas%s.json'%('' if ID=='A' else '_'+ID),'w'),separators=(',',':'),ensure_ascii=False)
# ---------------- el puerto: norays y faroles del muelle nuevo, y fuera las plantas que pisaban el pueblo
p=J(D+'puerto_%s.json'%ID);p['cajas']=[];p['circ']=[[-1.75,33.4,.45]] if ID=='A' else [];p['norays']=[[s*(2.06 if ID=='S' else 1.86),2.08,z] for s in(1,-1) for z in(36.,60.2)];p['faroles']=[[l[0],l[1]+YM,l[2]] for l in PU['luces'][:4]]
al=lambda x,z:float(rej(Y,np.array([(x-xs[0])/1.+0.]),np.array([(z-zs[0])/1.+0.]),1.)[0]) if 0 else None
def altura(x,z):
    i=min(max(int(x-xs[0]),0),len(xs)-2);j=min(max(int(z-zs[0]),0),len(zs)-2);a,c=x-xs[i],z-zs[j];return float((Y[j,i]*(1-a)+Y[j,i+1]*a)*(1-c)+(Y[j+1,i]*(1-a)+Y[j+1,i+1]*a)*c)
for k,l in p['veg'].items():
    r=[]
    for v in l:
        x,z=v[0],v[2]
        if X0+3<x<X1-3 and Z0+3<z<Z1:
            if (abs(x)<84 and z>-80) if ID=='A' else (-250<x<214 and z>-196) if ID=='S' else (-150<x<92 and z>-104) if ID=='D' else (-104<x<100 and z>(-92 if ID=='G' else -100)):continue
            v=[x,round(altura(x,z),2),z]+v[3:]
        r.append(v)
    print(k,len(l),'->',len(r));p['veg'][k]=r
json.dump(p,open('src/logica/puerto_%s.json'%ID,'w'),separators=(',',':'));print('choques',len(ch))
