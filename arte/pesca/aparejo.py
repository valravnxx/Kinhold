"""El aparejo de la red en la balandra: los dos puntales, la percha, los corchos, los plomos, la cesta y el montón de red cobrada. Con el taller y los materiales de la balandra.
python3 aparejo.py -> ../../rec/aparejo_red.glb y Aparejo.blend"""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','balandra'))
from base import *
class _K(dict):
    def __missing__(s,k): return lin(k)
K=_K(K); import base; base.K=K   # los colores sueltos, en hexadecimal
LP,AL=3.30,2.52   # largo de la percha; altura de su eje sobre cubierta
def puntal(P):
    """puntal de horquilla, plantado en su carlinga. Origen: la cubierta"""
    P(caja((0,.035,0),(.30,.07,.24),None,.014,n=2),'roble','roble2',.08); P(caja((0,.085,0),(.19,.05,.17),None,.012,n=2),'roble','oscura',.08)
    for x in(-.11,.11):
        for z in(-.08,.08): P(torno([(.001,.004),(.011,.003),(.012,0),(.012,-.01),(.001,-.012)],10).en((x,.072,z)),'hierro','hierro')
    pf=redondo(.086,.086,.018,2); P(barre([[0,.06,0],[0,.30,0],[0,.9,0],[0,1.6,0],[0,2.20,0],[0,2.36,0]],pf,(0,0,1),[1.0,1.02,1.,.96,.92,.98]),'roble','claro',.05)
    # la horquilla: dos orejas nacidas del mismo palo
    for s in(1,-1): P(barre(curva([(s*.018,2.24,0),(s*.040,2.36,0),(s*.082,2.45,0),(s*.092,2.54,0),(s*.086,2.63,0)],9),redondo(.040,.076,.012,2),(0,0,1),[.8,.95,1,1,1,.98,.95,.9,.72]),'roble','claro',.05)
    P(anillo([(.052,2.205),(.0575,2.205),(.0575,2.250),(.052,2.250)],24),'hierro','hierro')
    for k in range(5): P(aro(.056,.0075,24,7).en((0,2.05+k*.0150,0)),'cabo','cabo2',.05,soga=.0075)
    soga(P,[(.057,2.05,.010),(.072,2.00,.022),(.064,1.90,.040),(.070,1.80,.034)],.0065,'cabo2')
    # tornapuntas hacia la borda
    P(barre([[.02,1.10,0],[.44,.10,0]],redondo(.055,.055,.010),(0,0,1)),'roble','roble2',.06); P(caja((.45,.035,0),(.20,.07,.16),None,.012,n=2),'roble','roble2',.08); P(caja((.03,1.12,0),(.13,.05,.10),rot(0,0,-.4),.010),'roble','oscura',.08)
def percha(P):
    """la percha por donde corre la red: gastada en el centro. Origen: su centro; a lo largo de z"""
    z=np.linspace(-LP/2,LP/2,25); r=.056+.004*np.cos(z*1.9)-.0035*np.exp(-(z/.8)**2)+.0012*np.sin(z*9.); r[0]=r[-1]=.046; P(tubo([(0,.0025*math.sin(q*3),q) for q in z],r,20,(1,0,0)),'roble','palo',.03)
    for s in(1,-1):
        for k in range(7): P(aro(.0625,.0068,26,7).en((0,0,s*(1.30+k*.0136)),rot(PI/2,0,0)),'cabo','cabo2',.06,soga=.0068)
        soga(P,[(.066,0,s*1.40),(.075,-.06,s*1.405),(.060,-.15,s*1.41),(.064,-.27,s*1.40)],.0062,'cabo2')
def corcho(P):
    """corcho de la relinga alta: tres rodajas enfiladas, a lo largo de y. Origen: el centro"""
    r_=np.random.default_rng(4)
    for k in(-1,0,1):
        n=22; pf=[(.001,-.0155),(.034,-.0155),(.0385,-.0115),(.0395,0),(.0385,.0115),(.034,.0155),(.001,.0155)]; t=-np.arange(n)*2*PI/n; w=1+.035*np.sin(t*3+k)+.02*np.sin(t*5+2*k); P(cose([np.stack([max(r,1e-4)*w*np.cos(t),np.full(n,y+k*.0322),max(r,1e-4)*w*np.sin(t)],1) for r,y in suave(pf,2)]).en((.002*k,0,-.0015*k),rot(.03*k,k,.02)),'roble','#9a6f45',.14,e=.5)
    for y in(-.055,.055): P(torno(suave([(.001,-.011),(.011,-.009),(.0145,0),(.011,.009),(.001,.011)],3),12).en((0,y,0)),'cabo','cabo2',soga=.006)
def plomo(P):
    """plomada de la relinga baja: chapa de plomo arrollada y machacada. Origen: el centro"""
    n=20; t=-np.arange(n)*2*PI/n; F=[]
    for y,r in((-.036,.001),(-.036,.0125),(-.032,.0165),(-.018,.0178),(-.004,.0166),(.010,.0182),(.024,.0170),(.032,.0163),(.036,.0125),(.036,.001)): F.append(np.stack([r*(1+.10*np.cos(2*t+.4)+.05*np.sin(5*t+y*90))*np.cos(t),np.full(n,y)+.0008*np.sin(4*t),r*(1+.05*np.sin(3*t+y*70))*np.sin(t)*.88],1))
    P(cose(F),'liso','#55534e',.05); P(barre([(.0170,-.030,.001),(.0176,0,.0025),(.0170,.030,0)],redondo(.0045,.0028,.001),(0,0,1)),'hierro','hierro2',.05)
def cesta(P):
    """cesta de pesca, de mimbre. Origen: el fondo"""
    n=34; R=lambda h:np.interp(h,[0,.10,.22,.34,.40],[.290,.335,.372,.392,.396]); rr=np.random.default_rng(6)
    for i in range(n):
        a=i*2*PI/n; P(barre([[(R(h)+.001)*math.cos(a),h,(R(h)+.001)*math.sin(a)] for h in(.0,.06,.14,.22,.30,.37,.405)],redondo(.019,.010,.003),(0,1,0)),'cabo','#7d5c34',.14,e=.7)
    P(torno([(.001,.004),(.285,.004),(.296,.012),(.285,.020),(.001,.020)],n),'cabo','#6b4d2b',e=.6)
    for k in range(21):
        h=.018+k*.0183; m=n*2; t=np.linspace(0,2*PI,m+1)[:-1]; am=.0088
        P(cose([[((R(h)+am*math.cos(i*PI/2*1.+(k%2)*PI)*(1 if i%2==0 else 0)+.0062*math.cos(b))*math.cos(t[i]),h+.0100*math.sin(b)+.0012*math.sin(i*.9+k),(R(h)+am*math.cos(i*PI/2+(k%2)*PI)*(1 if i%2==0 else 0)+.0062*math.cos(b))*math.sin(t[i])) for b in np.arange(7)*2*PI/7] for i in range(m)],True),'cabo','#a98149' if k%5 else '#8f6a3a',.16,e=.7)
    # el borde, trenzado de tres
    for q in range(3):
        m=150; t=np.arange(m)*2*PI/m; w=t*24+q*2*PI/3; P(cose([[((.399+.0115*math.cos(w[i])+.0078*math.cos(b))*math.cos(t[i]),.409+.0095*math.sin(w[i])+.0078*math.sin(b),(.399+.0115*math.cos(w[i])+.0078*math.cos(b))*math.sin(t[i])) for b in np.arange(7)*2*PI/7] for i in range(m)],True),'cabo','#9b743f',.12,e=.7)
    for s in(1,-1): P(tubo(curva([(-.125,.36,s*.392),(-.115,.44,s*.405),(-.06,.505,s*.418),(0,.520,s*.422),(.06,.505,s*.418),(.115,.44,s*.405),(.125,.36,s*.392)],18),.0125,9),'cabo','cabo2',.06,soga=.0125)
def monton(P):
    """la red cobrada, adujada en cubierta. Origen: la cubierta; crece en el juego"""
    r=np.random.default_rng(12); H=lambda x,z:.30*max(0.,1-(x/.40)**2-(z/.98)**2)**.62
    for k in range(210):
        cx,cz=r.uniform(-.26,.26),r.uniform(-.72,.72); a,b=r.uniform(.05,.17),r.uniform(.09,.34); f=r.uniform(0,PI); n=26; q=[]; u=r.uniform(.25,1.02); ph=r.uniform(0,6,4)
        for i in range(n):
            t=i/n*2*PI; x=a*math.cos(t)*(1+.35*math.sin(2*t+ph[0])); z=b*math.sin(t)*(1+.30*math.sin(3*t+ph[1])); X=cx+x*math.cos(f)-z*math.sin(f)*.5; Z=cz+x*math.sin(f)+z*math.cos(f); h=H(X,Z); q.append((X,max(.004,h*u+.012*math.sin(2*t+ph[2])+.008*math.sin(5*t+ph[3])),Z))
        P(cose([[(p[0]+.0034*math.cos(b_)*math.cos(an),p[1]+.0034*math.sin(b_),p[2]+.0034*math.cos(b_)*math.sin(an)) for b_ in np.arange(4)*PI/2] for p,an in zip(q,[math.atan2(q[(i+1)%n][0]-q[i-1][0],-(q[(i+1)%n][2]-q[i-1][2])) for i in range(n)])],True),'cabo',('#7b6a4a','#8f7c57','#69593d')[k%3],.10,soga=.0034)
    for k in range(5): soga(P,[(r.uniform(-.3,.3)+.05*math.sin(i*1.3+k),H(0,.0)*0+max(.012,H(.12*math.sin(i+k),-.8+i*.2)+.008),-.8+i*.2) for i in range(9)],.0075,'cabo2')
    # y el lecho, para que no se vea la cubierta a través
    n=40; V=[]
    for q in(.02,.35,.62,.82,.95,1.0): V.append([(.36*q*math.cos(-t),max(.002,(.30*max(0,1-q*q)**.62)*.80+.010*math.sin(t*7+q*9)*(1-q)),.92*q*math.sin(-t)) for t in np.arange(n)*2*PI/n])
    V.append([(.34*math.cos(-t),-.004,.90*math.sin(-t)) for t in np.arange(n)*2*PI/n]); P(cose(V),'cabo','#4d412c',.05)
if __name__=='__main__':
    P=Barco(1710)
    for g,f in(('puntal',puntal),('percha',percha),('corcho',corcho),('plomo',plomo),('cesta_red',cesta),('monton',monton)):
        with P.grupo(g): f(P)
    import collections; c=collections.Counter()
    for p in P.p: c[p[0]]+=len(p[3])
    print(c,'abiertas',P.malas[:5]); t=P.p; import copy
    # cada pieza se oscurece sola, sin las demás encima
    for i,g in enumerate(c):
        for p_ in range(len(t)):
            if t[p_][0]==g: q=list(t[p_]); q[2]=q[2]+np.array([i*6.,0,0]); t[p_]=tuple(q)
    saca_barco(P,'aparejo_b.glb',{g:(i*6.,0,0) for i,g in enumerate(c)},.5,(),28)
    import subprocess; subprocess.run([os.environ.get('GLTFPACK','gltfpack'),'-i','aparejo_b.glb','-o','../../rec/aparejo_red.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True)
