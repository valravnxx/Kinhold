"""El cúter mientras se construye en la grada, en trozos que aparecen por orden. LISO=1 python3 obra_barco.py -> rec/obra_cuter.glb
Nodos: grada (picaderos y basada), quilla, c00… (cuadernas, de la maestra hacia los cabos), baos, t000… (tablas del forro, de la quilla hacia arriba), cubierta, remate (regala, popa, portas…),
b000… (la mano de brea de cada tabla del fondo), puntales, ultimo (el puntal que se suelta), poste (el cartel) y moneda."""
import os,sys;os.environ['LISO']='1'
import forma                      # antes que cuadernas.py, que pediría el casco a medio hacer
from cuadernas import *
import casco as CS, grada as G, cubierta as CU, inspect
exec(inspect.getsource(cuaderna).replace('np.linspace(.045,.5,9)','np.linspace(.004,.5,10)'))   # hasta la quilla, también en los cabos
TI=-2.80
def armazon(P):
    with P.grupo('quilla'):
        P(barre([[0,YK-.10,-7.98],[0,YK-.10,-3],[0,YK-.10,1],[0,YK-.10,5.72]],redondo(.20,.30,.02)),'roble','oscura',.05)
        P(barre([[0,YK+.16,-6.6],[0,YK+.14,-3],[0,YK+.14,1],[0,YK+.16,5.0]],redondo(.22,.20,.015)),'roble','roble2',.05)
        vv=np.linspace(0,1.06,22);p=A([[0,YK+v*(yr(8.7)-YK),zbo(min(v,1))+.04] for v in vv]);p[0]=[0,YK+.02,5.05];P(barre(p,redondo(.18,.34,.03),(1,0,0)),'roble','oscura',.04)
        vv=np.linspace(0,1,10);p=A([[0,YK+v*(yr(-8.5)-YK)-.1,zst(v)-.10] for v in vv]);P(barre(p,redondo(.18,.22,.02),(1,0,0)),'roble','oscura',.04)
    orden=sorted(SF,key=lambda s:abs(s-.53))
    for k,s in enumerate(orden):
        with P.grupo(f'c{k:02d}'):
            for sg in(1,-1):cuaderna(P,s,sg,('costilla','roble','forro')[k%3])
    with P.grupo('baos'):
        for v in np.linspace(.34,.98,6):
            y=YK+v*(float(yr(-8.5))-YK);x=float(ancho(0.,v))-.10
            if x>.1:P(barre([[-x,y,float(zst(v))+.05],[0,y+.04,float(zst(v))-.04],[x,y,float(zst(v))+.05]],redondo(.13,.15,.014),(0,1,0)),'roble','costilla',.08)
        for sg in(1,-1):
            maestra(P,.735,.03,.955,sg);maestra(P,.90,.03,.955,sg)
            s=np.linspace(.03,.95,40);P(mir(cose(np.stack([fila(s,.60,-.213),fila(s,.66,-.213),fila(s,.66,-.26),fila(s,.60,-.26)],1)),sg),'roble','forro',.08)
        for i,z in enumerate(np.arange(-6.9,6.6,.89)):
            if abs(z-1.5)<.3:continue
            y=float(yd(z))-.16;x=media(z,y)-.20;P(barre([[-x,y,z],[-x*.5,y+.05,z],[0,y+.07,z],[x*.5,y+.05,z],[x,y,z]],redondo(.13,.15,.014),(0,1,0)),'roble',('claro','roble')[i%2],.10)
def forro(P):
    """el casco acabado de verdad, pieza a pieza: cada tabla a su grupo, en madera, y aparte su mano de brea"""
    cuenta=[0];tr=CS.traca
    def una(P,a,b,s0,s1,n,mat,col,out=0.,e=.075,var=.05):
        am=CS.ambos
        for sg in(1,-1):
            k=cuenta[0];cuenta[0]+=1;CS.ambos=lambda P,m,mt,cl,var=.05,sg=sg,**kw:P(mir(m,sg),mt,cl,var,**kw)
            brea=mat=='brea'
            with P.grupo(f't{k:03d}'):tr(P,a,b,s0,s1,n,'roble' if brea else mat,'casco' if brea else col,out,e,.09 if brea else var)
            if brea:
                with P.grupo(f'b{k:03d}'):tr(P,a,b,s0,s1,n,mat,col,out+.015,e-.03,var)
            CS.ambos=am
    CS.traca=una
    with P.grupo('casco'):casco(P)
    CS.traca=tr
    P.p=[(('remate' if p[0]=='casco' else p[0]),*p[1:]) for p in P.p];print('tablas',cuenta[0])
def grada_(P):
    with P.grupo('grada'):
        k0=len(P.p)
        for z in(-6.6,-5.,-3.4,-1.7,0.,1.7,3.4):G.picadero(P,z)
        n=len(P.p);G.picadero(P,4.9);P.p.pop(n+2)
        for i in range(k0,len(P.p)):q=P.p[i];P.p[i]=(q[0],q[1],q[2]+A([0,.10,0]),*q[3:])   # que toquen la quilla. Y en el de proa, la cuña de babor la mete el dueño
        for sg in(1,-1):   # las imadas: dos vigas ensebadas por las que baja, calzadas, y la anguila que va con el casco
            P(barre([[sg*1.05,TI+.02,-17.4],[sg*1.05,TI+.02,-9.6],[sg*1.05,TI+.02,0],[sg*1.05,TI+.02,8.6]],redondo(.34,.22,.02)),'roble','roble2',.08)
            for z in np.arange(-17.2,8.6,1.7):P(caja((sg*1.05,TI-.10,z),(1.05,.14,.24),None,.014),'roble','oscura',.1)
    with P.grupo('basada'):
        for sg in(1,-1):
            P(barre([[sg*1.05,TI+.22,-5.6],[sg*1.05,TI+.22,0],[sg*1.05,TI+.22,5.2]],redondo(.30,.18,.02)),'roble','claro',.08)
            for z in(-4.6,-2.4,-.2,2.,4.2):
                y=-1.35;x=XBm(z,y);P(barre([[sg*1.05,TI+.30,z],[sg*(x+.05),y,z]],redondo(.15,.15,.014),(0,0,1)),'roble','costilla',.1)
    with P.grupo('puntales'):
        for z in(-6.2,-2.6,1.2,4.6):
            for sg in(1,-1):
                if not(z==1.2 and sg==1):G.puntal(P,z,sg)
    with P.grupo('ultimo'):G.puntal(P,1.2,1)
XBm=lambda z,y:media(z,y)
def poste(P):
    with P.grupo('poste'):   # el cartel: dos pies y una tabla. Origen, el suelo, entre los dos
        for x in(-.62,.62):P(barre([[x,-.35,0],[x,.9,0],[x,1.72,0]],redondo(.09,.09,.014),(0,0,1)),'roble','oscura',.08)
        for k in range(3):P(caja((0,1.02+k*.232,.062),(1.62,.226,.036),None,.009),'roble',('claro','forro','claro')[k],.08)
        for x in(-.62,.62):
            for k in range(3):
                for d in(-.06,.06):clavo(P,(x,1.02+k*.232+d,.081),(0,0,1),.010,.004)
    with P.grupo('moneda'):
        P(torno([(.001,-.0022),(.0175,-.0022),(.0190,-.0012),(.0190,.0012),(.0175,.0022),(.0160,.0014),(.001,.0014)],28),'bronce','bronce',.02)
        P(barre([[-.009,.0018,0],[0,.0022,0],[.009,.0018,0]],redondo(.0026,.0012,.0004),(0,1,0)),'bronce','bronce',.02);P(barre([[0,.0018,-.011],[0,.0022,0],[0,.0018,.008]],redondo(.0026,.0012,.0004),(0,1,0)),'bronce','bronce',.02)
    with P.grupo('cuna'):   # la cuña que aprieta la quilla sobre su picadero. Origen: la punta; entra hacia -x
        P(cose([[(0,0,z),(0,.030,z),(.36,.128,z),(.36,0,z)] for z in(-.055,.055)]),'roble','claro',.05)
    with P.grupo('maza'):   # la maza de ribera. Origen: el centro de la cara que pega; +z hacia atrás, el mango hacia -y
        P(torno(suave([(.001,0),(.066,.0),(.074,.008),(.076,.05),(.079,.12),(.076,.19),(.074,.232),(.066,.24),(.001,.24)],2),24).en((0,0,0),rot(PI/2,0,0)),'roble','oscura',.04)
        for z in(.030,.210):P(anillo([(.0745,z-.014),(.0815,z-.014),(.0815,z+.014),(.0745,z+.014)],28).en((0,0,0),rot(PI/2,0,0)),'hierro','hierro')
        P(barre([[0,.10,.12],[0,.0,.12],[0,-.2,.12],[0,-.55,.12],[0,-.86,.12]],redondo(.038,.046,.013,2),(1,0,0),[.9,1.,.9,.88,1.04]),'roble','claro',.03)
if __name__=='__main__':
    P=Barco(77);grada_(P);armazon(P);forro(P);n=len(P.p)
    CU.cubierta(P);P.p[n:]=[('cubierta',*p[1:]) if p[0] in('casco','cubierta') else p for p in P.p[n:]];poste(P)
    g={};[g.__setitem__(p[0],g.get(p[0],0)+len(p[3])) for p in P.p];print({k:v for k,v in g.items() if k[0] not in'tbc' or k in('cubierta','basada','baos')},'total',sum(g.values()))
    fuera=('molinete','ancla','lumbre','vidrios','rosa','timon');P.p=[p for p in P.p if p[0] not in fuera]
    chicas=[p for p in P.p if np.linalg.norm(p[2].max(0)-p[2].min(0))>.05 or p[0] in('moneda','poste','cuna','maza')];print('sin clavos',sum(len(p[3]) for p in P.p),'->',sum(len(p[3]) for p in chicas));P.p=chicas
    b=tuple(sorted({p[0] for p in P.p if p[0][0]=='b' and p[0][1:].isdigit()}))
    saca_barco(P,'obra_b.glb',{},1.6,('poste','moneda','ultimo','cuna','maza',*b),16)
    import subprocess;subprocess.run(['gltfpack','-i','obra_b.glb','-o','obra_cuter.glb','-si','0.35','-se','0.0003','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True);print(os.path.getsize('obra_cuter.glb')/1e6,'MB')
