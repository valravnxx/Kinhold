from palo import *
import time
def todo():
    P=Barco();casco(P);cubierta(P);interior(P);palo(P)
    with P.grupo('barrilito'):barril(P,0,0,0,.185/1.0,.46)
    return P
ORI=dict(mayor=O_,pico=O_,timon=(0,0,-8.42),molinete=(0,ymz,5.25),ancla=(2.02,1.75,6.42),palanca=(.62,YS+1.12,1.95-.17),puerta=(1.36,0,-3.30),rosa=(0,float(yc(0,-5.55))+.862,-5.55),**FAROLES)
SUELTO=('molinete','ancla','palanca','mayor','pico','timon','rosa','moton','garrucho','barrilito','lumbre','vidrios','puerta',*FAROLES)
if __name__=='__main__':
    t=time.time();P=todo();g={}
    for p in P.p:g[p[0]]=g.get(p[0],0)+len(p[3])
    print(g,round(time.time()-t));saca_barco(P,'cuter_nuevo.glb',ORI,1.6,SUELTO,28);print(round(time.time()-t),'s')

    import subprocess;G=__import__('os').environ.get('GLTFPACK','gltfpack');R='../../rec/';N='cuter_liso' if LISO else 'cuter'
    f=['-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'];subprocess.run([G,'-i','cuter_nuevo.glb','-o',R+N+'.glb',*f],check=True);
    # nivel del móvil y de los barcos de los demás: sin clavos ni espigas, y las formas pierden caras sin moverse más de 6 mm
    P.p=[p for p in P.p if np.linalg.norm(p[2].max(0)-p[2].min(0))>.075 or p[0] in('rosa','moton')]
    saca_barco(P,'cuter_medio.glb',ORI,1.6,SUELTO,16);subprocess.run([G,'-i','cuter_medio.glb','-o',R+N+'_medio.glb','-si','0.2','-se','0.0002',*f],check=True)
    P.p=[p for p in P.p if np.linalg.norm(p[2].max(0)-p[2].min(0))>.24 and p[0] not in('interior','puerta','mecha','farolA','farolB','farolC','palanca','rosa','moton','garrucho','barrilito')]
    saca_barco(P,'cuter_ligero.glb',ORI,1.6,SUELTO,16);subprocess.run([G,'-i','cuter_ligero.glb','-o',R+N+'_ligero.glb','-si','0.1','-se','0.002',*f],check=True)
