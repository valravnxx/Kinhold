from palo import *
import time
def todo():
    P=Barco();casco(P);cubierta(P);interior(P);palo(P);eslinga(P)
    with P.grupo('barrilito'):barril(P,0,0,0,.185/1.0,.46)
    return P
CAN={'canon%d'%(i*2+j):(tuple(float(v) for v in sitio_canon(sg,z,a)),sg) for i,(z,a) in enumerate(TODOS) for j,sg in enumerate((1,-1))}   # las veinticuatro piezas repiten una sola
REP=[(k,'canon',*v) for k,v in CAN.items()]+[('braga%s'%k[5:],'braga',*v) for k,v in CAN.items()]
_g={k:(0,0,q['z']) for k,q in VER.items()}
ORI=dict(botavara=(0,CAN_['bot'][0],ZZ),pico=(0,CAN_['pico'][0],ZZ),timon=(0,0,ZT0),rueda=(0,YRU,ZPI),barras=(0,float(yc(0,ZCA)),ZCA),cabrestante=(0,float(yc(0,ZCA)),ZCA),molinete=(0,ymz,ZMO),ancla=tuple(CANC),palanca=(BOMBA_[0],YS+1.12,BOMBA_[1]-.17),rosa=(BIT[0],float(yq(*BIT))+.862,BIT[1]),**_g,**FAROLES)
SUELTO=('canon','braga',*_g,'molinete','cabrestante','barras','ancla','palanca','botavara','pico','timon','rueda','rosa','moton','garrucho','barrilito','eslinga','lumbre','vidrios',*FAROLES)
if __name__=='__main__':
    t=time.time();P=todo();g={}
    for p in P.p:g[p[0]]=g.get(p[0],0)+len(p[3])
    print(g,round(time.time()-t));saca_barco(P,'fragata_nuevo.glb',ORI,1.6,SUELTO,28,rep=REP);print(round(time.time()-t),'s')

    import subprocess;G='gltfpack';R='../../rec/'
    f=['-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'];subprocess.run([G,'-i','fragata_nuevo.glb','-o',R+'fragata.glb',*f],check=True);
    # nivel del móvil y de los barcos de los demás: sin clavos ni espigas, y las formas pierden caras sin moverse más de 6 mm
    P.p=[p for p in P.p if np.linalg.norm(p[2].max(0)-p[2].min(0))>.075 or p[0] in('rosa','moton')]
    saca_barco(P,'fragata_medio.glb',ORI,1.6,SUELTO,16,rep=REP);subprocess.run([G,'-i','fragata_medio.glb','-o',R+'fragata_medio.glb','-si','0.24','-se','0.0001',*f],check=True)
    P.p=[p for p in P.p if np.linalg.norm(p[2].max(0)-p[2].min(0))>.24 and p[0] not in('interior','entre','camara','mecha',*FAROLES,'palanca','rosa','moton','garrucho','barrilito')]
    saca_barco(P,'fragata_ligero.glb',ORI,1.6,SUELTO,16,rep=REP);subprocess.run([G,'-i','fragata_ligero.glb','-o',R+'fragata_ligero.glb','-si','0.1','-se','0.002',*f],check=True)
