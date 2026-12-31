"""Lo que se lleva en brazos además del barrilito: caja, saco y fardo. Con los materiales del barco; sale a rec/carga.glb. python3 carga.py, desde esta carpeta.
Origen en el suelo, en el centro; caben donde cabe el barrilito (radio .19, alto .46)."""
import sys,subprocess;sys.path.insert(0,'../cuter2')
from base import *
from casco import clavo
def caja_(P,w=.40,h=.41,d=.32):
    r=P.r;n=3
    for sx,sz,L in((0,1,w),(0,-1,w),(1,0,d),(-1,0,d)):
        for k in range(n):P(caja((sx*(w/2-.008),h*(k+.5)/n,sz*(d/2-.008)),(L-.018 if sz else .015,h/n-.005,.015 if sz else L-.018),rot(r.uniform(-.004,.004),0,0),.003,0 if sz else 2),'roble','#a97f50',.13)
    for k in range(3):P(caja((0,h+.002,-d/2+d*(k+.5)/3),(w-.004,.016,d/3-.005),None,.003,0),'roble','#a97f50',.13)
    P(caja((0,.012,0),(w-.02,.02,d-.02),None,.003),'roble','#8a6440')
    for sx in(-1,1):
        for sz in(-1,1):
            P(caja((sx*(w/2-.028),h/2,sz*(d/2+.005)),(.052,h+.006,.013),None,.004,1),'roble','#94693f',.08);P(caja((sx*(w/2+.005),h/2,sz*(d/2-.022)),(.013,h+.006,.046),None,.004,1),'roble','#94693f',.08)
            for y in(.05,h/2,h-.05):
                for q in(-.012,.012):clavo(P,(sx*(w/2-.028)+q,y,sz*(d/2+.0115)),(0,0,sz),r=.005,h=.003)
        P(caja((sx*(w/2-.06),h+.016,0),(.05,.013,d-.01),None,.004,2),'roble','#94693f',.08)
        # asa de cabo en cada testero
        soga(P,[(sx*(w/2+.010),h*.62,-.075),(sx*(w/2+.034),h*.52,-.040),(sx*(w/2+.040),h*.49,0),(sx*(w/2+.034),h*.52,.040),(sx*(w/2+.010),h*.62,.075)],.009)
        for z in(-.075,.075):P(torno([(.002,-.012),(.013,-.010),(.016,.0),(.013,.010),(.002,.012)],10).en((sx*(w/2+.012),h*.625,z),rot(0,0,PI/2)),'cabo','cabo2')
def _bulto(P,fila,ny,n,col,e=1.):
    """pellejo de tela cerrado: fila(v,a) da el punto; v de 0 (abajo) a 1 (arriba)"""
    P(cose([[fila(v,a) for a in -np.arange(n)*2*PI/n] for v in np.linspace(0,1,ny)]),'lana',col,.04,e)
def saco_(P,h=.46,r=.185):
    """saco de arpillera lleno de grano: base ancha con las dos orejas de la costura, panza vencida y boca fruncida con su vuelta de cabo"""
    pf=suave([(.02,0),(.72,.004),(.98,.035),(1.06,.12),(1.09,.26),(1.06,.42),(.98,.56),(.80,.68),(.52,.765),(.30,.80),(.235,.825),(.25,.86),(.40,.93),(.47,.985),(.40,.99),(.20,.93),(.02,.90)],4);m=len(pf)
    def fila(v,a):
        k=min(m-1,int(round(v*(m-1))));q,y=pf[k];c,s=math.cos(a),math.sin(a);cu=math.exp(-((y-.72)/.17)**2)   # pliegues que nacen de la boca
        cu*=1. if y<.80 else .8;sup=1. if y>.80 else 0
        g=1+cu*(.115*math.sin(9*a+1.3*math.sin(2*a))+.05*math.sin(17*a+.7))+.028*math.sin(3*a+y*7)+.022*math.sin(5*a-y*11+1)+sup*.10*math.sin(7*a+2)
        g+=.17*max(0,abs(c))**9*math.exp(-((y-.05)/.075)**2)          # orejas de abajo
        g+=.030*math.sin(2*a+.6+26*y)*math.exp(-((y-.36)/.22)**2)      # arrugas de la panza
        return ((r*q*g*c*1.04+.018*y),h*(y-.030*(1-abs(c))*(.35<y<.7)*math.sin(PI*(y-.35)/.35)+.02*math.sin(4*a+1)*sup),r*q*g*s*.88)
    _bulto(P,fila,m,54,'#bfa67c',.8)
    for k in range(3):P(aro(.0475+.003*(k==1),.0068,22,7).en((.015,h*(.806+.0165*k),0),rot(.05*(k-1),0,.03*k),A([1.04,1,.90])),'cabo','cabo2',soga=.0068)
    soga(P,[(.03,h*.82,.044),(.045,h*.80,.075),(.05,h*.72,.098),(.055,h*.64,.128)],.0062);soga(P,[(.0,h*.82,.044),(-.012,h*.79,.078),(-.02,h*.70,.108)],.0062)
def fardo(P,w=.42,h=.40,d=.32):
    """fardo de arpillera apretado con dos cabos cruzados: la tela se hunde donde aprietan y hace arrugas a los lados"""
    f=lambda a,p:math.copysign(abs(a)**p,a);X=(-.27,.27);S=[];n=60;xs=np.concatenate([[-1.,-.995,-.97,-.93],np.linspace(-.88,.88,33),[.93,.97,.995,1.]])
    for i,x in enumerate(xs):
        e=max((1-abs(x)**9)**.33 if abs(x)<1 else 0,.05 if abs(x)>=1 else .62);ap=1-sum(.115*math.exp(-((x-c)/.075)**2) for c in X)+.02*math.cos(x*5);ar=sum(math.exp(-((abs(x-c)-.13)/.09)**2) for c in X)
        S.append([(x*w/2+.007*math.sin(3*a+1)*(abs(x)<.98)+.010*math.sin(2*a)*x,h/2+h/2*ap*e*f(math.sin(a),.42)*(1+.016*ar*math.sin(16*a+x*9)+.018*math.sin(4*a+x*5)+.012*math.sin(7*a-x*11)),d/2*ap*e*f(math.cos(a),.42)*(1+.018*ar*math.sin(14*a-x*7)+.016*math.sin(5*a+x*6))) for a in np.arange(n)*2*PI/n])
    P(cose(S),'lana','#b39a72',.04,.8);pass
    for c in X:
        q=[(c*w/2,h/2+(h/2*.885+.003)*f(math.sin(a),.42),(d/2*.885+.003)*f(math.cos(a),.42)) for a in np.linspace(0,2*PI,73)];soga(P,q,.0088,suave_=False)
    soga(P,[(-w/2*1.0,h*.50,0),(-w/2*.985,h*.80,.004),(-w/2*.90,h*.965,.004),(-.057,h*.945,.0),(0,h*1.012,0),(.057,h*.945,0),(w/2*.90,h*.965,-.004),(w/2*.985,h*.80,-.004),(w/2*1.0,h*.50,0)],.0082)
    P(torno(suave([(.002,-.016),(.016,-.012),(.021,0),(.016,.012),(.002,.016)],2),14).en((-.057,h*.955,0)),'cabo','cabo2')
if __name__=='__main__':
    P=Barco(1712)
    # separados tres metros, para que el hueco de uno no manche a otro; al juego llegan cada uno en su origen
    O=dict(caja=(-3,0,0),fardo=(0,0,0),saco=(3,0,0))
    for g,f in(('caja',caja_),('fardo',fardo),('saco',saco_)):
        with P.grupo(g),P.en(O[g]):f(P)
    print(P.malas);saca_barco(P,'/tmp/carga.glb',O,.6,(),28)
    subprocess.run(['gltfpack','-i','/tmp/carga.glb','-o','../../rec/carga.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True)
