from palo import *
import time
def todo():
    P=Barco();casco(P);cubierta(P);interior(P);palo(P);eslinga(P)
    with P.grupo('barrilito'):barril(P,0,0,0,.185/1.0,.46)
    return P
CAN={'canon%d'%(i*2+j):tuple(sitio_canon(sg,z)) for i,z in enumerate(CANON_Z) for j,sg in enumerate((1,-1))}
ORI=dict(v_mayor=(0,0,ZM),v_gavia=(0,0,ZM),v_trin=(0,0,ZT),v_vela=(0,0,ZT),entena=(0,0,ZE),timon=(0,0,ZT0),pinzote=(0,YPI,ZPI),barras=(0,float(yc(0,ZCA)),ZCA),cabrestante=(0,float(yc(0,ZCA)),ZCA),molinete=(0,ymz,ZMO),ancla=tuple(CANC),palanca=(BOMBA_[0],YS+1.12,BOMBA_[1]-.17),rosa=(.92,float(yq(.92,-10.45))+.862,-10.45),**CAN,**FAROLES)
SUELTO=(*CAN,'molinete','cabrestante','barras','ancla','palanca','v_mayor','v_gavia','v_trin','v_vela','entena','timon','pinzote','rosa','moton','garrucho','barrilito','eslinga','lumbre','vidrios',*FAROLES)
if __name__=='__main__':
    t=time.time();P=todo();g={}
    for p in P.p:g[p[0]]=g.get(p[0],0)+len(p[3])
    print(g,round(time.time()-t));saca_barco(P,'urca_nuevo.glb',ORI,1.6,SUELTO,28);print(round(time.time()-t),'s')

    import subprocess;G='/home/claude/herr/node_modules/.bin/gltfpack';R='/home/claude/k4/rec/'
    f=['-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'];subprocess.run([G,'-i','urca_nuevo.glb','-o',R+'urca.glb',*f],check=True);
    # nivel del móvil y de los barcos de los demás: sin clavos ni espigas, y las formas pierden caras sin moverse más de 6 mm
    P.p=[p for p in P.p if np.linalg.norm(p[2].max(0)-p[2].min(0))>.075 or p[0] in('rosa','moton')]
    saca_barco(P,'urca_medio.glb',ORI,1.6,SUELTO,16);subprocess.run([G,'-i','urca_medio.glb','-o',R+'urca_medio.glb','-si','0.24','-se','0.0001',*f],check=True)
    P.p=[p for p in P.p if np.linalg.norm(p[2].max(0)-p[2].min(0))>.24 and p[0] not in('interior','mecha','farolA','farolB','farolC','farolD','farolE','farolF','palanca','rosa','moton','garrucho','barrilito')]
    saca_barco(P,'urca_ligero.glb',ORI,1.6,SUELTO,16);subprocess.run([G,'-i','urca_ligero.glb','-o',R+'urca_ligero.glb','-si','0.1','-se','0.002',*f],check=True)
