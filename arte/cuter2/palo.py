"""Palo, mastelero, bauprés y la jarcia que no se mueve; botavara, pico, timón, ancla y las piezas sueltas del aparejo."""
from interior import *
import sys;sys.path.insert(0,'..')
from subida import subida,cofa_chica
YCO=10.44;FLE=[3.07+.38*k for k in range(19)]   # suelo de la cofa y altura de cada escalón de los obenques (los mismos que en src/logica/jarcia.js)
O_=A([0,0,ZM]);yb=ym+2.06;bo0,bo1=A([0,yb,-.24]),A([0,yb+.62,-10.6]);pk0,pk1=A([0,9.35,-.20]),A([0,12.75,-6.1])
b0=A([0,float(yd(6.0))+.42,5.9]);b1=A([0,4.62,14.0]);EST=.031
def vigota(P,c,d,s):
    """vigota de tres agujeros, en su estrobo"""
    d=nz(d);n=nz(np.cross(d,[0,0,1.])*s);R=np.stack([np.cross(n,d),n,d],1);P(torno(suave([(.004,-.034),(.060,-.032),(.082,-.018),(.078,0),(.082,.018),(.060,.032),(.004,.034)],2),22).en(c,R),'roble','negro',.05)
    for a in(PI/2,PI/2+2.1,PI/2-2.1):P(torno([(.013,.030),(.013,.036),(.001,.0365)],9).en(A(c)+R@A([.040*math.cos(a),0,.040*math.sin(a)]),R),'liso','negro',0);P(torno([(.013,-.030),(.013,-.036),(.001,-.0365)],9).en(A(c)+R@A([.040*math.cos(a),0,.040*math.sin(a)]),R),'liso','negro',0)
    P(aro(.084,.0135,26,7).en(c,R),'cabo','alq',soga=.0135);return R
def cabo(P,a,b,r=.018,co=0.,n=9,col='alq'):
    k=np.linspace(0,1,n)[:,None];p=A(a)*(1-k)+A(b)*k;p[:,1]-=(co*4*k*(1-k))[:,0];P(tubo(p,r,7,(.31,.77,.55)),'cabo',col,.03,soga=r)
def palo(P):
    with P.grupo('palo'):
        y=np.r_[ym-.25,ym,np.linspace(ym+.6,11.6,12)];P(tubo([[0,q,ZM] for q in y],np.interp(y,[YS,ym,6.5,11.6],[.17,.17,.152,.118]),24,(0,0,1)),'roble','palo',.0,.8)
        for q in(2.9,4.6,6.0,7.4,8.8,9.7):r=np.interp(q,[ym,6.5,11.6],[.17,.152,.118]);P(torno([(r-.01,q-.035),(r+.010,q-.033),(r+.010,q+.033),(r-.01,q+.035)],28).en((0,0,ZM)),'hierro','hierro')
        y=np.linspace(10.15,16.2,12);P(tubo([[0,q,ZM+.27] for q in y],np.interp(y,[10.15,11.7,16.2],[.092,.088,.036]),18,(0,0,1)),'roble','palo',0,.8);P(caja((0,10.13,ZM+.27),(.16,.13,.16),b=.02),'roble','oscura')
        # tamborete, baos de la cofa y crucetas
        P(caja((0,11.55,ZM+.13),(.30,.13,.64),b=.03),'roble','oscura')
        cofa_chica(P,globals(),ZM,YCO,.92,.092,.27,.165)
        for s in(1,-1):P(barre(curva([(s*.13,9.72,ZM),(s*.165,9.95,ZM),(s*.17,10.2,ZM)],8),redondo(.05,.15,.012),(0,0,1)),'roble','oscura')
        for k in range(4):P(aro(.150+.006*k,.019,26,7).en((0,10.36+.034*k,ZM-.02)),'cabo','alq',soga=.019)
        P(torno(suave([(.034,0),(.062,.012),(.078,.030),(.078,.05),(.050,.075),(.004,.085)],2),20).en((0,16.18,ZM+.27)),'bronce','bronce')
        P(torno(suave([(.10,-.02),(.155,-.01),(.155,.03),(.12,.045)],2),24).en((0,yb-.115,ZM)),'roble','oscura')
        # guía de la driza de la mayor: por aquí pasa el cabo que se iza
        for s in(1,):P(tubo(curva([(s*.15,3.44,ZM-.03),(s*.25,3.45,ZM-.07),(s*.30,3.46,ZM-.09)],7),.014,8),'hierro','hierro');P(aro(.030,.012,20,8).en((s*.34,3.46,ZM-.10),rot(.6,0,.35)),'roble','oscura')
        # bauprés
        q=np.linspace(0,1,10)[:,None];P(tubo(b0*(1-q)+b1*q,np.interp(q[:,0],[0,.35,1],[.15,.148,.072]),20),'roble','palo',0,.8);d=nz(b1-b0);Rb=np.stack([[1.,0,0],d,np.cross([1.,0,0],d)],1)
        P(torno([(.078,-.07),(.090,-.06),(.090,.06),(.078,.07)],18).en(b1-d*.12,Rb),'hierro','hierro')
        yq=lambda z:b0+(b1-b0)*((z-5.9)/8.1)
        for k in range(8):P(aro(.150-.0012*k,.014,24,6).en(yq(8.95+.03*k),Rb),'cabo','alq',soga=.014)   # trincas
        P(aro(.135,.015,24,7).en(yq(13.45),Rb),'hierro','hierro');P(aro(.118,.012,22,7).en(yq(13.75),Rb),'hierro','hierro')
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
            for y in np.arange(3.45,9.5,.38):
                q=A([u+(tope*A([s,1,1])-u)*((y-u[1])/(tope[1]-u[1])) for u in sup]);L=[]
                for i in range(3):
                    for k in(0,.5):L.append(q[i]*(1-k)+q[i+1]*k-A([0,.018 if k else 0,0]))
                L.append(q[3]);P(tubo(L,.0105,6),'cabo','alq',.04,soga=.0105)
                for u in q:P(tubo([u-A([0,.022,0]),u+A([0,.022,0])],.031,7,(0,0,1)),'cabo','alq',soga=.011)
            # arraigadas y burda volante con su cuadernal
            y7=float(yr(-1.2));p=A([s*(media(-1.2,2.)+.06),y7+.03,-1.2]);t=A([s*.05,15.7,ZM+.25]);d=nz(t-p);cabo(P,p+d*.95,t,.013,n=10);motonera(P,p+d*.86,d,.9);motonera(P,p+d*.16,-d,.9)
            for o in(-.022,.022):cabo(P,p+d*.16+A([0,0,o]),p+d*.86+A([0,0,o]),.0085,n=3,col='cabo')
            P(aro(.030,.008,16,6).en(p+d*.03,rot(0,0,PI/2)),'hierro','hierro')
            a=yq(13.75)+A([s*.11,0,0]);b=A([s*(media(7.35,2.4)+.05),2.42,7.35]);d=nz(a-b);cabo(P,b+d*.42,a,.016,n=9);vigota(P,b+d*.33,d,s);vigota(P,b+d*.08,d,s)
            for o in(-.03,0,.03):cabo(P,b+d*.08+A([0,o,0]),b+d*.33+A([0,o,0]),.007,n=2,col='cabo')
            P(caja(b,(.03,.12,.07),b=.008),'hierro','hierro')
        # estays y barbiquejo
        cabo(P,(0,10.42,ZM+.18),(0,float(yr(8.6))+.45,8.62),EST,n=16);cabo(P,(0,13.0,ZM+.35),(0,float(yq(13.45)[1])+.12,13.45),.020,n=16);cabo(P,(0,15.9,ZM+.30),(0,float(yq(13.9)[1])+.08,13.9),.014,n=14)
        for z in(8.62,):vigota(P,(0,float(yr(8.6))+.40,8.68),(0,1.,-.75),1)
        P(aro(.036,.010,18,7).en((0,16.0,ZM+.27)),'hierro','hierro')
        cabo(P,tuple(yq(13.75)-A([0,.12,0])),(0,.62,8.32),.024,n=10);P(caja((0,.62,8.30),(.10,.16,.10),b=.02),'hierro','hierro')
        # marchapiés del bauprés
        for s in(1,-1):
            q=[yq(z)+A([s*.13,-.02-.34*(1-((z-11.0)/2.6)**2)*(1 if abs(z-11)<2.6 else 0),0]) for z in np.linspace(8.95,13.4,13)];P(tubo(q,.011,6),'cabo','alq',soga=.011)
    subida(P,globals(),lambda s:pies(s)[1],lambda s:tope*A([s,1,1]),FLE,FLE[1:17],YCO,ZM,.215,ZO[0]+.36,float(yd(ZO[0]+.36)),media_d)
    with P.grupo('mayor'):
        with P.en(O_):
            q=np.linspace(0,1,12)[:,None];P(tubo(bo0*(1-q)+bo1*q,np.interp(q[:,0],[0,.55,.95,1],[.088,.118,.080,.074]),20),'roble','palo',0,.8);d=nz(bo1-bo0);R=np.stack([[1.,0,0],d,np.cross([1.,0,0],d)],1)
            for k,r in((.985,.080),(.955,.082),(.86,.092),(.40,.117)):P(torno([(r-.004,-.030),(r+.010,-.028),(r+.010,.028),(r-.004,.030)],24).en(bo0+(bo1-bo0)*k,R),'hierro','hierro')
            for s in(1,-1):P(barre(curva([bo0+A([s*.075,0,-.35]),bo0+A([s*.11,0,-.10]),A([s*.215,yb,.0]),A([s*.205,yb,.12]),A([s*.17,yb,.19])],12),redondo(.075,.15,.018),(0,1,0)),'roble','oscura',.03)
            q=[(math.cos(t)*.215,yb+.02,math.sin(t)*.215) for t in np.linspace(.75,PI-.75,9)];P(tubo(q,.013,8),'cabo','alq',soga=.013)
            for t in np.linspace(.85,PI-.85,6):P(torno([(.034*math.sin(w),-.034*math.cos(w)) for w in np.linspace(.05,PI-.05,8)],12).en((math.cos(t)*.215,yb+.02,math.sin(t)*.215)),'roble','claro')
            P(aro(.034,.009,18,7).en(bo1+A([0,.105,.16]),rot(0,0,PI/2)),'hierro','hierro')
            for x in(-.04,.04):P(aro(.030,.008,18,7).en(A([x,yb+.62-.115,-10.35+.0+.0]),rot(0,0,PI/2)),'hierro','hierro')
            for s in(1,-1):cornamusa(P,s*.115,yb+.10,-1.7,rot(0,0,-s*PI/2),.8)
    with P.grupo('pico'):
        with P.en(O_):
            q=np.linspace(0,1,10)[:,None];P(tubo(pk0*(1-q)+pk1*q,np.interp(q[:,0],[0,.5,1],[.078,.096,.054]),18),'roble','palo',0,.8);d=nz(pk1-pk0);R=np.stack([[1.,0,0],d,np.cross([1.,0,0],d)],1)
            for k,r in((.35,.092),(.70,.086),(.985,.056)):P(torno([(r-.004,-.026),(r+.009,-.024),(r+.009,.024),(r-.004,.026)],22).en(pk0+(pk1-pk0)*k,R),'hierro','hierro');P(aro(.028,.008,16,7).en(pk0+(pk1-pk0)*k+R[:,2]*-0+A([0,r+.03,0]),rot(0,0,PI/2)),'hierro','hierro')
            for s in(1,-1):P(barre(curva([pk0+A([s*.065,.16,-.28]),pk0+A([s*.10,.05,-.09]),A([s*.198,9.35,.0]),A([s*.19,9.34,.10]),A([s*.155,9.33,.165])],12),redondo(.065,.12,.016),(0,1,0)),'roble','oscura',.03)
            for t in np.linspace(.85,PI-.85,6):P(torno([(.030*math.sin(w),-.030*math.cos(w)) for w in np.linspace(.05,PI-.05,8)],12).en((math.cos(t)*.20,9.37,math.sin(t)*.20)),'roble','claro')
            P(tubo([(math.cos(t)*.20,9.37,math.sin(t)*.20) for t in np.linspace(.7,PI-.7,9)],.012,8),'cabo','alq',soga=.012);P(aro(.030,.009,18,7).en((0,9.35+.125,-.22),rot(0,0,PI/2)),'hierro','hierro')
    timon(P);ancla(P)
    with P.grupo('moton'):motonera(P,(0,0,0),(0,1,0),1.)
    with P.grupo('garrucho'):P(aro(.226,.0155,30,7),'roble','claro',.05)
hy=float(yr(-8.5))+.26
def timon(P):
    with P.grupo('timon'):
        zt=-8.42;Y=np.r_[np.linspace(-1.95,2.0,12)]
        for k in range(3):   # pala de tres tablones
            a,b=k/3+.002,(k+1)/3-.002;F=[]
            for y in Y:
                w=.75 if y<0 else .75-.42*min(y/1.6,1);z0,z1=-8.20-.05*a-w*a,-8.20-.05*b-w*b;e=.052-.014*k
                F.append([(-e,y,z0),(-e+.006,y,z1),(e-.006,y,z1),(e,y,z0)])
            P(cose(F),'roble' ,'oscura',.06)
        for y in(-1.4,-.4,.6,1.5):
            w=.75 if y<0 else .75-.42*min(y/1.6,1)
            for s in(1,-1):P(caja((s*.060,y,-8.22-w*.36),(.014,.065,w*.78),b=.004),'hierro','hierro');[clavo(P,(s*.066,y,-8.22-w*q),(s,0,0),.013,.006) for q in(.15,.4,.62)]
        P(tubo([[0,1.55,-8.54],[0,1.6,-8.54],[0,hy-.05,-8.54],[0,hy+.17,-8.54]],[.10,.118,.112,.108],18,(0,0,1)),'roble','oscura',.03);P(torno([(.112,-.03),(.126,-.028),(.126,.028),(.112,.03)],22).en((0,hy+.10,-8.54)),'hierro','hierro');P(torno([(.112,-.03),(.126,-.028),(.126,.028),(.112,.03)],22).en((0,hy-.12,-8.54)),'hierro','hierro')
        P(tubo(curva([(0,hy,-8.66),(0,hy+.01,-8.42),(0,hy+.03,-7.82),(0,hy-.12,-6.92),(0,hy-.255,-6.02),(0,hy-.262,-5.965)],24),np.interp(np.linspace(0,1,24),[0,.02,.1,.4,.85,.97,1],[.07,.098,.095,.080,.056,.062,.040]),16),'roble','palo',.02,.8)
        q=[]
        for k in range(12*16):t=k/12*2*PI;z=-6.34+.36*k/(12*16);q.append((math.cos(t)*.063,hy-.255+.055*0+ (-.262+.255)*0+math.sin(t)*.063+(-6.34+.36*k/192+6.02)*-.142,z))
        P(tubo(A(q),.0105,6),'cabo','cabo',soga=.0105)
def ancla(P):
    CA=A([2.02,1.75,6.42])
    with P.grupo('ancla'):
        with P.en(CA):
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
            a=A([s*1.60,float(yr(6.6))-.14,6.56]);b=A([s*2.10,float(yr(6.6))+.30,6.67]);d=nz(b-a);P(barre([a,a+(b-a)*.5,b],redondo(.115,.125,.018),(0,1,0)),'roble','oscura',.03)
            R=np.stack([np.cross(d,[0,0,1.]),d,[0,0,1.]],1);P(caja(b+d*.016,(.165,.17,.030) if False else (.026,.135,.135),rot(0,-.21*s,s*.72),.008),'pintada','ocre')
            P(barre(curva([(s*1.80,1.98,6.60),(s*1.93,2.44,6.63),(s*2.01,2.90,6.65)],8),redondo(.10,.12,.014),(0,0,1)),'roble','oscura')
def despedaza(P):pass
