from palo import *
import time
def todo():
    P=Barco();casco(P);cubierta(P);interior(P);palo(P)
    with P.grupo('barrilito'):barril(P,0,0,0,.185/1.0,.46)
    return P
CAN={'canon%d'%(i*2+j):tuple(sitio_canon(sg,z)) for i,z in enumerate(CANON_Z) for j,sg in enumerate((1,-1))}
ORI=dict(mayor=O_,pico=O_,timon=(0,0,ZT0),molinete=(0,ymz,ZMO),ancla=tuple(CANC),palanca=(BOMBA_[0],YS+1.12,BOMBA_[1]-.17),rosa=(.80,float(yq(.80,-7.55))+.862,-7.55),**CAN,**FAROLES)
SUELTO=(*CAN,'molinete','ancla','palanca','mayor','pico','timon','rosa','moton','garrucho','barrilito','lumbre','vidrios',*FAROLES)
if __name__=='__main__':
    t=time.time();P=todo();g={}
    for p in P.p:g[p[0]]=g.get(p[0],0)+len(p[3])
    print(g,round(time.time()-t));saca_barco(P,'balandra_nuevo.glb',ORI,1.6,SUELTO,28);print(round(time.time()-t),'s')

    import subprocess;G='gltfpack';R='../../rec/'
    f=['-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'];subprocess.run([G,'-i','balandra_nuevo.glb','-o',R+'balandra.glb',*f],check=True);
    # nivel del móvil y de los barcos de los demás: sin clavos ni espigas, y las formas pierden caras sin moverse más de 6 mm
    P.p=[p for p in P.p if np.linalg.norm(p[2].max(0)-p[2].min(0))>.075 or p[0] in('rosa','moton')]
    saca_barco(P,'balandra_medio.glb',ORI,1.6,SUELTO,16);subprocess.run([G,'-i','balandra_medio.glb','-o',R+'balandra_medio.glb','-si','0.2','-se','0.0002',*f],check=True)
    P.p=[p for p in P.p if np.linalg.norm(p[2].max(0)-p[2].min(0))>.24 and p[0] not in('interior','mecha','farolA','farolB','farolC','farolD','farolE','palanca','rosa','moton','garrucho','barrilito')]
    saca_barco(P,'balandra_ligero.glb',ORI,1.6,SUELTO,16);subprocess.run([G,'-i','balandra_ligero.glb','-o',R+'balandra_ligero.glb','-si','0.1','-se','0.002',*f],check=True)
