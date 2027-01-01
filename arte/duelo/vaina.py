"""La vaina del sable, con su tahalí corto: lo que cuelga del cinto. Cuero cosido por detrás, brocal con su botón, contera con gota, y la bolsa de cuero que la sujeta.
Medidas de quien lo lleva: origen donde pisa el cinto; x, hacia fuera del cuerpo; y, arriba; z, adelante. El sable va dentro, en su sitio (EJES y BOCA, los mismos que en src/juego/cinto.js).
El cuero va en gris claro: el color de cada modelo se le pone en el juego. python3 vaina.py -> ../../rec/vaina.glb"""
import sys,subprocess;sys.path.insert(0,'../cuter2')
from base import *
lee=lambda x,p:np.interp(x,[q[0] for q in p],[q[1] for q in p])
IN=math.radians(36);D=A([0,-math.cos(IN),-math.sin(IN)]);E=A([0,-math.sin(IN),math.cos(IN)]);X=A([-1.,0,0]);R=np.stack([X,D,E],1);BOCA=A([.064,-.062,.022]);O=BOCA-D*.070
CU='#c4c0bb';ME='#8b8e92'
L0,L1=.0705,.702
def eje(y):t=max(0,(y-.066)/.615);return -.052*t**2.1+lee(t,[(0,.0035),(.8,.0032),(1,.003)])
def seccion(y,g=0.,n=26,k=1.):
    """óvalo apuntado: el lomo redondo, el filo más fino"""
    t=(y-L0)/(L1-L0);h=lee(t,[(0,.0232),(.35,.0220),(.80,.0208),(.93,.0165),(1,.0105)])*k+g;e=lee(t,[(0,.0082),(.5,.0070),(.9,.0060),(1,.0050)])*k+g;c=eje(y);o=[]
    for i in range(n):
        a=-2*PI*i/n;s,u=math.sin(a),math.cos(a);o.append((e*math.copysign(abs(s)**.86,s)*(1-.16*u),y,c+h*u))
    return o
def vaina(P):
    ys=np.r_[L0+.004,np.linspace(L0+.01,.60,26),np.linspace(.60,L1-.012,9)[1:]]
    P(cose([seccion(y) for y in ys]),'liso',CU,.0)
    # la costura, por la cara de dentro: un cordoncillo de cuero y las puntadas
    q=[((.0082*.98),y,eje(y)) for y in np.linspace(.13,.605,40)];q=[(max(.0062,x-.0016*((y-.13)/.48)),y,z) for x,y,z in q]
    P(tubo(q,.0013,6),'liso','#a9a59f',.0)
    for y in np.arange(.14,.60,.0125):
        c=eje(y);x=(lee((y-L0)/(L1-L0),[(0,.0082),(.5,.0070),(.9,.0060)])+.0006)
        for s in(-1,1):P(tubo([(x-.0012,y-.003,c+s*.0036),(x+.0004,y,c+s*.0036),(x-.0012,y+.003,c+s*.0036)],.00065,5),'cabo','#d8c9a4',.0)
    # dos filetes en hueco por la cara de fuera: bordones que siguen la curva
    for s in(-1,1):P(tubo([(-lee((y-L0)/(L1-L0),[(0,.0076),(.5,.0066),(.9,.0054)]),y,eje(y)+s*.0092) for y in np.linspace(.225,.585,34)],.0010,6),'liso','#aeaaa4',.0)
def herrajes(P):
    # brocal: chapa con el borde de la boca vuelto y el filete de abajo en pico
    fi=[(L0-.0030,-.0045),(L0-.0038,-.001),(L0-.0034,.0022),(L0-.001,.0030),(L0+.002,.0022),(L0+.006,.0015),(L0+.030,.0015),(L0+.036,.0016),(L0+.038,.0028),(L0+.041,.0030),(L0+.044,.0026),(L0+.0455,.0004)]
    P(cose([seccion(y,g) for y,g in fi]),'hierro',ME,.0,.8)
    P(cose([[(x*.62,y,eje(y)+(z-eje(y))*.80) for x,_,z in seccion(y)] for y in(L0-.0046,L0-.0030)]),'liso','#0d0c0c',.0)   # la boca: con el sable fuera se ve el hueco
    P(torno(suave([(.001,0),(.0042,0),(.0034,.0030),(.0034,.0052),(.0068,.0070),(.0074,.0090),(.0050,.0112),(.001,.0120)],3),18).en((-.0082,L0+.021,eje(L0+.021)),rot(0,0,PI/2)),'hierro',ME,.0)
    for y in(L0+.0095,L0+.0325):P(tubo([(r_[0]*1.0,y,r_[2]) for r_ in seccion(y,.0016)]+[seccion(y,.0016)[0]],.0008,6),'hierro','#9fa2a6',.0)
    # contera: abraza la punta, con remate en gota
    fi=[(.598,.0004),(.5995,.0024),(.602,.0030),(.605,.0027),(.607,.0015),(.625,.0015),(.650,.0015),(.672,.0016),(.688,.0016),(.697,.0014),(.702,.0002)]
    S=[seccion(y,g) for y,g in fi];c=eje(L1);S+=[[(x*k,L1+h,c+(z-c)*k) for x,_,z in S[-1]] for h,k in((.0012,.93),(.0026,.78),(.0036,.55),(.0040,.30))];P(cose(S),'hierro',ME,.0,.8)
    P(torno(suave([(.001,-.002),(.0042,.0005),(.0050,.0040),(.0036,.0072),(.0056,.0100),(.0064,.0130),(.0048,.0165),(.001,.0185)],3),18).en((0,L1+.002,c)),'hierro',ME,.0)
    for y in(.6125,.676):P(tubo(seccion(y,.0016)+[seccion(y,.0016)[0]],.0008,6),'hierro','#9fa2a6',.0)
def tahali(P):
    """en las medidas de quien lo lleva: la presilla que abraza el cinto y la hoja de cuero que baja hasta la bolsa"""
    def S(y,g=0.,n=26):return [O+R@A(q,float) for q in seccion(y,g,n)]
    # bolsa: una funda corta alrededor de la vaina, entre el brocal y un palmo más abajo, con los cantos doblados
    y0,y1=L0+.0485,L0+.128;P(cose([S(y,g) for y,g in((y0,.0006),(y0+.0008,.0030),(y0+.003,.0037),(y0+.007,.0030),(y0+.03,.0030),(y1-.007,.0030),(y1-.003,.0037),(y1-.0008,.0030),(y1,.0006))]),'liso',CU,.0)
    for dy in(.0095,-.0095):
        y=(y0 if dy>0 else y1)+dy;q=S(y,.0034,52)
        for i in range(0,52,2):P(tubo([q[i],(q[i]+q[(i+1)%52])/2*1.0,q[(i+1)%52]],.0007,5),'cabo','#d8c9a4',.0)
    # hoja: del cinto a la bolsa, ensanchando; sale del lomo de la cinta y se mete detrás de la vaina
    cB=O+R@A([0,(y0+y1)/2,eje((y0+y1)/2)]);G=[];n=22;m=11
    p0=A([.0075,.026,.0]);p1=A([.0125,-.008,.0]);p3=cB+A([-.0105,.012,.0]);p2=(p1+p3)/2+A([-.004,-.004,0]);C=curva([p0,p1,p2,p3,cB+A([-.0105,-.030,-.012])],n)
    for i in range(n):
        t=i/(n-1);w=lee(t,[(0,.030),(.25,.027),(.55,.034),(.8,.046),(.93,.044),(1,.030)]);G.append([C[i]+A([.0015*math.sin(PI*u*3)*t*(1-t)*3,0,0])+(A([0,0,1.])*(1-.55*t)+E*.55*t)*w*(2*u-1) for u in np.linspace(0,1,m)])
    P(lamina(G,.0034),'liso',CU,.0)
    G=A(G)
    for j,s in((0,1),(m-1,-1)):
        q=[G[i,j]+(G[i,j+s]-G[i,j])*.45+A([.0006,0,0]) for i in range(1,n-3)];q=curva(q,60)
        for i in range(0,58,2):P(tubo([q[i],(q[i]+q[i+1])/2+A([.0006,0,0]),q[i+1]],.0007,5),'cabo','#d8c9a4',.0)
    # presilla: pasa por encima del cinto, baja por dentro y vuelve; se cierra con dos remaches
    pr=curva([(.0095,-.022,0),(.0092,.0,0),(.0088,.0245,0),(.0045,.0305,0),(-.0005,.0270,0),(-.0012,.0,0),(-.0008,-.0270,0),(.0040,-.0300,0),(.0088,-.0262,0)],40)
    P(barre(pr,redondo(.0030,.056,.0012,2),(0,0,1)),'liso','#b9b5b0',.0)
    for z in(-.019,.019):P(torno([(.001,0),(.0052,.0002),(.0046,.0024),(.0022,.0034),(.001,.0036)],14).en((.0118,.013,z),rot(0,0,-PI/2)),'hierro',ME,.0)
if __name__=='__main__':
    P=Barco(1710)
    with P.grupo('vaina'):
        with P.en(O,R):vaina(P);herrajes(P)
        tahali(P)
    with P.grupo('hebilla'):   # aparte: va delante, en el cinto. x fuera, y arriba, z a lo largo
        P(barre([(.0055,.0270*a,.0215*b) for a,b in [(math.copysign(abs(math.cos(t))**.55,math.cos(t)),math.copysign(abs(math.sin(t))**.55,math.sin(t))) for t in np.linspace(0,2*PI,41)[:-1]]]+[(.0055,.0270,0)],[(.0030*math.cos(t),.0030*math.sin(t)) for t in np.linspace(0,2*PI,9)[:-1]],(1,0,0)),'hierro',ME,.0)
        P(tubo([(.0055,-.0270,-.004),(.0055,.0270,-.004)],.0026,8),'hierro',ME,.0);P(tubo(curva([(.0066,0,-.004),(.0098,0,.008),(.0094,0,.019),(.0078,0,.0235)],12),np.linspace(.0024,.0017,12),8),'hierro','#9fa2a6',.0)
        P(caja((.0068,0,-.040),(.0030,.050,.010),None,.0012,1,2),'liso','#b9b5b0',.0)   # trabilla que sujeta el cabo del cinto
    print('piezas',len(P.p),'triángulos',sum(len(p[3]) for p in P.p),'abiertas',P.malas);saca_barco(P,'/tmp/vaina.glb',{},.10,(),32);subprocess.run([sys.argv[1] if len(sys.argv)>1 else 'gltfpack','-i','/tmp/vaina.glb','-o','../../rec/vaina.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True)
