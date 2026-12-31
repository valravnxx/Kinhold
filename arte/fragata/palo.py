"""Los tres palos de la fragata, cada uno de tres piezas, sus cofas y crucetas, el bauprés con su botalón, la jarcia que no se mueve, las seis vergas,
la botavara y el pico de la cangreja, la rueda y el timón, y el ancla."""
from interior import *
import sys;sys.path.insert(0,'..')
from subida import subida
EST=.040
# --- medidas del aparejo: palo macho, cofa, mastelero (mt), mastelerillo (tg); y cada verga con su altura arriba del todo
MA=dict(mayor=dict(z=ZM,r=.250,cof=13.20,alto=15.0,mt=(12.7,23.0),tg=(21.3,29.2),rc=1.05),trin=dict(z=ZT,r=.235,cof=12.60,alto=14.3,mt=(12.1,21.8),tg=(20.2,27.6),rc=1.0),mes=dict(z=ZZ,r=.180,cof=11.20,alto=12.60,mt=(10.8,18.8),tg=None,rc=.80))
BASE=dict(mayor=lambda:float(yc(0,ZM)),trin=lambda:float(yf(0,ZT)),mes=lambda:float(yq(0,ZZ)))   # de qué cubierta sale cada palo
VER=dict(v_mayor=dict(z=ZM,l=6.90,y=12.00,r=.155,dz=.44,p='mayor',n=0),v_gavia=dict(z=ZM,l=5.20,y=20.60,r=.115,dz=.64,p='mayor',n=1),v_juam=dict(z=ZM,l=3.50,y=26.70,r=.080,dz=.74,p='mayor',n=2),
 v_trin=dict(z=ZT,l=6.30,y=11.40,r=.145,dz=.42,p='trin',n=0),v_vela=dict(z=ZT,l=4.80,y=19.40,r=.108,dz=.62,p='trin',n=1),v_juat=dict(z=ZT,l=3.20,y=25.20,r=.074,dz=.72,p='trin',n=2),
 v_seca=dict(z=ZZ,l=4.40,y=10.10,r=.100,dz=.36,p='mes',n=0),v_sobre=dict(z=ZZ,l=3.50,y=16.60,r=.080,dz=.56,p='mes',n=1))
CAN_=dict(bot=(6.12,-11.18,5.05,.050),pico=(9.55,-11.18,4.75,.66))   # la cangreja va en la mesana: botavara y pico, altura y z de la boca, largo y cuánto sube por metro
b0=A([0,3.62,12.90]);b1=A([0,7.92,23.10]);bq=lambda z:b0+(b1-b0)*((z-b0[2])/(b1[2]-b0[2]))
t0=bq(19.4)+A([0,.232,0]);t1=t0+nz(b1-b0+A([0,.12,0]))*8.6;bt=lambda z:t0+(t1-t0)*((z-t0[2])/(t1[2]-t0[2]))   # botalón de foque, encima del bauprés
RB=lambda z:float(np.interp(z,[12.9,17.0,23.1],[.225,.215,.120]))
TAJ=lambda y:float(zbo((y-YK)/(yr(17.1)-YK)))+.12+float(np.interp(y,[-1.2,-.3,.5,1.2,1.8,2.35,2.8,3.2,3.55],[.10,.15,.22,.34,.52,.82,1.2,1.68,2.1]))   # el canto del tajamar
def vigota(P,c,d,s):
    """vigota de tres agujeros, en su estrobo"""
    d=nz(d);n=nz(np.cross(d,[0,0,1.])*s);R=np.stack([np.cross(n,d),n,d],1);P(torno(suave([(.004,-.034),(.060,-.032),(.082,-.018),(.078,0),(.082,.018),(.060,.032),(.004,.034)],2),22).en(c,R),'roble','negro',.05)
    for a in(PI/2,PI/2+2.1,PI/2-2.1):P(torno([(.013,.030),(.013,.036),(.001,.0365)],9).en(A(c)+R@A([.040*math.cos(a),0,.040*math.sin(a)]),R),'liso','negro',0);P(torno([(.013,-.030),(.013,-.036),(.001,-.0365)],9).en(A(c)+R@A([.040*math.cos(a),0,.040*math.sin(a)]),R),'liso','negro',0)
    P(aro(.084,.0135,26,7).en(c,R),'cabo','alq',soga=.0135);return R
def cabo(P,a,b,r=.018,co=0.,n=9,col='alq'):
    k=np.linspace(0,1,n)[:,None];p=A(a)*(1-k)+A(b)*k;p[:,1]-=(co*4*k*(1-k))[:,0];P(tubo(p,r,7,(.31,.77,.55)),'cabo',col,.03,soga=r)
def zuncho(P,c,r,R=None,h=.035,g=.012):P(torno([(r-.008,-h),(r+g,-h+.003),(r+g,h-.003),(r-.008,h)],28).en(c,R),'hierro','hierro')
def cofa(P,z,y,r):
    """cofa redonda, como se llevaba entonces: baos, crucetas, suelo de tablas con sus dos bocas de lobo y la baranda"""
    for s in(1,-1):P(caja((s*.24,y-.16,z+.10),(.10,.17,2*r*.86),b=.018),'roble','oscura');P(barre(curva([(s*.19,y-1.05,z),(s*.24,y-.62,z),(s*.25,y-.25,z)],8),redondo(.07,.20,.014),(0,0,1)),'roble','oscura')
    for q in(-.62,.62):P(caja((0,y-.05,z+q*r),(2*r*.80,.085,.105),b=.018),'roble','oscura')
    n=11;w=2*r/n
    for i in range(n):
        x=-r+w*(i+.5);l=math.sqrt(max(r*r-x*x,.02))
        tr=[(-l,l)] if abs(x)>.42 else [(-l,-.40),(.42,l)] if abs(x)>.20 or True else []
        if .30<abs(x)<.62:tr=[(-l,-.34),(.30,l)]
        if abs(x)<.30:tr=[(-l,-.42),(.62,l)]
        for a,b in tr:
            if b-a>.05:P(caja((x,y+.012,z+(a+b)/2),(w-.006,.035,b-a),b=.006),'roble','claro',.09)
    P(anillo([(r-.05,y-.03),(r+.05,y-.03),(r+.06,y+.05),(r-.04,y+.06)],40).en((0,0,z)),'roble','regala',.03)
    N=16
    for i in range(N):t=(i+.5)*2*PI/N;P(barre([[(r+.01)*math.cos(t),y+.04,z+(r+.01)*math.sin(t)],[(r+.07)*math.cos(t),y+.40,z+(r+.07)*math.sin(t)],[(r+.13)*math.cos(t),y+.78,z+(r+.13)*math.sin(t)]],redondo(.045,.055,.010),(-math.sin(t),0,math.cos(t))),'roble','oscura',.04)
    for h,a in((.40,.07),(.78,.13)):P(anillo([(r+a-.035,y+h-.025),(r+a+.035,y+h-.025),(r+a+.035,y+h+.022),(r+a-.035,y+h+.022)],40).en((0,0,z)),'pintada' if h>.5 else 'roble','ocre' if h>.5 else 'regala',.03)
def palo(P):
    with P.grupo('palo'):
        for k,q in MA.items():
            z,r=q['z'],q['r'];y0=BASE[k]();H=q['alto'];y=np.r_[y0-.10,y0,np.linspace(y0+.6,H,14)];f=lambda h:np.interp(h,[y0,y0+6,H],[r,r*.93,r*.74]);P(tubo([[0,h,z] for h in y],f(y),28,(0,0,1)),'roble','palo',.0,.8)
            for h in np.r_[np.linspace(y0+1.7,q['cof']-1.7,6),q['cof']-.95]:   # reatas: vueltas de cabo que abrazan el palo hecho de varias piezas
                for d in(-.036,0,.036):P(aro(float(f(h))+.004,.019,28,7).en((0,h+d,z)),'cabo','alq',.05,soga=.019)
            cofa(P,z,q['cof'],q['rc']);a,b=q['mt'];zt=z+r+.10
            y=np.linspace(a,b,14);P(tubo([[0,h,zt] for h in y],np.interp(y,[a,H,b],[r*.60,r*.56,r*.26]),20,(0,0,1)),'roble','palo',0,.8);P(caja((0,a-.02,zt),(.24,.16,.24),b=.02),'roble','oscura');P(caja((0,H-.03,z+(r+.10)/2),(r*2.0,.17,r*2+.62),b=.03),'roble','oscura')
            # crucetas del mastelero, tamborete y mastelerillo de juanete
            for s in(1,-1):P(caja((s*.11,b-1.42,zt+.05),(.055,.10,.74),b=.012),'roble','oscura')
            for d in(-.18,.26):P(caja((0,b-1.34,zt+d),(1.02,.055,.065),b=.012),'roble','oscura')
            for j in range(3):P(aro(r*.31+.012,.014,20,6).en((0,b-1.24+.027*j,zt)),'cabo','alq',soga=.013)
            if q['tg'] is None:
                P(torno(suave([(.020,0),(.048,.010),(.062,.026),(.062,.042),(.040,.062),(.004,.070)],2),18).en((0,b-.02,zt)),'bronce','bronce');[P(aro(r*.80+.006*j,.022,28,7).en((0,q['cof']+.09+.040*j,z-.01)),'cabo','alq',soga=.020) for j in range(5)];continue
            c,e=q['tg'];zg=zt+.155;y=np.linspace(c,e,12);P(tubo([[0,h,zg] for h in y],np.interp(y,[c,b,e],[r*.30,r*.29,r*.12]),16,(0,0,1)),'roble','palo',0,.8);P(caja((0,c-.02,zg),(.14,.10,.14),b=.014),'roble','oscura');P(caja((0,b-.02,zt+.075),(.17,.10,.36),b=.018),'roble','oscura')
            for j in range(2):P(aro(r*.20+.012,.010,16,6).en((0,e-1.25+.02*j,zg)),'cabo','alq',soga=.01)
            P(torno(suave([(.020,0),(.048,.010),(.062,.026),(.062,.042),(.040,.062),(.004,.070)],2),18).en((0,e-.02,zg)),'bronce','bronce')
            for j in range(5):P(aro(r*.80+.006*j,.022,28,7).en((0,q['cof']+.09+.040*j,z-.01)),'cabo','alq',soga=.020)
        # bauprés y botalón
        q=np.linspace(0,1,11)[:,None];P(tubo(b0*(1-q)+b1*q,[RB(float(z)) for z in (b0*(1-q)+b1*q)[:,2]],22),'roble','palo',0,.8);d=nz(b1-b0);Rb=np.stack([[1.,0,0],d,np.cross([1.,0,0],d)],1)
        P(tubo(t0*(1-q)+t1*q,np.interp(q[:,0],[0,.5,1],[.088,.080,.040]),16),'roble','palo',0,.8);dt=nz(t1-t0);Rt=np.stack([[1.,0,0],dt,np.cross([1.,0,0],dt)],1)
        zuncho(P,b1-d*.10,.122,Rb);c=(b1+bt(b1[2]))/2;P(caja(c-d*.10,(.27,.12,.50),Rb@rot(0,0,0),.03),'roble','oscura');zuncho(P,t1-dt*.10,.044,Rt,.022,.010)
        for z_ in(20.0,21.4):   # trinca del botalón al bauprés
            for k in range(4):m=(bq(z_)+bt(z_))/2;P(tubo([m+d*(.035*k)+A([math.cos(w)*.225,0,0])+Rb[:,2]*math.sin(w)*.325 for w in np.linspace(0,2*PI,21)],.012,6,tuple(d)),'cabo','alq',soga=.012)
        for k in range(9):P(aro(RB(17.5)+.002,.016,26,6).en(bq(17.36+.032*k),Rb),'cabo','alq',soga=.016)
        for z_ in(19.0,):P(aro(RB(z_)+.010,.014,24,7).en(bq(z_),Rb),'hierro','hierro')
        for s in(1,-1):   # trinca del bauprés al tajamar
            for k in range(3):P(tubo(curva([bq(17.38+.09*k)+A([s*.215,0,0]),bq(17.38+.09*k)+A([s*.14,-.75,.05]),A([s*.055,3.30-.02*k,17.75+.05*k])],8),.016,6),'cabo','alq',soga=.016)
        # moco: la pieza que baja del tamborete y abre el barbiquejo del botalón
        c=b1-d*.10-A([0,.10,0]);P(tubo([c,c-A([0,.7,0]),c-A([0,1.65,-.12])],[.054,.060,.032],12,(0,0,1)),'roble','oscura');MO=c-A([0,1.60,-.12])
        cabo(P,tuple(t1-dt*.16),MO,.014,n=6);cabo(P,MO,(0,1.9,TAJ(1.9)-.01),.014,n=10);P(aro(.030,.008,16,6).en((0,1.9,TAJ(1.9)+.01),rot(0,0,PI/2)),'hierro','hierro')
        for s in(1,-1):cabo(P,MO+A([0,.05,0]),A([s*(media(15.6,4.3)+.02),4.3,15.6]),.013,n=10)
    with P.grupo('obenques'):
        for k in PALOS:
            for s in(1,-1):
                pie,sup,tope=pies(k,s);zo=PALOS[k]['zo']
                for p,u,z in zip(pie,sup,zo):
                    d=nz(u-p);c=p+d*.10;R=vigota(P,c,d,s);vigota(P,u,d,s)
                    for o in(-.040,0,.040):
                        w=nz(np.cross(d,R[:,1]));P(tubo([c+w*o+d*(.055 if o==0 else .02)+R[:,1]*.02,(c+u)/2+w*o,u+w*o*1.-d*(.055 if o==0 else .02)+R[:,1]*.02],.0095,6),'cabo','cabo',.05,soga=.0095)
                    q=np.linspace(0,1,12)[:,None];a,b=u+d*.085,tope;P(tubo(a*(1-q)+b*q,np.linspace(.028,.023,12),8,(.3,.7,.55)),'cabo','alq',.03,soga=.026)
                    for h in(.16,.28,.40):P(tubo([a+d*(h-.032),a+d*(h-.026),a+d*(h+.026),a+d*(h+.032)],[.030,.0365,.0365,.030],9,(.3,.7,.55)),'cabo','cabo2',soga=.01)
                    e=p-A([0,.02,0]);yb=p[1]-.72;f=A([s*(media(z,yb)+.03),yb,z])   # cadenote
                    for j in range(3):P(barre([e+(f-e)*(j/3+.02),e+(f-e)*((j+1)/3+.03)],redondo(.030,.015,.004),(0,0,1)),'hierro','hierro')
                    P(caja(f,(.022,.16,.06),b=.006),'hierro','hierro');clavo(P,f+A([s*.012,.04,0]),(s,0,0),.014,.008);clavo(P,f+A([s*.012,-.04,0]),(s,0,0),.014,.008)
                y0=max(u[1] for u in sup)+.25+(1.2 if k=='mes' else 0)
                # flechastes: en el mayor, los de popa del portalón y los de proa van cada uno por su lado
                gr=[tuple(range(len(zo)))]
                for G in gr:
                    for y in np.arange(y0,tope[1]-.75,PASO_F):
                        q=A([sup[i]+(tope-sup[i])*((y-sup[i][1])/(tope[1]-sup[i][1])) for i in G]);L=[]
                        for i in range(len(q)-1):
                            for m in(0,.5):L.append(q[i]*(1-m)+q[i+1]*m-A([0,.018 if m else 0,0]))
                        L.append(q[-1]);P(tubo(L,.0105,6),'cabo','alq',.04,soga=.0105)
                        for u in q:P(tubo([u-A([0,.022,0]),u+A([0,.022,0])],.031,7,(0,0,1)),'cabo','alq',soga=.011)
        for k,q in MA.items():   # la boza en que hacen firme las arraigadas, ceñida al palo
            for j in range(7):P(aro(q['r']+.012,.017,28,7).en((0,q['cof']-1.61+.032*j,q['z'])),'cabo','alq',soga=.017)
        for k,q in MA.items():   # obencadura del mastelero, desde la cofa, y sus arraigadas por debajo
            z,zt=q['z'],q['z']+q['r']+.10;b=q['mt'][1]
            for s in(1,-1):
                L=[]
                for o in(-.62,.40,.70):   # separadas: por en medio pasa quien sube a la boca de lobo
                    x=math.sqrt(q['rc']**2-o*o)+.02;p=A([s*x,q['cof']+.10,z+o]);t=A([s*.07,b-1.22,zt]);d=nz(t-p);vigota(P,p+d*.05,d,s);vigota(P,p+d*.36,d,s)
                    for w in(-.03,0,.03):cabo(P,p+d*.06+A([0,0,w]),p+d*.35+A([0,0,w]),.007,n=2,col='cabo')
                    cabo(P,p+d*.43,t,.017,n=9);L.append((p+d*.43,t));w=o*1.1;cabo(P,p-A([0,.12,0]),A([s*(q['r']+.012)*math.cos(w),q['cof']-1.52,z+(q['r']+.012)*math.sin(w)]),.016,n=6)
                for y in np.arange(q['cof']+1.2,b-2.4,.40):
                    e=[a+(t-a)*((y-a[1])/(t[1]-a[1])) for a,t in L];P(tubo(e,.0085,6),'cabo','alq',.04,soga=.0085)
                # burda del mastelero, a popa de los obenques
                zb=BUR[k];y=float(yr(zb));al=PALOS[k].get('al',0.);y+=al;p=A([s*(media(zb,y-.3)+.34+PALOS[k].get('ex',0.)),y-.24,zb]);t=A([s*.05,b-1.20,zt-.05]);d=nz(t-p);vigota(P,p+d*.10,d,s);vigota(P,p+d*.48,d,s)
                for w in(-.032,0,.032):cabo(P,p+d*.12+A([0,0,w]),p+d*.46+A([0,0,w]),.008,n=2,col='cabo')
                cabo(P,p+d*.55,t,.018,n=14)
                e=p-A([0,.02,0]);f=A([s*(media(zb,y-.96)+.03),y-.96,zb]);[P(barre([e+(f-e)*(j/3+.02),e+(f-e)*((j+1)/3+.03)],redondo(.030,.015,.004),(0,0,1)),'hierro','hierro') for j in range(3)];P(caja(f,(.022,.16,.06),b=.006),'hierro','hierro')
                if q['tg'] is None:continue
                e2=q['tg'][1]-1.24;zg=zt+.155;u=A([s*.50,b-1.32,zt-.18]);cabo(P,A([s*.10,b-2.1,zt-.02]),u,.010,n=3);cabo(P,u,A([s*.03,e2,zg]),.011,n=8);u=A([s*.50,b-1.32,zt+.26]);cabo(P,A([s*.10,b-2.1,zt+.05]),u,.010,n=3);cabo(P,u,A([s*.03,e2,zg+.02]),.011,n=8);cabo(P,p+d*.60-A([0,0,.02]),A([s*.03,e2-.03,zg-.03]),.012,n=16)   # obenques y burda del mastelerillo
        if 1:
            _y0=max(u[1] for u in pies('mayor',1)[1])+.25;FLE=[_y0+PASO_F*k for k in range(NESC)];HE=[y for y in FLE if y<PALOS['mayor']['tope']-.75]
            subida(P,globals(),lambda s:pies('mayor',s)[1],lambda s:pies('mayor',s)[2],FLE,HE,MA['mayor']['cof']+.03,ZM,.24,PIES_Z,float(yd(PIES_Z)),media_d)
        # estays: el mayor, al pie del trinquete, abierto en dos para no estorbar; los demás, de tope a tope y al bauprés
        def estay(a,b,r,tensa=.40):
            a=A(a,float);b=A(b,float);d=nz(a-b);vigota(P,b+d*.09,d,1);vigota(P,b+d*(.09+tensa),d,1);w=nz(np.cross(d,[1.,0,0]))
            for o in(-.036,0,.036):cabo(P,b+d*.11+w*o,b+d*(.07+tensa)+w*o,.009,n=2,col='cabo')
            cabo(P,b+d*(.16+tensa),a,r,n=16)
            for h in(.25,.37,.49):P(tubo([b+d*(tensa+h-.032),b+d*(tensa+h-.026),b+d*(tensa+h+.026),b+d*(tensa+h+.032)],[r,r*1.22,r*1.22,r],9,(.3,.7,.55)),'cabo','cabo2',soga=.01)
        estay((0,ESA,ZM+.30),(0,ESM[1],ESM[2]),.040);P(tubo(curva([(-.25,ESM[1]-.02,ZT-.05),(-.18,ESM[1],ZT-.35),(0,ESM[1],ESM[2]+.03),(.18,ESM[1],ZT-.35),(.25,ESM[1]-.02,ZT-.05),(0,ESM[1]-.03,ZT+.255),(-.25,ESM[1]-.02,ZT-.05)],26),.030,8),'cabo','alq',soga=.028)
        zt=lambda k:MA[k]['z']+MA[k]['r']+.10
        estay((0,MA['mes']['cof']+.12,ZZ+.24),(0,EME[1],EME[2]),.030,.34);P(aro(.262,.022,28,9).en((0,EME[1]-.02,ZM)),'cabo','alq',soga=.020);P(aro(.262,.022,28,9).en((0,EME[1]+.03,ZM)),'cabo','alq',soga=.020)
        cabo(P,(0,MA['mes']['mt'][1]-1.18,zt('mes')+.08),(0,MA['mayor']['cof']+.45,ZM-.26),.015,n=14)
        estay((0,MA['trin']['cof']+.15,ZT+.30),tuple(bq(19.0)+A([0,.20,0])),.038);P(aro(RB(19.0)+.014,.028,28,9).en(bq(19.0),Rb),'cabo','alq',soga=.024)
        cabo(P,(0,MA['mayor']['mt'][1]-1.18,zt('mayor')+.08),(0,MA['trin']['cof']+.12,ZT-.26),.019,n=14);cabo(P,(0,MA['mayor']['tg'][1]-1.2,zt('mayor')+.20),(0,MA['trin']['mt'][1]-1.15,zt('trin')-.12),.012,n=14)
        cabo(P,(0,MA['trin']['mt'][1]-1.18,zt('trin')+.08),tuple(b1-d*.25+A([0,.10,0])),.019,n=14);cabo(P,(0,MA['trin']['tg'][1]-1.2,zt('trin')+.20),tuple(t1-dt*.12+A([0,.03,0])),.012,n=14)
        cabo(P,tuple(bq(22.0)-A([0,.13,0])),(0,.70,TAJ(.70)-.02),.030,n=10);P(caja((0,.64,TAJ(.64)-.09),(.15,.22,.16),rot(.40),.02),'hierro','hierro')
        for s in(1,-1):   # mostachos del bauprés, y los marchapiés de bauprés y botalón
            a=bq(22.0)+A([s*.13,0,0]);b=A([s*(media(15.4,4.05)+.03),4.05,15.4]);e=nz(a-b);cabo(P,b+e*.42,a,.017,n=9);vigota(P,b+e*.33,e,s);vigota(P,b+e*.08,e,s);P(caja(b,(.03,.12,.07),b=.008),'hierro','hierro')
            for o in(-.03,0,.03):cabo(P,b+e*.08+A([0,o,0]),b+e*.33+A([0,o,0]),.007,n=2,col='cabo')
            q=[bq(z)+A([s*.15,-.02-.45*(1-((z-20.6)/2.2)**2),0]) for z in np.linspace(18.4,22.8,15)];P(tubo(q,.011,6),'cabo','alq',soga=.011)
            q=[bt(z)+A([s*.09,-.02-.55*(1-((z-25.1)/1.9)**2),0]) for z in np.linspace(23.2,27.0,13)];P(tubo(q,.010,6),'cabo','alq',soga=.010)
        # el candeletón: el aparejo de la estiba, colgado del estay mayor encima de la escotilla. El cabo que baja lo pone el juego
        c=EST_C;P(aro(.062,.014,22,8).en(c+A([0,.10,0]),rot(PI/2)),'cabo','alq',soga=.013);motonera(P,c-A([0,.06,0]),(0,1,0),1.55)
        for s in(1,-1):cabo(P,c+A([0,.12,0]),A([s*.03,ESA-.3,ZM+.30]),.015,n=8)
    vergas(P);cangreja(P);firmes(P);timon(P);rueda(P);ancla(P)
    with P.grupo('moton'):motonera(P,(0,0,0),(0,1,0),1.15)
    with P.grupo('garrucho'):P(aro(.268,.0175,30,7),'roble','claro',.05)
PIES_Z=PALOS['mayor']['zo'][0]+.36;NESC=24
ESA=13.38;PASO_F=.38;ESM=(0,float(yf(0,ZT))+1.80,ZT-.66);EME=(0,5.35,ZM-.46)          # donde hacen firme el estay mayor y el de mesana
def _es(z):a,b=A([0,ESA,ZM+.32]),A(ESM);return a+(b-a)*((z-a[2])/(b[2]-a[2]))
EST_C=_es(2.30)-A([0,.16,0])
# cornamusas por dentro de la borda, donde se hacen firmes los cabos que vienen de las velas. Cada una en la cubierta que le toca
FIR=dict(escota_m=-5.02,amura_m=3.12,escota_t=5.58,amura_t=13.75,foque=12.55,petifoque=12.05)
def nivel_(z):return (MESETA,.62,HA,.215) if z<ZA else (MEC,.27,HC,.215) if z>ZP else (0.,.62,0.,.145)
def firme_en(z):f,h,_,d=nivel_(z);y=float(yd(z))+f+h;return A([(media(z,y) if f else media_d(z,h))-d,y,z])
def tapa_en(z):f,h,H,d=nivel_(z);y=float(yr(z))+H;return A([media(z,y)-(.08 if f else .02),y+.10,z])
BRZ=-13.75
def firmes(P):
    with P.grupo('casco'):
        for s in(1,-1):
            for z in FIR.values():P.g='casco' if ZA<z<ZP else 'altas';p=firme_en(z);cornamusa(P,s*(p[0]+.015),p[1],z,rot(0,0,s*PI/2),.95)
            p=firme_en(BRZ);cornamusa(P,s*(p[0]+.015),p[1],BRZ,rot(0,0,s*PI/2),1.)
    with P.grupo('alcazar'):   # la barra de la escota de la cangreja, en la cubierta, delante del coronamiento
        y=BARRA[1]-.27;z=BARRA[2];P(tubo(curva([(-.80,y,z),(-.78,y+.17,z),(-.66,y+.25,z),(0,y+.27,z),(.66,y+.25,z),(.78,y+.17,z),(.80,y,z)],30),.020,10,(0,0,1)),'hierro','hierro')
        for x in(-.80,.80):P(torno([(.055,0),(.055,.012),(.03,.03)],14).en((x,y+.0,z)),'hierro','hierro')
BARRA=(0,float(yq(.8,-15.55))+.27,-15.55)
def vergas(P):
    for g,q in VER.items():
        with P.grupo(g):
            L,r,c=q['l'],q['r'],A([0,q['y'],q['z']+q['dz']]);x=np.linspace(-L,L,17);P(tubo([c+A([a,0,0]) for a in x],np.interp(np.abs(x),[0,L*.55,L*.95,L],[r,r*.88,r*.48,r*.42]),18,(0,1,0)),'roble','palo',0,.8)
            for s in(1,-1):
                zuncho(P,c+A([s*L*.955,0,0]),r*.47,rot(0,0,PI/2),.022,.010);P(aro(.032,.009,18,7).en(c+A([s*L*.955,-r*.47-.035,0]),rot(PI/2)),'hierro','hierro')
                # marchapiés con sus estribos
                zf=-.27 if q['n']==0 else -.08;n=5 if q['n']<2 else 3;pt=[];ho=.92 if q['n']==0 else .90 if q['n']==1 else .80
                for k in range(n+1):
                    u=.10+.84*k/n;pt.append((s*L*u,-.0 if k==n or(k==0 and q['n']) else -ho,-.08 if k==n else zf))
                M=[]
                for a,b in zip(pt[:-1],pt[1:]):M+=[a,((a[0]+b[0])/2,min(a[1],b[1])-.10,(a[2]+b[2])/2)]
                M.append(pt[-1]);P(tubo(curva([c+A(m) for m in M],44),.011,6),'cabo','alq',soga=.011)
                for m in pt[(1 if q['n'] else 0):-1]:P(tubo([c+A([m[0],0,-r*.7]),c+A(m)],.008,6,(1,0,0)),'cabo','alq',soga=.008)
            if q['n']==0:P(tubo(curva([c+A(m) for m in((-.10*L,-ho,-.27),(-.42,-ho-.03,-.50),(-.22,-ho-.05,-.80),(0,-ho-.05,-.88),(.22,-ho-.05,-.80),(.42,-ho-.03,-.50),(.10*L,-ho,-.27))],26),.012,6),'cabo','alq',soga=.012)   # el marchapié sigue por detrás del palo: por ahí se pasa de una banda a la otra
            # racamento: las bolas que abrazan el palo y dejan subir y bajar la verga
            m_=MA[q['p']];zp=q['z']+(0,m_['r']+.10,m_['r']+.255)[q['n']];rp=(m_['r'],.105,.062)[q['n']]
            for h in(-.075,.075):
                t=np.linspace(-.35,PI+.35,11);pts=[A([math.cos(w)*(rp+.055),q['y']+h,zp-math.sin(w)*(rp+.055)]) for w in t];P(tubo([c+A([rp+.04,h,-r*.5])]+pts+[c+A([-rp-.04,h,-r*.5])],.010,6),'cabo','alq',soga=.010)
                for p in pts[1:-1]:P(torno([(.036*math.sin(w),-.036*math.cos(w)) for w in np.linspace(.05,PI-.05,8)],12).en(p),'roble','claro',.05)
            for s in(1,-1):P(tubo([(s*.09+math.cos(w)*0,q['y']+math.cos(w)*(r+.012),c[2]+math.sin(w)*(r+.012)) for w in np.linspace(0,2*PI,19)],.014,6,(1,0,0)),'cabo','alq',soga=.014)
            P(tubo(curva([(-.09,q['y']+r+.01,c[2]),(-.05,q['y']+r+.13,c[2]-.06),(0,q['y']+r+.18,c[2]-.09),(.05,q['y']+r+.13,c[2]-.06),(.09,q['y']+r+.01,c[2])],10),.016,7),'cabo','alq',soga=.015)
            for s in(1,-1):   # tojinos en los penoles
                for u in(.90,.945):P(caja(c+A([s*L*u,r*.5,0]),(.05,.030,.05),b=.008),'roble','oscura')
def cangreja(P):
    """botavara y pico: cada uno en su grupo, con el origen en el eje del palo, para que el juego los gire"""
    yb,zb,L,su=CAN_['bot']
    with P.grupo('botavara'):
        d=nz(A([0,su,-1.]));o=A([0,yb,zb]);q=np.linspace(0,1,15);P(tubo([o+d*(.10+(L-.10)*k) for k in q],np.interp(q,[0,.12,.55,1],[.085,.100,.118,.062]),18),'roble','palo',0,.8);R=np.stack([[1.,0,0],d,np.cross([1.,0,0],d)],1);zuncho(P,o+d*(L-.08),.064,R,.024,.010)
        boca(P,o,ZZ-zb,.16);[zuncho(P,o+d*k,r_,R,.020,.008) for k,r_ in((.42,.094),(.70,.099))]
        for k in(4.35,4.72):P(aro(.092 if k<4.5 else .084,.016,22,7).en(o+d*k,R),'cabo','alq',soga=.015)
        for s in(1,-1):P(caja(o+d*(L-.45)+A([s*.075,0,0]),(.03,.05,.20),R,.008),'roble','oscura')
    yp,zp,L,su=CAN_['pico']
    with P.grupo('pico'):
        d=nz(A([0,su,-1.]));o=A([0,yp,zp]);q=np.linspace(0,1,13);P(tubo([o+d*(.10+(L-.10)*k) for k in q],np.interp(q,[0,.2,.5,1],[.070,.084,.082,.044]),16),'roble','palo',0,.8);R=np.stack([[1.,0,0],d,np.cross([1.,0,0],d)],1);zuncho(P,o+d*(L-.08),.046,R,.020,.009)
        boca(P,o,ZZ-zp,.14)
        for k in(1.8,3.5):P(aro(.088,.013,20,7).en(o+d*k,R),'cabo','alq',soga=.013)
    # cuello de ganso: el zuncho del palo donde descansa la boca de la botavara
    with P.grupo('palo'):P(anillo([(.172,yb-.17),(.250,yb-.17),(.250,yb-.12),(.172,yb-.12)],30).en((0,0,ZZ)),'roble','oscura',.03);[P(caja((math.sin(w)*.214,yb-.25,ZZ+math.cos(w)*.214),(.06,.16,.07),rot(0,w,0),.010),'roble','oscura') for w in np.linspace(0,2*PI,7)[:-1]]
def boca(P,o,dz,h):
    """boca de cangrejo que abraza el palo, con su hilera de bolas"""
    for s in(1,-1):P(barre(curva([o+A([s*.05,0,-.16]),o+A([s*.16,0,.02]),o+A([s*.240,0,dz-.04]),o+A([s*.222,0,dz+.12])],10),redondo(.07,h,.016),(0,1,0),np.linspace(1.1,.72,10)),'roble','oscura',.03)
    t=np.linspace(.35,PI-.35,8);p=[o+A([math.cos(w)*.240,0,dz+math.sin(w)*.240]) for w in t];P(tubo(p,.009,6),'cabo','alq',soga=.009);[P(torno([(.034*math.sin(w),-.034*math.cos(w)) for w in np.linspace(.05,PI-.05,8)],11).en(e),'roble','claro',.05) for e in p]
HY=1.42;IN=.239;ZT0=float(tz(0))-.34;zeje=lambda y:ZT0-IN*y;ZCT=-11.95;YRU=float(yq(0,ZPI))+1.06;RRU=.60
def timon(P):
    """la pala y la caña giran juntas alrededor del eje caído (0,0,ZT0). La caña va por debajo del alcázar; la mueve la rueda con sus guardines"""
    R=rot(-math.atan(IN),0,0);k=1/math.cos(math.atan(IN))
    with P.grupo('timon'),P.en((0,0,ZT0),R):
        Y=np.linspace(-3.62,1.02,16)*k;W=lambda y:1.32 if y<-.9 else max(1.32-.46*(y+.9),.44)
        for q in range(5):
            a,b=q/5+.002,(q+1)/5-.002;P(cose([[(-e,y,.09+(.035 if q==0 else 0)-W(y)*a),(-e+.006,y,.09-W(y)*b),(e-.006,y,.09-W(y)*b),(e,y,.09+(.035 if q==0 else 0)-W(y)*a)] for y in Y for e in(.070-.012*q,)]),'roble','oscura',.06)
        for y in(-2.6,-1.7,-.8,.1,.82):
            for s in(1,-1):P(caja((s*.076,y*k,.09-W(y)*.40),(.014,.075,W(y)*.86),b=.004),'hierro','hierro');[clavo(P,(s*.083,y*k,.09-W(y)*q),(s,0,0),.013,.006) for q in(.12,.32,.52,.72)]
        t=(HY+.22)*k;P(barre([[0,.72*k,-.02],[0,1.0*k,0],[0,t-.10,0],[0,t,0]],redondo(.24,.30,.03),(1,0,0)),'roble','oscura',.03)
        for y in(t-.08,HY*k-.24):P(torno([(.18,-.028),(.214,-.026),(.214,.026),(.18,.028)],4).en((0,y,0),rot(0,PI/4,0)),'hierro','hierro')
    with P.grupo('timon'):
        z0=zeje(HY);zz=np.r_[z0-.24,z0-.05,np.linspace(z0+.25,ZCT-.12,8),ZCT];P(barre([(0,HY,z) for z in zz],redondo(.15,.15,.030,2),(1,0,0),np.r_[.9,1.15,np.linspace(1.12,.74,8),.66]),'roble','roble2',.03)
        P(torno([(.050,-.03),(.060,-.026),(.060,.026),(.050,.03)],18).en((0,HY,ZCT-.05),rot(PI/2)),'hierro','hierro')
        for s in(1,-1):P(aro(.026,.007,16,6).en((s*.085,HY,ZCT-.05),rot(0,0,PI/2)),'hierro','hierro')
def rueda(P):
    """la rueda de diez cabillas con su tambor, entre dos montantes. El grupo gira alrededor de (0,YRU,ZPI)"""
    y,z=YRU,ZPI;q0=float(yq(0,z))
    with P.grupo('rueda'),P.en((0,y,z)):
        Rz=rot(PI/2)
        P(torno(suave([(.02,-.075),(.085,-.070),(.105,-.045),(.105,.045),(.085,.070),(.02,.075)],2),26).en((0,0,0),Rz),'roble','oscura',.02)
        P(torno(suave([(.001,-.100),(.040,-.096),(.055,-.080),(.055,-.070),(.001,-.068)],2),20).en((0,0,0),Rz),'bronce','bronce')
        for r0,r1,e,c in((.40,.485,.036,'roble2'),(.385,.40,.041,'bronce'),(.485,.50,.041,'bronce')):P(anillo([(r0,-e),(r1,-e),(r1,e),(r0,e)],50).en((0,0,0),Rz),'bronce' if c=='bronce' else 'roble',c,.02)
        for k in range(10):
            w=k*2*PI/10;d=A([math.sin(w),math.cos(w),0]);Rm=np.stack([nz(np.cross(d,[0,0,1.])),d,A([0,0,1.])],1)
            if np.linalg.det(Rm)<0:Rm[:,0]*=-1
            P(torno(suave([(.016,.08),(.021,.12),(.017,.17),(.026,.24),(.017,.31),(.021,.37),(.021,.505),(.014,.53),(.021,.60),(.026,.655),(.022,.70),(.008,.722)],2),13).en((0,0,0),Rm),'roble','claro' if k else 'roble',.04)
            if k==0:[P(aro(.026,.006,16,6).en(d*(.54+.013*j),Rm),'cabo','cabo',soga=.006) for j in range(4)]   # la cabilla de la vía, forrada de cabo: se reconoce al tacto
            for r_ in(.41,.475):P(torno([(.007,-.043),(.007,.043)],8).en(d*r_+A([d[1],-d[0],0])*.05,Rz),'bronce','bronce')
        P(torno([(.030,.05),(.034,.10),(.034,.46),(.030,.50)],14).en((0,0,0),Rz),'hierro','hierro')
        P(torno(suave([(.10,.13),(.185,.135),(.185,.155),(.135,.16),(.135,.36),(.185,.365),(.185,.385),(.10,.39)],1),26).en((0,0,0),Rz),'roble','roble2',.02)
        w=np.linspace(0,7*2*PI,7*22);P(tubo([(math.cos(t)*.147,math.sin(t)*.147,.175+.17*i/len(w)) for i,t in enumerate(w)],.0125,6,(0,0,1)),'cabo','alq',.05,soga=.0125)
    with P.grupo('alcazar'):
        for zz in(z+.10,z+.44):
            P(barre([[0,q0-.03,zz],[0,q0+.25,zz],[0,y-.12,zz],[0,y+.10,zz]],redondo(.20,.075,.018),(0,0,1),[1.35,1.,.86,.80]),'roble','roble2',.03);P(torno(suave([(.05,0),(.082,.012),(.076,.045),(.03,.075),(.002,.08)],2),16).en((0,y+.095,zz)),'roble','oscura')
            P(caja((0,q0+.025,zz),(.52,.075,.13),b=.016),'roble','oscura')
            for s in(1,-1):P(barre(curva([(s*.23,q0+.05,zz),(s*.13,q0+.12,zz),(s*.085,q0+.34,zz)],8),redondo(.07,.06,.012),(0,0,1)),'roble','oscura')
        P(caja((0,q0+.03,z+.27),(.13,.07,.36),b=.014),'roble','oscura')
        for s in(1,-1):   # los guardines bajan del tambor y entran en la cubierta por su bocina de plomo
            P(tubo([(s*.147,y,z+.26),(s*.150,y-.4,z+.26),(s*.160,q0-.02,z+.26)],.0125,7,(0,0,1)),'cabo','alq',soga=.0125);P(anillo([(.020,-.02),(.042,-.012),(.040,.012),(.024,.016)],18).en((s*.160,q0+.008,z+.26)),'hierro','plomo')
    for s in(1,-1):   # y por debajo: a la banda, abajo entre dos piezas, y en el entrepuente a popa, por un motón, hasta la punta de la caña. Ese último tramo lo mueve el juego
        yh=float(yq(s*.16,z))-.10;x1,z1=GUB;y1=float(yq(x1,z1))-.27;y2=float(yc(x1,z1))
        with P.grupo('alcazar'):P(caja((s*.16,yh-.03,z+.26),(.09,.09,.14),b=.012),'roble','oscura');cabo(P,(s*.18,yh-.08,z+.26),(s*(x1-.05),y1,z1),.0125,n=6);motonera(P,A([s*x1,y1,z1]),(s*-.5,-.7,0),1.15);cabo(P,(s*x1,y1-.04,z1),(s*x1,y2+.9,z1),.0125,n=3)
        with P.grupo('camara'):cabo(P,(s*x1,y2+.9,z1),(s*x1,y2-.02,z1),.0125,n=3);P(anillo([(.020,-.02),(.042,-.012),(.040,.012),(.024,.016)],18).en((s*x1,y2+.008,z1)),'hierro','plomo')
        with P.grupo('cubierta'):
            y3=y2-.30;c=A([s*GUA[0],GUA[1],GUA[2]]);cabo(P,(s*x1,y2-.04,z1),(s*x1,y3,z1),.0125,n=2);motonera(P,A([s*x1,y3-.02,z1]),(0,-.7,-.5),1.1);cabo(P,(s*x1,y3-.04,z1-.05),c+A([s*.06,.05,.03]),.0125,n=8)
            motonera(P,c,(s*1.,.25,0),1.15);k=mp(GUA[2],GUA[1]+.1);cabo(P,c+A([s*.08,.03,0]),A([s*(k-.01),GUA[1]+.10,GUA[2]]),.014,n=3);P(aro(.030,.008,16,6).en((s*(k-.02),GUA[1]+.10,GUA[2]),rot(PI/2)),'hierro','hierro')
GUB=(3.30,-9.20)
GUA=(1.75,HY+.02,ZCT-.05)
ZSE=14.15;YSE=float(yr(ZSE))+HC;CANC=A([media(13.4,3.0)+.34,YSE-1.42,14.05]);YG=ym+1.95
def ancla(P):
    CA=CANC
    with P.grupo('ancla'):
        with P.en(CA,None,0.,1.30):
            P(tubo(curva([(0,.72,.225),(0,.62,.20),(0,.0,.01),(0,-.55,-.18)],12),[.030,.034,.036,.038,.040,.042,.044,.046,.050,.054,.060,.062],14,(0,0,1)),'hierro','hierro')
            k=np.linspace(-1,1,17);P(tubo([(0,-.55+.28*q*q,-.18+.46*q) for q in k],[.010,.030]+[.044,.050,.056,.060,.064,.066,.064,.060,.056,.050,.047,.044,.040]+[.030,.010],12,(1,0,0)),'hierro','hierro')
            for q in(-1,1):   # uñas en punta de lanza
                c=A([0,-.29,-.18+.435*q]);R=rot(-q*.98,0,0)
                P(cose([[(x*w,h,z) for x,z in((-.105,-.035*0-.02),(0,.10),(.105,-.02),(.07,-.10),(-.07,-.10))] for h,w in((-.012,1),(.012,1))]).en(c,R if q>0 else rot(0,PI,0)@rot(-.98,0,0)),'hierro','hierro')
            P(cose([[(x,.56+sy*.060*w,.18+sz*.055*w) for sy,sz in((-1,-1),(1,-1),(1,1),(-1,1))] for x,w in((-.22,.80),(-.20,.88),(-.12,1.08),(.12,1.08),(.50,.70),(.52,.62))]),'roble','oscura')
            for x in(-.13,.13,.34):P(torno([(.052+.014*(abs(x)<.2),-.02),(.090+.010*(abs(x)<.2),-.018),(.090+.010*(abs(x)<.2),.018),(.052,.02)],4).en((x,.56,.18),rot(0,0,PI/2)@rot(0,PI/4,0)),'hierro','hierro') if False else P(caja((x,.56,.18),(.030,.142 if abs(x)<.2 else .118,.130 if abs(x)<.2 else .106),b=.008),'hierro','hierro')
            P(aro(.092,.0165,28,9).en((0,.76,.24),rot(PI/2)),'hierro','hierro')
            for t in np.linspace(0,2*PI,11)[:-1]:P(torno([(.014,-.018),(.024,-.018),(.024,.018),(.014,.018)],9).en((math.cos(t)*.092,.76+math.sin(t)*.092,.24),rot(0,0,t)),'cabo','alq',soga=.01) if False else None
    with P.grupo('altas'):   # serviola: de aquí cuelga el ancla
        for s in(1,-1):
            y=YSE+.08;xs=media(ZSE,y);a=A([s*(xs-.55),y-.16,ZSE-.06]);b=A([s*(CANC[0]+.08),y+.40,ZSE+.06]);d=nz(b-a);P(barre([a,a+(b-a)*.5,b],redondo(.13,.14,.018),(0,1,0)),'roble','oscura',.03)
            P(caja(b+d*.016,(.028,.15,.15),rot(0,-.21*s,s*math.atan2(d[1],abs(d[0]))),.008),'pintada','ocre')
            P(barre(curva([(s*(xs+.05),y-.85,ZSE),(s*(xs+.20),y-.36,ZSE+.02),(s*(xs+.34),y+.10,ZSE+.04)],8),redondo(.11,.13,.014),(0,0,1)),'roble','oscura')
