"""El tablado de esgrima de Puerto Aldaba: un muelle corto de tablas, sin barandilla (de ahí se cae uno al agua), con el armero de los sables de práctica,
la escala para salir del agua, el farol y la raya de cal que marca la liza. Con los materiales del barco; sale a rec/tablado.glb. python3 tablado.py [gltfpack], desde esta carpeta.
Origen: en el eje del tablado, a la altura de la plaza y en la z del puerto (el borde del malecón está en z = -1.73). Las medidas de la liza, en src/logica/duelo_reglas.js."""
import sys,subprocess;sys.path.insert(0,'../cuter2')
from base import *
from casco import clavo,farol
Z0,Z1,BW,Y=-1.74,12.22,2.32,.02          # de dónde a dónde, medio ancho y altura del paso
PIL=(.75,4.4,8.05,11.78);AGUA=-1.655
def pilote(P,x,z,y1,r=.155):
    n=P.r;d=n.uniform(-.012,.012);f=lambda y:(x+d*(y1-y),y,z+d*.6*(y1-y));ys=[-4.6,-3,AGUA-.35,AGUA-.05,AGUA+.25,-.9,-.4,y1-.05,y1];rs=[r*1.02,r*1.05,r*1.07,r*1.03,r*.99,r,r*.98,r*.97,r*.88]
    P(tubo([f(y) for y in ys],[q*n.uniform(.985,1.015) for q in rs],16),'roble','#6d5038',.08)
    for y in(AGUA-.30,AGUA-.12,AGUA+.06):            # barba de verdín y lapas a la altura del agua
        a=n.uniform(0,6.28);P(tubo([(f(y)[0]+(r*1.07)*math.cos(a+k*.5),y+n.uniform(-.05,.05),f(y)[2]+(r*1.07)*math.sin(a+k*.5)) for k in range(9)],[.006]+[.016]*7+[.006],6),'roble','#3f4a2f',.1)
def tablas(P):
    n=P.r;z=Z0;k=0
    while z<Z1-.05:
        w=min(n.uniform(.225,.275),Z1-z);e0,e1=n.uniform(-.045,.03,2);y=Y-.0365+n.uniform(-.003,.003);col='#a47c55' if n.random()>.12 else '#bd9569' if n.random()>.5 else '#7f6247'
        P(caja(((e1-e0)/2,y,z+w/2),(2*BW+e0+e1,.073,w-n.uniform(.006,.012)),rot(n.uniform(-.004,.004),n.uniform(-.003,.003),n.uniform(-.0015,.0015)),.010,0,2),'roble',col,.12)
        for x in(-1.95,0,1.95):
            for q in(.28,.72):clavo(P,(x+n.uniform(-.02,.02),y+.0365,z+w*q),(0,1,0),r=.011,h=.004)
        z+=w;k+=1
    return k
def armazon(P):
    for x in(-1.95,0,1.95):
        for a,b in((Z0+.02,PIL[1]+.3),(PIL[1]+.31,PIL[2]+.3),(PIL[2]+.31,Z1-.06)):P(caja((x+P.r.uniform(-.01,.01),Y-.19,(a+b)/2),(.17,.22,b-a),None,.014,2,2),'roble','#7a5a3f',.07)
    for i,z in enumerate(PIL):
        P(caja((0,Y-.41,z),(2*BW+.36,.21,.20),None,.016,0,2),'roble','#6f5139',.07)
        for s in(-1,1):
            alto=(1.12 if s<0 else 2.62) if i==3 else Y-.315;pilote(P,s*1.98 if i<3 else s*1.90,z,alto)
            # tornapunta hacia el eje y perno que cose la viga al pilote
            P(barre([(s*1.93,-1.42,z+.13),(s*.62,Y-.50,z+.13)],redondo(.11,.09,.012),(0,0,1)),'roble','#7a5a3f',.07)
            P(torno([(.002,-.16),(.024,-.155),(.024,-.135),(.011,-.13),(.011,.13),(.024,.135),(.024,.155),(.002,.16)],10).en((s*1.98,Y-.41,z),rot(PI/2,0,0)),'hierro','#4a4541',.05)
def raya(P):
    """la raya de cal, gastada de pisarla: trazos cortos, cada uno en su tabla"""
    n=P.r;x=-2.18
    while x<2.1:
        l=n.uniform(.16,.42);h=n.uniform(.035,.052);pf=[(x+l*t,(1 if t in(0,1) else n.uniform(.75,1.1))) for t in np.linspace(0,1,7)];G=[[(a,Y+.0022,1.0+s*h/2*b+n.uniform(-.003,.003)) for a,b in pf] for s in(-1,1)];P(lamina(G,.0024),'cal' if False else 'pintada','#e9e2d0',.05);x+=l+n.uniform(.008,.05)
def escala(P,x=-BW-.055,z=9.6):
    for s in(-.19,.19):P(caja((x,-1.28,z+s),(.052,3.05,.075),rot(0,0,.03),.010,1,2),'roble','#80603f',.08)
    for k in range(9):P(tubo([(x+.02*(1-k/3)*-.6,Y-.16-k*.30,z-.205),(x+.02*(1-k/3)*-.6,Y-.16-k*.30,z+.205)],.0185,10),'roble','#936f49',.1)
    for s in(-.19,.19):P(tubo(curva([(x-.0,Y-.12,z+s),(x-.01,Y+.012,z+s),(x+.04,Y+.028,z+s),(x+.22,Y+.012,z+s)],12),.011,8),'hierro','#4a4541',.03)
def cabeza(P):
    """el pilote bajo de la punta, con su cabo enrollado, y el del farol, con el pescante"""
    x,z=-1.90,PIL[3];P(torno(suave([(.002,.075),(.10,.070),(.150,.045),(.163,.010),(.158,-.05),(.002,-.055)],2),18).en((x,1.115,z)),'roble','#6d5038',.06)
    for k in range(5):P(aro(.170+.002*(k%2),.0165,30,8).en((x,.40+.034*k,z),rot(.03*math.sin(k*2),0,.03*math.cos(k*3))),'cabo','cabo',soga=.0165)
    soga(P,[(x+.165,.42,z+.05),(x+.19,.25,z+.03),(x+.185,.06,z-.05),(x+.26,Y+.018,z-.20),(x+.46,Y+.017,z-.30),(x+.60,Y+.017,z-.16),(x+.47,Y+.017,z-.03),(x+.33,Y+.017,z-.12),(x+.42,Y+.030,z-.24),(x+.62,Y+.017,z-.36)],.0155)
    x=1.90;P(torno(suave([(.002,.06),(.09,.052),(.142,.025),(.150,-.02),(.002,-.03)],2),18).en((x,2.62,z)),'roble','#6d5038',.06)
    P(barre([(x-.05,2.36,z),(x-.62,2.36,z)],redondo(.07,.06,.010),(0,1,0)),'roble','#7a5a3f');P(barre([(x-.10,1.98,z),(x-.42,2.33,z)],redondo(.055,.05,.008),(0,0,1)),'roble','#7a5a3f')
    for q in(0,):P(tubo(curva([(x-.56,2.33,z),(x-.56,2.27,z+.012),(x-.56,2.235,z),(x-.56,2.25,z-.012)],10),.007,7),'hierro','#4a4541')
    farol(P,x-.56,1.86,z,1.05,True)
def armero(P,x=1.80,z=.05):
    """el armero: dos pies con zapata, larguero de muescas, repisa. Los seis sables los cuelga el juego (duelo_vista.js), que ya tiene el modelo"""
    with P.en((x,Y,z),R=rot(0,-PI/2,0)):      # de cara al eje del tablado
        W=1.20
        for s in(-1,1):
            P(caja((s*W/2,.72,0),(.075,1.44,.085),None,.010,1,2),'roble','#6b4a30');P(caja((s*W/2,.045,.02),(.095,.09,.46),None,.018,2,2),'roble','#5f4229');P(barre([(s*W/2,.08,.20),(s*W/2,.40,.035)],redondo(.05,.045,.007),(1,0,0)),'roble','#6b4a30')
            P(torno(suave([(.002,.075),(.018,.070),(.030,.045),(.024,.018),(.036,.004),(.036,-.004),(.002,-.006)],2),16).en((s*W/2,1.445,0)),'roble','#7b5636')
        P(caja((0,1.36,-.005),(W+.02,.10,.035),None,.010,0,2),'roble','#7b5636');P(caja((0,.30,.055),(W-.07,.03,.15),None,.008,0,2),'roble','#7b5636');P(caja((0,.335,.128),(W-.07,.05,.018),None,.006,0,2),'roble','#6b4a30')
        N=6;xs=[(k-(N-1)/2)*.185 for k in range(N)]
        for k in range(N+1):      # los dientes que separan las hojas: la guarda descansa encima
            a=(k-N/2)*.185;P(caja((a,1.115,.055),(.150 if 0<k<N else .11,.032,.115),None,.008,2,2),'roble','#7b5636')
        P(caja((0,1.105,.0),(W-.05,.075,.030),None,.007,0,2),'roble','#6b4a30')
def cubo(P,x=1.62,z=-1.18):
    with P.en((x,Y,z),ry=.4):
        n=14
        for k in range(n):
            a=2*PI*k/n;q=[(math.cos(a)*r,y,math.sin(a)*r) for r,y in((.118,.002),(.150,.30))];P(barre(q,redondo(.0150,2*PI*.134/n-.002,.003),(math.cos(a),0,math.sin(a))),'roble','#94693f',.12)
        P(torno([(.002,.02),(.118,.02),(.118,.036),(.002,.036)],18),'roble','#7a5a3f')
        for y,r in((.07,.1345),(.23,.1515)):P(aro(r,.0075,30,6).en((0,y,0),None,(1,1.7,1)),'hierro','#5a544e')
        soga(P,[(math.cos(t)*.152,.27+.21*math.sin(t),.012*math.sin(t*3)) for t in np.linspace(0,PI,15)],.0085)
        P(torno([(.002,.215),(.138,.215),(.138,.222),(.002,.222)],24),'liso','#5f7f86',.0)
        G=[[(.10+.055*v+.012*math.sin(u*7),.31-.02*u*u-.17*max(0,v)**1.4,.10*u+.010*math.sin(v*6+u*3)) for u in np.linspace(-1,1,13)] for v in np.linspace(-1,1,13)];P(lamina(G,.0035),'lona','#cfc4a6',.05)      # el trapo, sobre el borde
def adujada(P,x=-1.78,z=-1.12):
    for j in range(3):
        for k in range(5-j):P(aro(.27-.034*k-.010*j,.0170,34,7).en((x+.004*math.sin(j*3+k),Y+.0175+.031*j,z+.004*math.cos(k*2+j))),'cabo','cabo2',soga=.0170)
    soga(P,[(x+.24,Y+.08,z+.06),(x+.30,Y+.035,z+.13),(x+.42,Y+.017,z+.16),(x+.50,Y+.017,z+.06)],.0168)
if __name__=='__main__':
    P=Barco(1713)
    with P.grupo('tablado'):k=tablas(P);armazon(P);raya(P);escala(P);cabeza(P);cubo(P);adujada(P)
    with P.grupo('armero'):armero(P)
    print('tablas',k,'triángulos',sum(len(p[3]) for p in P.p),'piezas',len(P.p),'abiertas',P.malas);saca_barco(P,'/tmp/tablado.glb',{},1.2,(),28)
    subprocess.run([sys.argv[1] if len(sys.argv)>1 else 'gltfpack','-i','/tmp/tablado.glb','-o','../../rec/tablado.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True)
