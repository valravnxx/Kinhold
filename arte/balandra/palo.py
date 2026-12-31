"""Palo, mastelero, bauprés y la jarcia que no se mueve; botavara, pico, timón, ancla y las piezas sueltas del aparejo."""
from interior import *
O_=A([0,0,ZM]);yb=4.30;bo0,bo1=A([0,yb,-.34]),A([0,yb+1.40,-15.2]);pk0,pk1=A([0,12.55,-.25]),A([0,17.0,-8.3])
b0=A([0,2.72,8.0]);b1=A([0,5.90,18.4]);EST=.036
def vigota(P,c,d,s):
    """vigota de tres agujeros, en su estrobo"""
    d=nz(d);n=nz(np.cross(d,[0,0,1.])*s);R=np.stack([np.cross(n,d),n,d],1);P(torno(suave([(.004,-.034),(.060,-.032),(.082,-.018),(.078,0),(.082,.018),(.060,.032),(.004,.034)],2),22).en(c,R),'roble','negro',.05)
    for a in(PI/2,PI/2+2.1,PI/2-2.1):P(torno([(.013,.030),(.013,.036),(.001,.0365)],9).en(A(c)+R@A([.040*math.cos(a),0,.040*math.sin(a)]),R),'liso','negro',0);P(torno([(.013,-.030),(.013,-.036),(.001,-.0365)],9).en(A(c)+R@A([.040*math.cos(a),0,.040*math.sin(a)]),R),'liso','negro',0)
    P(aro(.084,.0135,26,7).en(c,R),'cabo','alq',soga=.0135);return R
def cabo(P,a,b,r=.018,co=0.,n=9,col='alq'):
    k=np.linspace(0,1,n)[:,None];p=A(a)*(1-k)+A(b)*k;p[:,1]-=(co*4*k*(1-k))[:,0];P(tubo(p,r,7,(.31,.77,.55)),'cabo',col,.03,soga=r)
def palo(P):
    with P.grupo('palo'):
        y=np.r_[ym-.25,ym,np.linspace(ym+.6,15.6,14)];P(tubo([[0,q,ZM] for q in y],np.interp(y,[YS,ym,8.5,15.6],[.21,.21,.188,.145]),26,(0,0,1)),'roble','palo',.0,.8)
        for q in(3.4,5.6,7.4,9.2,11.0,12.4,13.4):r=np.interp(q,[ym,8.5,15.6],[.21,.188,.145]);P(torno([(r-.01,q-.035),(r+.010,q-.033),(r+.010,q+.033),(r-.01,q+.035)],28).en((0,0,ZM)),'hierro','hierro')
        y=np.linspace(13.95,21.2,12);P(tubo([[0,q,ZM+.31] for q in y],np.interp(y,[13.95,15.7,21.2],[.112,.106,.042]),18,(0,0,1)),'roble','palo',0,.8);P(caja((0,13.93,ZM+.31),(.19,.15,.19),b=.02),'roble','oscura')
        # tamborete, baos de la cofa y crucetas
        P(caja((0,15.55,ZM+.15),(.36,.15,.76),b=.03),'roble','oscura')
        for s in(1,-1):P(caja((s*.19,14.12,ZM+.12),(.085,.15,1.02),b=.016),'roble','oscura')
        for z in(-.24,.13,.50):P(caja((0,14.23,ZM+z),(1.22 if z!=.12 else .96,.080,.095),b=.018),'roble','oscura')
        for s in(1,-1):P(barre(curva([(s*.155,13.45,ZM),(s*.20,13.72,ZM),(s*.205,14.02,ZM)],8),redondo(.05,.15,.012),(0,0,1)),'roble','oscura')
        for k in range(4):P(aro(.180+.006*k,.021,26,7).en((0,14.31+.038*k,ZM-.02)),'cabo','alq',soga=.019)
        P(torno(suave([(.034,0),(.062,.012),(.078,.030),(.078,.05),(.050,.075),(.004,.085)],2),20).en((0,21.18,ZM+.31)),'bronce','bronce')
        P(torno(suave([(.12,-.02),(.215,-.01),(.215,.03),(.16,.045)],2),24).en((0,yb-.125,ZM)),'roble','oscura')
        # guía de la driza de la mayor: por aquí pasa el cabo que se iza
        for s in(1,):P(tubo(curva([(s*.18,YG-.02,ZM-.03),(s*.26,YG-.01,ZM-.07),(s*.30,YG,ZM-.09)],7),.014,8),'hierro','hierro');P(aro(.030,.012,20,8).en((s*.34,YG,ZM-.10),rot(.6,0,.35)),'roble','oscura')
        # bauprés
        q=np.linspace(0,1,10)[:,None];P(tubo(b0*(1-q)+b1*q,np.interp(q[:,0],[0,.35,1],[.175,.172,.085]),20),'roble','palo',0,.8);d=nz(b1-b0);Rb=np.stack([[1.,0,0],d,np.cross([1.,0,0],d)],1)
        P(torno([(.092,-.07),(.106,-.06),(.106,.06),(.092,.07)],18).en(b1-d*.12,Rb),'hierro','hierro')
        yq=lambda z:b0+(b1-b0)*((z-8.0)/10.4)
        for k in range(8):P(aro(.176-.0012*k,.014,24,6).en(yq(11.75+.03*k),Rb),'cabo','alq',soga=.014)   # trincas
        P(aro(.104,.015,24,7).en(yq(17.7),Rb),'hierro','hierro');P(aro(.100,.012,22,7).en(yq(18.05),Rb),'hierro','hierro')
    with P.grupo('obenques'):
        for s in(1,-1):   # obenques, vigotas, cadenas y flechastes
            pie,sup=pies(s)
            for p,u,z in zip(pie,sup,ZO):
                d=nz(u-p);c=p+d*.10;R=vigota(P,c,d,s);vigota(P,u,d,s)
                for o in(-.040,0,.040):
                    w=nz(np.cross(d,R[:,1]));a0=.04 if o==0 else -.018;P(tubo([c+w*o+d*(.055 if o==0 else .02)+R[:,1]*.02,(c+u)/2+w*o,u+w*o*1.-d*(.055 if o==0 else .02)+R[:,1]*.02],.0095,6),'cabo','cabo',.05,soga=.0095)
                q=np.linspace(0,1,12)[:,None];a,b=u+d*.085,tope*A([s,1,1]);P(tubo(a*(1-q)+b*q,np.linspace(.026,.022,12),8,(.3,.7,.55)),'cabo','alq',.03,soga=.024)
                for h in(.16,.28,.40):P(tubo([a+d*(h-.032),a+d*(h-.026),a+d*(h+.026),a+d*(h+.032)],[.028,.0345,.0345,.028],9,(.3,.7,.55)),'cabo','cabo2',soga=.01)
                P(tubo([a+d*.0,a+d*.24+w*.0+A([0,0,.030]),a+d*.44+A([0,0,.028])],.015,6),'cabo','alq',soga=.015) if False else None
                # cadenote: tres eslabones de hierro hasta la tabla
                e=p-A([s*.0,.02,0]);f=A([s*(media(z,p[1]-.62)+.03),p[1]-.62,z]);dd=nz(f-e)
                for k in range(3):P(barre([e+(f-e)*(k/3+.02),e+(f-e)*((k+1)/3+.03)],redondo(.030,.015,.004),(0,0,1)),'hierro','hierro')
                P(caja(f,(.022,.16,.06),b=.006),'hierro','hierro');clavo(P,f+A([s*.012,.04,0]),(s,0,0),.014,.008);clavo(P,f+A([s*.012,-.04,0]),(s,0,0),.014,.008)
            for y in np.arange(3.85,13.3,.38):
                q=A([u+(tope*A([s,1,1])-u)*((y-u[1])/(tope[1]-u[1])) for u in sup]);L=[]
                for i in range(3):
                    for k in(0,.5):L.append(q[i]*(1-k)+q[i+1]*k-A([0,.018 if k else 0,0]))
                L.append(q[3]);P(tubo(L,.0105,6),'cabo','alq',.04,soga=.0105)
                for u in q:P(tubo([u-A([0,.022,0]),u+A([0,.022,0])],.031,7,(0,0,1)),'cabo','alq',soga=.011)
            # el pie de la burda; ella la pone el juego, que la de sotavento se larga para que pase la botavara
            y7=float(yr(-2.35));p=A([s*(media(-2.35,2.4)+.06),y7+.03,-2.35]);d=A([0,1.,0])
            P(aro(.030,.008,16,6).en(p+d*.03,rot(0,0,PI/2)),'hierro','hierro')
            a=yq(18.05)+A([s*.11,0,0]);b=A([s*(media(9.55,2.75)+.05),2.78,9.55]);d=nz(a-b);cabo(P,b+d*.42,a,.016,n=9);vigota(P,b+d*.33,d,s);vigota(P,b+d*.08,d,s)
            for o in(-.03,0,.03):cabo(P,b+d*.08+A([0,o,0]),b+d*.33+A([0,o,0]),.007,n=2,col='cabo')
            P(caja(b,(.03,.12,.07),b=.008),'hierro','hierro')
        # estays y barbiquejo
        
        # el estay baja a una gaza en el bauprés, con dos vigotas y su acollador
        c0=yq(11.2);aa=c0+A([0,.165,0]);bb=A([0,14.32,ZM+.22]);d=nz(bb-aa);P(aro(.186,.026,28,9).en(c0,Rb),'cabo','alq',soga=.024);P(aro(.180,.014,26,7).en(c0+nz(b1-b0)*.05,Rb),'cabo','alq',soga=.014)
        vigota(P,aa+d*.085,d,1);vigota(P,aa+d*.36,d,1);w=nz(np.cross(d,[1.,0,0]))
        for o in(-.040,0,.040):cabo(P,aa+d*.10+w*o,aa+d*.345+w*o,.0095,n=2,col='cabo')
        cabo(P,tuple(bb),tuple(aa+d*.43),EST,n=16)
        for h in(.50,.62,.74):P(tubo([aa+d*(h-.032),aa+d*(h-.026),aa+d*(h+.026),aa+d*(h+.032)],[.036,.044,.044,.036],9,(.3,.7,.55)),'cabo','cabo2',soga=.01)
        cabo(P,(0,17.4,ZM+.40),(0,float(yq(17.7)[1])+.11,17.7),.022,n=16);cabo(P,(0,20.85,ZM+.34),(0,float(yq(18.2)[1])+.09,18.2),.015,n=14)
        P(aro(.036,.010,18,7).en((0,21.0,ZM+.31)),'hierro','hierro')
        cabo(P,tuple(yq(18.05)-A([0,.12,0])),(0,.80,10.56),.028,n=10);P(caja((0,.80,10.52),(.10,.16,.10),b=.02),'hierro','hierro')
        # marchapiés del bauprés
        for s in(1,-1):
            q=[yq(z)+A([s*.14,-.02-.42*(1-((z-14.7)/2.95)**2),0]) for z in np.linspace(11.8,17.6,15)];P(tubo(q,.011,6),'cabo','alq',soga=.011)
    with P.grupo('mayor'):
        with P.en(O_):
            q=np.linspace(0,1,12)[:,None];P(tubo(bo0*(1-q)+bo1*q,np.interp(q[:,0],[0,.55,.95,1],[.110,.150,.100,.092]),20),'roble','palo',0,.8);d=nz(bo1-bo0);R=np.stack([[1.,0,0],d,np.cross([1.,0,0],d)],1)
            for k,r in((.985,.098),(.955,.101),(.872,.112),(.40,.140)):P(torno([(r-.004,-.030),(r+.010,-.028),(r+.010,.028),(r-.004,.030)],24).en(bo0+(bo1-bo0)*k,R),'hierro','hierro')
            for s in(1,-1):P(barre(curva([bo0+A([s*.092,0,-.38]),bo0+A([s*.13,0,-.10]),A([s*.262,yb,.0]),A([s*.250,yb,.14]),A([s*.21,yb,.23])],12),redondo(.075,.15,.018),(0,1,0)),'roble','oscura',.03)
            q=[(math.cos(t)*.262,yb+.02,math.sin(t)*.262) for t in np.linspace(.75,PI-.75,9)];P(tubo(q,.013,8),'cabo','alq',soga=.013)
            for t in np.linspace(.85,PI-.85,6):P(torno([(.034*math.sin(w),-.034*math.cos(w)) for w in np.linspace(.05,PI-.05,8)],12).en((math.cos(t)*.262,yb+.02,math.sin(t)*.262)),'roble','claro')
            P(aro(.034,.009,18,7).en(bo1+A([0,.105,.16]),rot(0,0,PI/2)),'hierro','hierro')
            for x in(-.04,.04):P(aro(.030,.008,18,7).en(A([x,yb+1.40*(13.30-.34)/14.86-.140,-13.30]),rot(0,0,PI/2)),'hierro','hierro')
            for s in(1,-1):cornamusa(P,s*.142,yb+.155,-1.9,rot(0,0,-s*PI/2),.8)
    with P.grupo('pico'):
        with P.en(O_):
            q=np.linspace(0,1,10)[:,None];P(tubo(pk0*(1-q)+pk1*q,np.interp(q[:,0],[0,.5,1],[.096,.118,.064]),18),'roble','palo',0,.8);d=nz(pk1-pk0);R=np.stack([[1.,0,0],d,np.cross([1.,0,0],d)],1)
            for k,r in((.35,.115),(.70,.104),(.985,.067)):P(torno([(r-.004,-.026),(r+.009,-.024),(r+.009,.024),(r-.004,.026)],22).en(pk0+(pk1-pk0)*k,R),'hierro','hierro');P(aro(.028,.008,16,7).en(pk0+(pk1-pk0)*k+R[:,2]*-0+A([0,r+.03,0]),rot(0,0,PI/2)),'hierro','hierro')
            for s in(1,-1):P(barre(curva([pk0+A([s*.080,.17,-.31]),pk0+A([s*.12,.05,-.09]),A([s*.240,12.55,.0]),A([s*.23,12.54,.12]),A([s*.19,12.53,.20])],12),redondo(.065,.12,.016),(0,1,0)),'roble','oscura',.03)
            for t in np.linspace(.85,PI-.85,6):P(torno([(.030*math.sin(w),-.030*math.cos(w)) for w in np.linspace(.05,PI-.05,8)],12).en((math.cos(t)*.242,12.57,math.sin(t)*.242)),'roble','claro')
            P(tubo([(math.cos(t)*.242,12.57,math.sin(t)*.242) for t in np.linspace(.7,PI-.7,9)],.012,8),'cabo','alq',soga=.012);P(aro(.030,.009,18,7).en((0,12.55+.150,-.28),rot(0,0,PI/2)),'hierro','hierro')
    timon(P);ancla(P)
    with P.grupo('moton'):motonera(P,(0,0,0),(0,1,0),1.15)
    with P.grupo('garrucho'):P(aro(.268,.0175,30,7),'roble','claro',.05)
HY=3.98;TIL=-8.62                       # caña: alto en la cabeza del timón y dónde acaba
IN=.188;ZT0=float(tz(0.))-.30;zeje=lambda y:ZT0-IN*y   # el eje del timón va caído, como el codaste
def timon(P):
    """todo gira alrededor del eje caído: el origen del grupo está en (0,0,ZT0)"""
    R=rot(-math.atan(IN),0,0);k=1/math.cos(math.atan(IN))
    with P.grupo('timon'),P.en((0,0,ZT0),R):   # aquí y va por el eje
        Y=np.linspace(-2.55,2.35,14)*k;W=lambda y:.98 if y<0 else .98-.62*min(y/1.7,1)
        for q in range(4):
            a,b=q/4+.002,(q+1)/4-.002;P(cose([[(-e,y,.09-W(y)*a),(-e+.006,y,.09-W(y)*b),(e-.006,y,.09-W(y)*b),(e,y,.09-W(y)*a)] for y in Y for e in(.062-.014*q,)]),'roble','oscura',.06)
        for y in(-2.0,-1.0,0.,1.0):
            for s in(1,-1):P(caja((s*.068,y*k,.09-W(y)*.40),(.014,.070,W(y)*.86),b=.004),'hierro','hierro');[clavo(P,(s*.075,y*k,.09-W(y)*q),(s,0,0),.013,.006) for q in(.15,.4,.68)]
        t=(HY+.17)*k;P(tubo([[0,2.05*k,0],[0,2.15*k,0],[0,t-.22,0],[0,t,0]],[.11,.135,.128,.122],20,(0,0,1)),'roble','oscura',.03)
        for y in(t-.08,t-.31):P(torno([(.126,-.03),(.142,-.028),(.142,.028),(.126,.03)],24).en((0,y,0)),'hierro','hierro')
    with P.grupo('timon'):
        z0=zeje(HY);h=lambda z:HY-.13*(z-z0)/(TIL-z0);L=TIL-z0;zz=np.r_[z0-.14,z0+.05,np.linspace(z0+.5,TIL-.05,10),TIL];P(tubo([(0,h(max(z,z0))+.02*math.sin(PI*np.clip((z-z0)/L,0,1)),z) for z in zz],np.r_[.08,.112,np.linspace(.108,.062,9),.066,.042],16),'roble','palo',.02,.8)
        q=[]
        for i in range(12*16):t=i/12*2*PI;z=TIL-.42+.36*i/(12*16);q.append((math.cos(t)*.070,h(z)+.004+math.sin(t)*.070,z))
        P(tubo(A(q),.0105,6),'cabo','cabo',soga=.0105)
ZSE=8.62;CANC=A([media(8.45,2.2)+.34,2.12,8.42]);YG=ym+1.95;PEST=(11.02,4.02)
def ancla(P):
    CA=CANC
    with P.grupo('ancla'):
        with P.en(CA,None,0.,1.18):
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
            y=float(yr(ZSE));xs=media(ZSE,y);a=A([s*(xs-.55),y-.16,ZSE-.06]);b=A([s*(CANC[0]+.08),y+.36,ZSE+.06]);d=nz(b-a);P(barre([a,a+(b-a)*.5,b],redondo(.13,.14,.018),(0,1,0)),'roble','oscura',.03)
            P(caja(b+d*.016,(.028,.15,.15),rot(0,-.21*s,s*math.atan2(d[1],abs(d[0]))),.008),'pintada','ocre')
            P(barre(curva([(s*(xs-.02),y-.80,ZSE),(s*(xs+.12),y-.32,ZSE+.02),(s*(xs+.23),y+.14,ZSE+.04)],8),redondo(.11,.13,.014),(0,0,1)),'roble','oscura')
def despedaza(P):pass
