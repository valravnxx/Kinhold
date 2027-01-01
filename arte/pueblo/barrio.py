"""El barrio pesquero, cosido a Puerto Aldaba. python3 arte/pueblo/barrio.py <carpeta r/ del taller> [revisión de la que se parte]
Del taller salen a_pueblo.json, a_suelo.npz (a_monta.py) y casa_e…casa_h.json (a_casas.py). Se parte de los datos de Puerto Aldaba sin barrio (la revisión) y se escriben
rec/terreno_A.bin, rec/pueblo_casas.json, src/logica/pueblo_A.json y src/logica/puerto_A.json. Las piezas: parte.mjs y gltfpack, como dice empaqueta.sh, en rec/pueblo_calle2*.glb y rec/pueblo_plantas2*.glb."""
import sys,json,base64,math,subprocess,numpy as np
from scipy.interpolate import LinearNDInterpolator
R=sys.argv[1]+'/';REV=sys.argv[2] if len(sys.argv)>2 else '05411dee';de=lambda f:subprocess.check_output(['git','show',REV+':'+f]);YM=1.655
B=json.load(open(R+'a_pueblo.json'));S=np.load(R+'a_suelo.npz');HX,HZ,HY,SP,BO=S['xs'],S['zs'],S['H'],S['sp'],S['borde']
b=de('rec/terreno_A.bin');nv,nt=map(int,np.frombuffer(b,np.uint32,2));o=8
P=np.frombuffer(b,np.float32,nv*3,o).reshape(-1,3);o+=nv*12;N=np.frombuffer(b,np.int8,nv*3,o).reshape(-1,3);o+=nv*3;C=np.frombuffer(b,np.uint8,nv*3,o).reshape(-1,3);o+=nv*3;PE=np.frombuffer(b,np.uint8,nv*4,o).reshape(-1,4);o+=nv*4;o+=-o&3;I=np.frombuffer(b,np.uint32,nt*3,o).reshape(-1,3);o+=nt*12;M4=np.frombuffer(b,np.uint8,nv*4,o).reshape(-1,4)
X0,X1,Z0,Z1=-214,-62,-62,112;xs=np.arange(X0,X1+1.);zs=np.arange(Z0,Z1+1.);X,Z=np.meshgrid(xs,zs);xz=np.c_[X.ravel(),Z.ravel()]
# de los puntos que caen en el mismo sitio (los faldones de los bordes) cuenta el de arriba
k=np.round(P[:,[0,2]]*200).astype(int);or_=np.lexsort((-P[:,1],k[:,1],k[:,0]));_,u=np.unique(k[or_],axis=0,return_index=True);u=or_[u]
V=LinearNDInterpolator(P[u][:,[0,2]],np.c_[P[u][:,1],C[u],PE[u],M4[u]])(xz).reshape(X.shape+(12,))
j=np.round((X-HX[0])/.5).astype(int);i=np.round((Z-HZ[0])/.5).astype(int);Y=HY[i,j];sp=SP[i,j];bo=BO[i,j];Y=V[...,0]+(Y-V[...,0])*bo
gz,gx=np.gradient(Y);n=np.stack([-gx,np.ones_like(gx),-gz],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)
mz=V[...,8:]/255;q=np.c_[sp.reshape(-1,3),np.ones(X.size)].reshape(X.shape+(4,));w=bo[...,None];mz=mz*(1-w)+q*w
todo=np.c_[P,N/127.,C,PE,M4].astype(np.float64);tr=todo[I];bx=(tr[:,:,0].max(1)<=X0)|(tr[:,:,0].min(1)>=X1)|(tr[:,:,2].max(1)<=Z0)|(tr[:,:,2].min(1)>=Z1);F=[]
def parte(t):
    out=[t]
    for ax,lim,s in((0,X1,1),(0,X0,-1),(2,Z0,-1),(2,Z1,1)):
        resto=[]
        for t in out:
            d=(t[:,ax]-lim)*s
            if (d>=-1e-6).all():F.append(t);continue
            if (d<=1e-6).all():resto.append(t);continue
            for sg,li in((1,F),(-1,resto)):
                po=[]
                for k in range(3):
                    a,b_=t[k],t[(k+1)%3];da,db=d[k]*sg,d[(k+1)%3]*sg
                    if da>=0:po.append(a)
                    if da*db<0:po.append(a+(b_-a)*(da/(da-db)))
                for k in range(1,len(po)-1):li.append(np.array([po[0],po[k],po[k+1]]))
        out=resto
for t in tr[~bx]:parte(t)
FF=np.array(F).reshape(-1,todo.shape[1]);a=FF.reshape(-1,3,FF.shape[1]);e=a[:,1:]-a[:,:1];ar=np.abs(e[:,0,0]*e[:,1,2]-e[:,0,2]*e[:,1,0])+np.ptp(a[:,:,1],1)*np.ptp(a[:,:,[0,2]],1).max(1);FF=a[ar>1e-7].reshape(-1,FF.shape[1])
k=X.size;G=np.c_[X.ravel(),Y.ravel(),Z.ravel(),n.reshape(-1,3),V[...,1:8].reshape(-1,7),mz.reshape(-1,4)*255];ww,hh=X.shape[1],X.shape[0];id=np.arange(k).reshape(hh,ww);a,b2,c,d=id[:-1,:-1].ravel(),id[:-1,1:].ravel(),id[1:,:-1].ravel(),id[1:,1:].ravel();IG=np.r_[np.c_[a,c,b2],np.c_[b2,c,d]]
per=np.r_[id[0,:],id[1:,-1],id[-1,::-1][1:],id[::-1,0][1:]];fa=G[per].copy();fa[:,1]-=1.;nf=len(per);IF=[]
for q in range(nf-1):IF+=[[per[q],per[q+1],k+q],[per[q+1],k+q+1,k+q]]
T=np.r_[todo,FF,G,fa];off=len(todo);I4=np.r_[I[bx],np.arange(len(FF)).reshape(-1,3)+off,np.r_[IG,np.array(IF)]+off+len(FF)].astype(np.uint32);usa=np.unique(I4);re_=np.full(len(T),-1);re_[usa]=np.arange(len(usa));T=T[usa];I4=re_[I4].astype(np.uint32);u8=lambda a:np.clip(np.round(a),0,255).astype(np.uint8).tobytes()
out=np.uint32([len(T),len(I4)]).tobytes()+T[:,:3].astype(np.float32).tobytes()+np.clip(np.round(T[:,3:6]*127),-127,127).astype(np.int8).tobytes()+u8(T[:,6:9])+u8(T[:,9:13]);out+=b'\0'*(-len(out)&3)+I4.tobytes()+u8(T[:,13:17]);open('rec/terreno_A.bin','wb').write(out);print('suelo',nv,'->',len(T),'puntos;',nt,'->',len(I4),'triángulos')
# ---------------- por dónde se anda: la rejilla de antes, ampliada a poniente y hacia el mar
D=json.loads(de('src/logica/pueblo_A.json'));rx,rz,_,rw,rh=D['red'];A=np.frombuffer(base64.b64decode(D['alturas']),'<i2').reshape(rh,rw)/500
bx0,bz0,bx1,bz1=-212,rz,rx+rw-1,110;gx=np.arange(bx0,bx1+1);gz=np.arange(bz0,bz1+1);GX,GZ=np.meshgrid(gx,gz);L=LinearNDInterpolator(np.r_[T[:len(T)][:,[0,2]]],T[:,1]);k=np.round(T[:,[0,2]]*200).astype(int);or_=np.lexsort((-T[:,1],k[:,1],k[:,0]));_,u=np.unique(k[or_],axis=0,return_index=True);u=or_[u];h=LinearNDInterpolator(T[u][:,[0,2]],T[u][:,1])(np.c_[GX.ravel(),GZ.ravel()]).reshape(GX.shape)-YM
m=(GX>=X0)&(GX<=X1)&(GZ>=Z0)&(GZ<=Z1);h[m]=(Y-YM)[(GZ[m]-Z0),(GX[m]-X0)]
v=(GX>=rx)&(GX<rx+rw)&(GZ>=rz)&(GZ<rz+rh);viejo=np.full(h.shape,np.nan);viejo[v]=A[(GZ[v]-rz),(GX[v]-rx)];q=v&~((GX<X1)&(GZ>Z0));h[q]=viejo[q];h=np.round(h*500).clip(-32000,32000).astype('<i2');print('rejilla',h.shape,'nan',np.isnan(viejo[q]).sum())
rd=lambda v:[round(float(x),3) for x in v];ch=D['choques']+[rd(c) for c in B['choques']];V_=json.loads(de('rec/pueblo_casas.json'))
for q in B['casas']:
    d=json.load(open(R+q['clave']+'.json'));co,si=math.cos(q['ry']),math.sin(q['ry']);mun=lambda x,z:(q['x']+x*co+z*si,q['z']-x*si+z*co)
    for c in d['choques']:x,z=mun(c[0],c[1]);ch.append(rd([x,z,c[2],c[3],c[4]+q['ry'],c[5]+q['y'],c[6]+q['y']]))
    pw,pf=d['planta'][2],d['planta'][3];cx,cz=mun(0,-pf/2);D['casas'].append(dict(c=q['clave'],n=d['nombre'],x=round(q['x'],4),y=q['y'],z=round(q['z'],4),ry=round(q['ry'],6),cx=round(cx,3),cz=round(cz,3),r=round(math.hypot(pw,pf)/2,3),salas=[s['r'] for s in d['salas'] if s['y']==0],piso=d['piso'],esc=d['escaleras']))
    V_['casas'][q['clave']]={k:d[k] for k in('planta','pisos','libre','balcon','huellas','nombre','nombres','puertas','luces','caja','alto','huecos','redonda') if k in d}|dict(salas=d['salas'],gente=d.get('gente'),campo=d.get('campo'))
D.update(red=[bx0,bz0,1,h.shape[1],h.shape[0]],alturas=base64.b64encode(h.tobytes()).decode(),choques=ch,placas=D.get('placas',[])+[rd(p) for p in B['placas']]);json.dump(D,open('src/logica/pueblo_A.json','w'),separators=(',',':'),ensure_ascii=False)
V_['luces']+=B['luces'];V_['botes'].update(B['botes']);json.dump(V_,open('rec/pueblo_casas.json','w'),separators=(',',':'),ensure_ascii=False)
# ---------------- fuera las plantas que pisaban el barrio, la senda o el agua del atraque
p=json.loads(de('src/logica/puerto_A.json'));DH=np.abs(HY-np.load(R+'a_H0.npy'))
for k,l in p['veg'].items():
    r=[]
    for v in l:
        x,z=v[0],v[2]
        if HX[0]<x<HX[-1] and HZ[0]<z<HZ[-1]:
            i,j=int((z-HZ[0])/.5),int((x-HX[0])/.5)
            if DH[max(0,i-4):i+5,max(0,j-4):j+5].max()>.06 or (-190<x<-140 and 0<z<92):continue
        r.append(v)
    print(k,len(l),'->',len(r));p['veg'][k]=r
json.dump(p,open('src/logica/puerto_A.json','w'),separators=(',',':'));print('choques',len(ch))
