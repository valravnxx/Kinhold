"""Los tres palos de la urca, sus cofas, el bauprés, la jarcia que no se mueve, las vergas, la entena, el timón con su pinzote y el ancla."""
from interior import *
EST=.040
# --- medidas del aparejo: palo macho, cofa, mastelero y perilla; y cada verga con su altura arriba del todo
MA=dict(mayor=dict(z=ZM,r=.235,cof=13.40,alto=15.10,mt=(12.95,22.6),rc=1.06),trin=dict(z=ZT,r=.215,cof=12.50,alto=14.05,mt=(12.10,20.6),rc=.96))
VER=dict(v_mayor=dict(z=ZM,l=6.55,y=12.30,r=.150,dz=.42),v_gavia=dict(z=ZM,l=4.10,y=20.70,r=.098,dz=.62),v_trin=dict(z=ZT,l=5.85,y=11.45,r=.138,dz=.40),v_vela=dict(z=ZT,l=3.65,y=18.75,r=.090,dz=.60))
ENT=dict(y=10.60,a=(0,-4.55,4.10),b=(0,6.05,-5.45))          # la entena de la mesana, desde donde cuelga
b0=A([0,3.42,10.60]);b1=A([0,6.95,21.0]);bq=lambda z:b0+(b1-b0)*((z-b0[2])/(b1[2]-b0[2]))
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
            z,r=q['z'],q['r'];y0=float(yc(0,z));H=q['alto'];y=np.r_[y0-.25,y0,np.linspace(y0+.6,H,14)];f=lambda h:np.interp(h,[y0,y0+6,H],[r,r*.93,r*.74]);P(tubo([[0,h,z] for h in y],f(y),28,(0,0,1)),'roble','palo',.0,.8)
            for h in np.r_[np.linspace(y0+1.5,q['cof']-1.6,7),q['cof']-.9]:   # reatas: vueltas de cabo que abrazan el palo hecho de varias piezas
                for d in(-.036,0,.036):P(aro(float(f(h))+.004,.019,28,7).en((0,h+d,z)),'cabo','alq',.05,soga=.019)
            cofa(P,z,q['cof'],q['rc']);a,b=q['mt'];zt=z+r+.10
            y=np.linspace(a,b,14);P(tubo([[0,h,zt] for h in y],np.interp(y,[a,H,b],[r*.60,r*.56,r*.22]),20,(0,0,1)),'roble','palo',0,.8);P(caja((0,a-.02,zt),(.24,.16,.24),b=.02),'roble','oscura');P(caja((0,H-.03,z+(r+.10)/2),(r*2.0,.17,r*2+.62),b=.03),'roble','oscura')
            # crucetas del mastelero
            for s in(1,-1):P(caja((s*.11,b-1.42,zt),(.055,.10,.62),b=.012),'roble','oscura')
            for d in(-.18,.18):P(caja((0,b-1.34,zt+d),(.92,.055,.065),b=.012),'roble','oscura')
            for j in range(3):P(aro(r*.27+.012,.014,20,6).en((0,b-1.24+.027*j,zt)),'cabo','alq',soga=.013)
            P(torno(suave([(.030,0),(.058,.012),(.072,.030),(.072,.05),(.046,.075),(.004,.085)],2),20).en((0,b-.02,zt)),'bronce','bronce')
            for j in range(5):P(aro(r*.80+.006*j,.022,28,7).en((0,q['cof']+.09+.040*j,z-.01)),'cabo','alq',soga=.020)
        # mesana: de una pieza, con una cofa pequeña
        z=ZE;y0=float(yq(0,z));y=np.r_[y0-.25,y0,np.linspace(y0+.6,15.6,14)];P(tubo([[0,h,z] for h in y],np.interp(y,[y0,11,15.6],[.155,.135,.055]),22,(0,0,1)),'roble','palo',0,.8)
        for h in(5.6,7.4,9.2,11.0):
            for d in(-.03,0,.03):P(aro(.155-.003*(h-4)+.002,.015,22,6).en((0,h+d,z)),'cabo','alq',.05,soga=.015)
        for s in(1,-1):P(caja((s*.13,11.86,z),(.07,.11,.80),b=.012),'roble','oscura')
        for d in(-.26,.26):P(caja((0,11.95,z+d),(1.05,.065,.075),b=.012),'roble','oscura')
        for j in range(3):P(aro(.142,.017,22,6).en((0,12.02+.033*j,z)),'cabo','alq',soga=.015)
        P(torno(suave([(.028,0),(.052,.012),(.064,.030),(.064,.045),(.040,.066),(.004,.075)],2),18).en((0,15.58,z)),'bronce','bronce')
        # bauprés
        q=np.linspace(0,1,11)[:,None];P(tubo(b0*(1-q)+b1*q,np.interp(q[:,0],[0,.35,1],[.205,.200,.095]),22),'roble','palo',0,.8);d=nz(b1-b0);Rb=np.stack([[1.,0,0],d,np.cross([1.,0,0],d)],1)
        zuncho(P,b1-d*.12,.100,Rb)
        for k in range(9):P(aro(.206-.0012*k,.016,26,6).en(bq(14.35+.032*k),Rb),'cabo','alq',soga=.016)
        for z_ in(18.6,19.6,20.4):P(aro(np.interp(z_,[10.6,14.2,21],[.205,.2,.095])+.010,.014,24,7).en(bq(z_),Rb),'hierro','hierro')
        for s in(1,-1):   # trinca del bauprés al tajamar
            for k in range(3):P(tubo(curva([bq(14.37+.09*k)+A([s*.20,0,0]),bq(14.37+.09*k)+A([s*.10,-.50,.0]),A([s*.05,3.45-.02*k,14.42+.05*k])],8),.016,6),'cabo','alq',soga=.016)
        # cebadera: la verga cruzada debajo del bauprés, con su vela aferrada
        zc_=17.2;c=bq(zc_)-A([0,.36,-.05]);P(tubo([c+A([x,0,0]) for x in np.linspace(-3.5,3.5,13)],np.interp(np.abs(np.linspace(-3.5,3.5,13)),[0,2,3.5],[.088,.080,.042]),14,(0,1,0)),'roble','palo',0,.8)
        U=np.linspace(-3.1,3.1,41);t=np.arange(18)*2*PI/18;P(cose([[(c[0]+x,c[1]+.115+(.095+.03*(1-abs(x)/3.1))*(1-.30*abs(math.cos(PI*(x+3.1)/6.2*7))**10)*(1+.06*math.sin(3*w+x*5))*math.sin(w),c[2]+.02-(.110+.03*(1-abs(x)/3.1))*(1-.30*abs(math.cos(PI*(x+3.1)/6.2*7))**10)*(1+.05*math.sin(4*w-x*7))*math.cos(w)) for w in -t] for x in U]),'lona','lona',.02)
        for i in range(8):x=-3.1+6.2*i/7;P(aro(.115,.009,18,6).en((c[0]+x*.985,c[1]+.07,c[2]+.01),rot(0,0,PI/2),(1.3,1,1)),'cabo','cabo2',soga=.009)
        for s in(1,-1):cabo(P,c+A([s*3.40,.04,0]),bq(20.2)-A([0,.05,0]),.011,n=8,col='cabo');cabo(P,c+A([s*3.40,0,0]),bq(15.0)+A([s*.16,.12,0]),.011,.35,n=10,col='cabo')
        for k in range(3):P(tubo([bq(zc_)+A([math.cos(w)*.20,math.sin(w)*.20-.0,0])-A([0,.0 if math.sin(w)>0 else .16,0]) for w in np.linspace(0,2*PI,17)]+A([0,0,.03*k-.03]),.012,6),'cabo','alq',soga=.012)
    with P.grupo('obenques'):
        for k in PALOS:
            for s in(1,-1):
                pie,sup,tope=pies(k,s);zo=PALOS[k]['zo'];al=.55 if k=='mesana' else 0.
                for p,u,z in zip(pie,sup,zo):
                    d=nz(u-p);c=p+d*.10;R=vigota(P,c,d,s);vigota(P,u,d,s)
                    for o in(-.040,0,.040):
                        w=nz(np.cross(d,R[:,1]));P(tubo([c+w*o+d*(.055 if o==0 else .02)+R[:,1]*.02,(c+u)/2+w*o,u+w*o*1.-d*(.055 if o==0 else .02)+R[:,1]*.02],.0095,6),'cabo','cabo',.05,soga=.0095)
                    q=np.linspace(0,1,12)[:,None];a,b=u+d*.085,tope;P(tubo(a*(1-q)+b*q,np.linspace(.028,.023,12),8,(.3,.7,.55)),'cabo','alq',.03,soga=.026)
                    for h in(.16,.28,.40):P(tubo([a+d*(h-.032),a+d*(h-.026),a+d*(h+.026),a+d*(h+.032)],[.030,.0365,.0365,.030],9,(.3,.7,.55)),'cabo','cabo2',soga=.01)
                    e=p-A([0,.02,0]);yb=p[1]-.72;f=A([s*(media(z,yb)+.03),yb,z])   # cadenote
                    for j in range(3):P(barre([e+(f-e)*(j/3+.02),e+(f-e)*((j+1)/3+.03)],redondo(.030,.015,.004),(0,0,1)),'hierro','hierro')
                    P(caja(f,(.022,.16,.06),b=.006),'hierro','hierro');clavo(P,f+A([s*.012,.04,0]),(s,0,0),.014,.008);clavo(P,f+A([s*.012,-.04,0]),(s,0,0),.014,.008)
                y0=max(u[1] for u in sup)+.25
                # flechastes: en el mayor, los de popa del portalón y los de proa van cada uno por su lado
                gr=[(0,1),(2,3)] if k=='mayor' else [tuple(range(len(zo)))]
                for G in gr:
                    for y in np.arange(y0,tope[1]-1.5,.38):
                        q=A([sup[i]+(tope-sup[i])*((y-sup[i][1])/(tope[1]-sup[i][1])) for i in G]);L=[]
                        for i in range(len(q)-1):
                            for m in(0,.5):L.append(q[i]*(1-m)+q[i+1]*m-A([0,.018 if m else 0,0]))
                        L.append(q[-1]);P(tubo(L,.0105,6),'cabo','alq',.04,soga=.0105)
                        for u in q:P(tubo([u-A([0,.022,0]),u+A([0,.022,0])],.031,7,(0,0,1)),'cabo','alq',soga=.011)
        for k,q in MA.items():   # obencadura del mastelero, desde la cofa, y sus arraigadas por debajo
            z,zt=q['z'],q['z']+q['r']+.10;b=q['mt'][1]
            for s in(1,-1):
                L=[]
                for o in(-.55,-.15,.25):
                    x=math.sqrt(q['rc']**2-o*o)+.02;p=A([s*x,q['cof']+.10,z+o]);t=A([s*.07,b-1.22,zt]);d=nz(t-p);vigota(P,p+d*.05,d,s);vigota(P,p+d*.36,d,s)
                    for w in(-.03,0,.03):cabo(P,p+d*.06+A([0,0,w]),p+d*.35+A([0,0,w]),.007,n=2,col='cabo')
                    cabo(P,p+d*.43,t,.017,n=9);L.append((p+d*.43,t));cabo(P,p-A([0,.12,0]),A([s*(q['r']+.02),q['cof']-1.55,z+o*.35]),.016,n=5)
                for y in np.arange(q['cof']+1.2,b-2.4,.40):
                    e=[a+(t-a)*((y-a[1])/(t[1]-a[1])) for a,t in L];P(tubo(e,.0085,6),'cabo','alq',.04,soga=.0085)
                # burda del mastelero, a popa de los obenques
                zb={'mayor':-3.42,'trin':6.98}[k];y=float(yr(zb));p=A([s*(media(zb,y-.3)+.34),y-.24,zb]);t=A([s*.05,b-1.20,zt-.05]);d=nz(t-p);vigota(P,p+d*.10,d,s);vigota(P,p+d*.48,d,s)
                for w in(-.032,0,.032):cabo(P,p+d*.12+A([0,0,w]),p+d*.46+A([0,0,w]),.008,n=2,col='cabo')
                cabo(P,p+d*.55,t,.018,n=14);e=p-A([0,.02,0]);f=A([s*(media(zb,y-.96)+.03),y-.96,zb]);[P(barre([e+(f-e)*(j/3+.02),e+(f-e)*((j+1)/3+.03)],redondo(.030,.015,.004),(0,0,1)),'hierro','hierro') for j in range(3)];P(caja(f,(.022,.16,.06),b=.006),'hierro','hierro')
        # estays: el mayor, al pie del trinquete, abierto en dos para no estorbar; los demás, de tope a tope y al bauprés
        def estay(a,b,r,tensa=.40):
            a=A(a,float);b=A(b,float);d=nz(a-b);vigota(P,b+d*.09,d,1);vigota(P,b+d*(.09+tensa),d,1);w=nz(np.cross(d,[1.,0,0]))
            for o in(-.036,0,.036):cabo(P,b+d*.11+w*o,b+d*(.07+tensa)+w*o,.009,n=2,col='cabo')
            cabo(P,b+d*(.16+tensa),a,r,n=16)
            for h in(.25,.37,.49):P(tubo([b+d*(tensa+h-.032),b+d*(tensa+h-.026),b+d*(tensa+h+.026),b+d*(tensa+h+.032)],[r,r*1.22,r*1.22,r],9,(.3,.7,.55)),'cabo','cabo2',soga=.01)
        estay((0,13.62,ZM+.30),(0,ESM[1],ESM[2]),.042);P(tubo(curva([(-.22,ESM[1]-.02,ZT-.05),(-.16,ESM[1],ZT-.32),(0,ESM[1],ESM[2]+.03),(.16,ESM[1],ZT-.32),(.22,ESM[1]-.02,ZT-.05),(0,ESM[1]-.03,ZT+.23),(-.22,ESM[1]-.02,ZT-.05)],26),.030,8),'cabo','alq',soga=.028)
        estay((0,12.70,ZT+.28),tuple(bq(16.0)+A([0,.18,0])),.038);P(aro(.215,.028,28,9).en(bq(16.0),Rb),'cabo','alq',soga=.024)
        cabo(P,(0,21.35,ZM+.36),(0,12.75,ZT-.24),.019,n=14);cabo(P,(0,19.35,ZT+.36),tuple(bq(20.2)+A([0,.10,0])),.019,n=14);cabo(P,(0,11.95,ZE+.16),(0,4.3,ZM-.24),.022,n=14);P(aro(.245,.022,26,8).en((0,4.28,ZM)),'cabo','alq',soga=.02)
        cabo(P,tuple(bq(19.6)-A([0,.12,0])),(0,.95,14.05),.030,n=10);P(caja((0,.95,14.0),(.10,.18,.12),b=.02),'hierro','hierro')
        for s in(1,-1):   # mostachos del bauprés y su marchapiés
            a=bq(19.6)+A([s*.12,0,0]);b=A([s*(media(12.9,3.2)+.03),3.2,12.9]);d=nz(a-b);cabo(P,b+d*.42,a,.017,n=9);vigota(P,b+d*.33,d,s);vigota(P,b+d*.08,d,s);P(caja(b,(.03,.12,.07),b=.008),'hierro','hierro')
            for o in(-.03,0,.03):cabo(P,b+d*.08+A([0,o,0]),b+d*.33+A([0,o,0]),.007,n=2,col='cabo')
            q=[bq(z)+A([s*.15,-.02-.45*(1-((z-17.9)/2.6)**2),0]) for z in np.linspace(15.3,20.5,15)];P(tubo(q,.011,6),'cabo','alq',soga=.011)
        # el candeletón: el aparejo de la estiba, colgado del estay mayor encima de la escotilla. El cabo que baja lo pone el juego
        c=EST_C;P(aro(.062,.014,22,8).en(c+A([0,.10,0]),rot(PI/2)),'cabo','alq',soga=.013);motonera(P,c-A([0,.06,0]),(0,1,0),1.55)
        for s in(1,-1):cabo(P,c+A([0,.12,0]),A([s*.03,13.0,ZM+.30]),.015,n=8)
    vergas(P);firmes(P);timon(P);ancla(P)
    with P.grupo('moton'):motonera(P,(0,0,0),(0,1,0),1.15)
    with P.grupo('garrucho'):P(aro(.268,.0175,30,7),'roble','claro',.05)
ESM=(0,float(yc(0,ZT))+1.75,ZT-.62)                                   # donde hace firme el estay mayor
def _es(z):a,b=A([0,13.62,ZM+.30]),A(ESM);return a+(b-a)*((z-a[2])/(b[2]-a[2]))
EST_C=_es(2.55)-A([0,.16,0])
# cornamusas por dentro de la borda, donde se hacen firmes los cabos que vienen de las velas: (z, alto sobre la cubierta)
FIR=dict(escota_m=-5.42,amura_m=3.58,escota_t=6.05,amura_t=11.75)
def firme_en(z,h=.62):return A([media_d(z,h)-.145,float(yd(z))+h,z])
BRZ=(-10.6,.34)
def firmes(P):
    with P.grupo('cubierta'):
        for s in(1,-1):
            for z in FIR.values():p=firme_en(z);cornamusa(P,s*(p[0]+.015),p[1],z,rot(0,0,s*PI/2),.95)
            z,h=BRZ;x=media(z,float(yr(z))-.01)-.125;cornamusa(P,s*x,float(yr(z))+h,z,rot(0,0,s*PI/2),1.)
        # barra de la escota de mesana, sobre el coronamiento
        y=TOPE+.10;z=tz(TOPE)+.02;P(tubo(curva([(-1.22,y-.10,z),(-1.20,y+.10,z),(-1.08,y+.17,z),(-.30,y+.19,z),(.42,y+.17,z),(.54,y+.10,z),(.56,y-.08,z)],30),.020,10,(0,0,1)),'hierro','hierro')
        for x in(-1.22,.56):P(torno([(.055,0),(.055,.012),(.03,.03)],14).en((x,y-.055,z)),'hierro','hierro')
def vergas(P):
    for g,q in VER.items():
        with P.grupo(g):
            L,r,c=q['l'],q['r'],A([0,q['y'],q['z']+q['dz']]);x=np.linspace(-L,L,17);P(tubo([c+A([a,0,0]) for a in x],np.interp(np.abs(x),[0,L*.55,L*.95,L],[r,r*.88,r*.48,r*.42]),18,(0,1,0)),'roble','palo',0,.8)
            for s in(1,-1):
                zuncho(P,c+A([s*L*.955,0,0]),r*.47,rot(0,0,PI/2),.022,.010);P(aro(.032,.009,18,7).en(c+A([s*L*.955,-r*.47-.035,0]),rot(PI/2)),'hierro','hierro')
                # marchapiés con sus estribos
                n=5;pt=[]
                for k in range(n+1):
                    u=.10+.84*k/n;pt.append((s*L*u,-.0 if k in(0,n) else -.62,-.08))
                M=[]
                for a,b in zip(pt[:-1],pt[1:]):M+=[a,((a[0]+b[0])/2,min(a[1],b[1])-.10,-.08)]
                M.append(pt[-1]);P(tubo(curva([c+A(m) for m in M],44),.011,6),'cabo','alq',soga=.011)
                for m in pt[1:-1]:P(tubo([c+A([m[0],0,-r*.7]),c+A(m)],.008,6,(1,0,0)),'cabo','alq',soga=.008)
            # racamento: las bolas que abrazan el palo y dejan subir y bajar la verga
            zp=q['z']+(0 if g in('v_mayor','v_trin') else MA['mayor' if 'gavia' in g else 'trin']['r']+.10);rp=.235 if g=='v_mayor' else .215 if g=='v_trin' else .11
            for h in(-.075,.075):
                t=np.linspace(-.35,PI+.35,11);pts=[A([math.cos(w)*(rp+.055),q['y']+h,zp-math.sin(w)*(rp+.055)]) for w in t];P(tubo([c+A([rp+.04,h,-r*.5])]+pts+[c+A([-rp-.04,h,-r*.5])],.010,6),'cabo','alq',soga=.010)
                for p in pts[1:-1]:P(torno([(.036*math.sin(w),-.036*math.cos(w)) for w in np.linspace(.05,PI-.05,8)],12).en(p),'roble','claro',.05)
            for s in(1,-1):P(tubo([(s*.09+math.cos(w)*0,q['y']+math.cos(w)*(r+.012),c[2]+math.sin(w)*(r+.012)) for w in np.linspace(0,2*PI,19)],.014,6,(1,0,0)),'cabo','alq',soga=.014)
            P(tubo(curva([(-.09,q['y']+r+.01,c[2]),(-.05,q['y']+r+.13,c[2]-.06),(0,q['y']+r+.18,c[2]-.09),(.05,q['y']+r+.13,c[2]-.06),(.09,q['y']+r+.01,c[2])],10),.016,7),'cabo','alq',soga=.015)
            for s in(1,-1):   # tojinos en los penoles
                for u in(.90,.945):P(caja(c+A([s*L*u,r*.5,0]),(.05,.030,.05),b=.008),'roble','oscura')
    with P.grupo('entena'):
        c=A([0,ENT['y'],ZE]);dx=A([.24,0,0]);a,b=c+dx+A(ENT['a']),c+dx+A(ENT['b']);q=np.linspace(0,1,15)[:,None];P(tubo(a*(1-q)+b*q,np.interp(q[:,0],[0,.35,.55,1],[.075,.112,.105,.045]),18),'roble','palo',0,.8);d=nz(b-a);R=np.stack([[1.,0,0],d,np.cross([1.,0,0],d)],1)
        for k,r in((.015,.074),(.985,.047)):zuncho(P,a+(b-a)*k,r,R,.022,.010)
        m=a+(b-a)*(4.10/9.55)
        for o in(-.10,.10):
            P(tubo([m+d*o+A([math.cos(w)*.125,0,0])+R[:,2]*math.sin(w)*.125 for w in np.linspace(0,2*PI,19)],.013,6,tuple(d)),'cabo','alq',soga=.013)
        for h in(-.05,.05):
            t=np.linspace(0,2*PI,17);pts=[A([math.cos(w)*.20,ENT['y']+h+.02,ZE+math.sin(w)*.20]) for w in t];P(tubo(pts,.009,6,(0,1,0)),'cabo','alq',soga=.009)
            for p in pts[2:-2:1]:
                if p[0]<.12:P(torno([(.030*math.sin(w),-.030*math.cos(w)) for w in np.linspace(.05,PI-.05,8)],11).en(p),'roble','claro',.05)
HY=2.96;IN=.145;ZT0=float(tz(0.))-.34;zeje=lambda y:ZT0-IN*y;YPI=float(yq(0,ZPI))
def timon(P):
    """la pala y la caña giran juntas alrededor del eje caído (0,0,ZT0); el pinzote, sobre su rodillo, en (0,YPI,ZPI)"""
    R=rot(-math.atan(IN),0,0);k=1/math.cos(math.atan(IN))
    with P.grupo('timon'),P.en((0,0,ZT0),R):
        Y=np.linspace(-2.85,2.45,16)*k;W=lambda y:1.18 if y<-.2 else max(1.18-.34*(y+.2),.42)
        for q in range(5):
            a,b=q/5+.002,(q+1)/5-.002;P(cose([[(-e,y,.09-W(y)*a),(-e+.006,y,.09-W(y)*b),(e-.006,y,.09-W(y)*b),(e,y,.09-W(y)*a)] for y in Y for e in(.070-.012*q,)]),'roble','oscura',.06)
        for y in(-2.1,-1.1,-.1,.9,1.75):
            for s in(1,-1):P(caja((s*.076,y*k,.09-W(y)*.40),(.014,.075,W(y)*.86),b=.004),'hierro','hierro');[clavo(P,(s*.083,y*k,.09-W(y)*q),(s,0,0),.013,.006) for q in(.12,.32,.52,.72)]
        t=(HY+.30)*k;P(barre([[0,2.05*k,-.02],[0,2.3*k,0],[0,t-.10,0],[0,t,0]],redondo(.26,.32,.03),(1,0,0)),'roble','oscura',.03)
        for y in(t-.10,HY*k-.26):P(torno([(.19,-.028),(.226,-.026),(.226,.026),(.19,.028)],4).en((0,y,0),rot(0,PI/4,0)),'hierro','hierro')
    with P.grupo('timon'):
        z0=zeje(HY);zz=np.r_[z0-.24,z0-.05,np.linspace(z0+.25,ZPI-.10,9),ZPI+.10];P(barre([(0,HY-.05*(z-z0)/(ZPI-z0),z) for z in zz],redondo(.15,.15,.030,2),(1,0,0),np.r_[.9,1.15,np.linspace(1.12,.72,9),.60]),'roble','roble2',.03)
        P(aro(.066,.012,20,7).en((0,HY-.05,ZPI),rot(0,0,0),(1,1,1)),'hierro','hierro')
    with P.grupo('pinzote'):
        y=np.r_[HY-.16,HY-.10,np.linspace(HY+.1,YPI+.9,8),YPI+1.12,YPI+1.19];P(tubo([(0,q,ZPI) for q in y],np.r_[.018,.030,np.linspace(.040,.034,8),.030,.018],14,(0,0,1)),'roble','claro',.02)
        w=np.linspace(0,14*2*PI,14*14);P(tubo([(math.cos(q)*.040,YPI+.72+.30*i/len(w),ZPI+math.sin(q)*.040) for i,q in enumerate(w)],.0095,6,(0,1,0)),'cabo','cabo',soga=.0095)
        P(torno(suave([(.018,0),(.040,.012),(.046,.035),(.030,.06),(.003,.068)],2),14).en((0,YPI+1.17,ZPI)),'roble','oscura')
    with P.grupo('cubierta'):   # el cepo del rodillo, donde apoya el pinzote
        for s in(1,-1):P(caja((0,YPI+.05,ZPI+s*.115),(.62,.14,.075),b=.016),'roble','regala',.03)
        for s in(1,-1):P(caja((s*.265,YPI+.05,ZPI),(.09,.13,.16),b=.012),'roble','regala',.03)
        for s in(1,-1):P(torno([(.040,-.075),(.048,-.07),(.048,.07),(.040,.075)],16).en((s*.105,YPI+.06,ZPI),rot(PI/2)),'bronce','bronce');cornamusa(P,s*ATA[0],float(yq(ATA[0],ZPI)),ZPI,rot(0,PI/2,0),.85)
ATA=(1.25,.10)
ZSE=11.05;CANC=A([media(10.35,2.45)+.26,2.55,10.95]);YG=ym+1.95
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
    with P.grupo('casco'):   # serviola: de aquí cuelga el ancla
        for s in(1,-1):
            y=float(yr(ZSE));xs=media(ZSE,y);a=A([s*(xs-.55),y-.16,ZSE-.06]);b=A([s*(CANC[0]+.08),y+.40,ZSE+.06]);d=nz(b-a);P(barre([a,a+(b-a)*.5,b],redondo(.13,.14,.018),(0,1,0)),'roble','oscura',.03)
            P(caja(b+d*.016,(.028,.15,.15),rot(0,-.21*s,s*math.atan2(d[1],abs(d[0]))),.008),'pintada','ocre')
            P(barre(curva([(s*(xs-.02),y-.80,ZSE),(s*(xs+.16),y-.32,ZSE+.02),(s*(xs+.30),y+.12,ZSE+.04)],8),redondo(.11,.13,.014),(0,0,1)),'roble','oscura')
