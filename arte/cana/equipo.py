"""Lo que se lleva encima y se usa con las manos: el catalejo, abierto y cerrado en su funda, y la caña desarmada en tres tramos atados. Taller y materiales de la balandra.
python3 equipo.py -> ../../rec/equipo.glb. Tiene que decir «abiertas 0».
El catalejo, de hacia 1700: tubo de cartón forrado de cuero, tres tiros forrados de pergamino verde y casquillos de cuerno (como los de Semitecolo, Howe y Olivio). Cerrado, 31 cm; abierto, 85."""
import sys;sys.path[:0]=['../balandra','../cuter2','../pesca']
from sal import *
CUERNO='#3b2a1c';CUERNO2='#6a4c2c';CUERO='#5a2f1c';VERDE='#3f5a3a';ORO='#b08a45'
def tubo_z(P,z0,z1,r,mat,col,e=.3):P(torno([(.0005,z0),(r-.0016,z0),(r,z0+.0016),(r,z1-.0016),(r-.0016,z1),(.0005,z1)],22).en((0,0,0),rot(PI/2,0,0)),mat,col,.04,e=e)
def casq(P,z,r,w=.009,c=CUERNO):P(torno(suave([(.0005,z-w/2),(r+.0006,z-w/2),(r+.0026,z-w*.34),(r+.0030,z),(r+.0024,z+w*.34),(r+.0006,z+w/2),(.0005,z+w/2)],2),22).en((0,0,0),rot(PI/2,0,0)),'liso',c,.05,e=.35)
def dorados(P,z0,z1,r):
    # el filete dorado que llevan el cuero y el pergamino junto a los casquillos
    for z in(z0,z1):
        for d in(-.0022,.0022):P(aro(r+.0001,.0006,22,4).en((0,0,z+d),rot(PI/2,0,0)),'liso',ORO,.03,e=.1)
def cuerpo(P,z0,abierto):
    """el tubo gordo, con su objetivo en la boca de +z"""
    L=.235;r=.0255;tubo_z(P,z0,z0+L,r,'liso',CUERO,.45);casq(P,z0+.004,r,.012);casq(P,z0+L-.004,r,.012);dorados(P,z0+.018,z0+L-.018,r)
    for z in(z0+.085,z0+.150):dorados(P,z,z,r)
    P(torno(suave([(.0165,z0+L-.004),(r-.001,z0+L-.002),(r+.0022,z0+L+.004),(r+.0030,z0+L+.014),(r+.0016,z0+L+.020),(.0195,z0+L+.020),(.0175,z0+L+.010)],2)+[(.0165,z0+L-.004)],22).en((0,0,0),rot(PI/2,0,0)),'liso',CUERNO2,.05,e=.3)
    P(torno([(.0005,z0+L+.002),(.0185,z0+L+.003),(.0185,z0+L+.006),(.0005,z0+L+.008)],18).en((0,0,0),rot(PI/2,0,0)),'liso','#22313a' if abierto else CUERNO,.01,e=.02)
def ocular(P,z,r):
    P(torno(suave([(.0005,z+.014),(r,z+.014),(r+.0024,z+.010),(r+.0030,z+.002),(r+.0012,z-.005),(r-.006,z-.0055),(.0055,z-.002),(.0005,z-.0015)],2),20).en((0,0,0),rot(PI/2,0,0)),'liso',CUERNO,.05,e=.3)
def catalejo(P):
    """abierto. El ojo, en el origen; mira a +z"""
    R=(.0150,.0180,.0212);Z=[0,.195,.385,.580];ocular(P,0,R[0])
    for k in range(3):
        tubo_z(P,Z[k]+.008,Z[k+1]+.012,R[k],'liso',VERDE,.25);dorados(P,Z[k]+.030,Z[k+1]-.016,R[k])
        if k:casq(P,Z[k]+.004,R[k],.011)
    cuerpo(P,Z[3],True)
def catalejo_p(P):
    """plegado, para llevarlo en la mano. El ocular, en el origen; la boca, a +z"""
    ocular(P,0,.0150)
    for z,r in((.018,.0180),(.028,.0212)):casq(P,z,r,.010)
    tubo_z(P,.010,.040,.0150,'liso',VERDE,.25);cuerpo(P,.036,True)
def catalejo_c(P):
    """cerrado y en su funda de cuero, colgando del cinto: la tapa en el origen, y cuelga hacia -y"""
    r=.0345;L=.300;P(torno(suave([(.0005,-L-.006),(r*.72,-L-.004),(r*.97,-L+.006),(r,-L+.03),(r*1.02,-.085),(r*1.01,-.030),(r*.5,-.029),(.0005,-.029)],2),40),'liso',CUERO,.08,e=.6)
    P(torno(suave([(.0005,-.060),(r*1.03,-.060),(r*1.12,-.056),(r*1.13,-.020),(r*1.05,-.004),(r*.7,.004),(.0005,.006)],2),40),'liso','#4a2516',.07,e=.5)
    for y in(-.050,-.275):P(aro(r*(1.13 if y>-.1 else 1.0),.0015,24,5).en((0,y,0)),'liso','#b9945a',.05,soga=.0016)
    P(barre([[0,-.075,r*1.0],[0,-.050,r*1.14],[0,-.020,r*1.16],[0,-.002,r*1.06]],redondo(.016,.0032,.001),(1,0,0)),'liso','#3d1e12',.05);P(torno(suave([(.0005,0),(.0062,.0006),(.0066,.0024),(.0035,.0044),(.0005,.0048)],2),16).en((0,-.066,r*1.055),rot(PI/2,0,0)),'bronce' if 0 else 'liso',ORO,.03,e=.1)
    # las dos presillas por donde pasa el cinto
    for s in(1,-1):P(barre(np.c_[[[s*.017]]*13,np.array([[float(np.interp(q,range(7),v)) for v in((-.056,-.050,-.034,-.014,.002,.006,-.004),(-1.03*r,-1.24*r,-1.38*r,-1.38*r,-1.25*r,-1.06*r,-.92*r))] for q in np.linspace(0,6,13)])].tolist(),redondo(.014,.0030,.001),(1,0,0)),'liso','#3d1e12',.05)
def cana_atada(P):
    """desarmada: la caña gorda en dos y la puntera, juntas y atadas en tres sitios. De pie, el centro en el origen"""
    r=np.random.default_rng(8);H=1.72;Q=((-.0165,0,.0172,.0150,'#a98a4b'),(.0150,.004,.0150,.0120,'#b3934f'),(-.001,.0245,.0068,.0030,'#7d5c33'))
    for n,(x,z,a,b,c) in enumerate(Q):
        if n<2:
            Y=[-H/2+.02*n];p_=.155
            while Y[-1]<H/2-.05*n-.20:Y.append(Y[-1]+p_);p_=min(.26,p_*1.07)
            Y.append(H/2-.05*n)
            for k,(u,v) in enumerate(zip(Y,Y[1:])):
                p=[];R=[]
                for t in(0,.05,.5,.95,.975,1):
                    y=u+(v-u)*t;f=(y+H/2)/H;q=a+(b-a)*f;p.append([x+.002*math.sin(y*5+n),y,z]);R.append(q*(1.06 if t<.04 else .985 if t<.07 else 1. if t<.95 else 1.09 if t<.99 else 1.04))
                P(tubo(p,R,9,(0,0,1)),'liso',(c,'#9d8246','#ab8a45')[k%3],.07,e=.45);P(aro(R[-1]*.97,.0012,10,4).en((p[-1][0],v-.006,z)),'liso','#6d5730',.05)
        else:P(tubo([[x+.004*math.sin(y*3),y,z] for y in np.linspace(-H/2+.06,H/2+.16,22)],np.linspace(a,b,22),10,(0,0,1)),'liso',c,.05,e=.5)
    for c in(-.55,.02,.58):
        for k in range(5):
            an=np.linspace(0,2*PI,19)[:-1];o=[]
            for g in an:
                # el cordel abraza las tres varas
                d=np.array([math.cos(g),math.sin(g)]);o.append(max(d@np.array([x,z])+a for x,z,a,_,_ in Q))
            pts=[[0,0,0]]*len(an);h=np.array(o);dh=(np.roll(h,-1)-np.roll(h,1))/(2*(an[1]-an[0]));pts=[[math.cos(g)*h[i]-math.sin(g)*dh[i],c+k*.0040+.0006*math.sin(g*2+k),math.sin(g)*h[i]+math.cos(g)*dh[i]] for i,g in enumerate(an)]
            P(tubo(pts+[pts[0]],[.0021]*(len(pts)+1),4,(0,1,0)),'cabo','#8b7a58',.06,soga=.0021) if 1 else None
    # el hilo, devanado en una tablilla
    P(caja((-.0165,-.30,-.0195),(.030,.115,.008),None,.0025),'roble','#8d6a42')
    for k in range(13):P(aro(.0170,.0016,24,6).en((-.0165,-.335+k*.0058,-.0195),None,(1,1,.55)) if 0 else caja((-.0165,-.335+k*.0058,-.0195),(.0345,.0048,.0125),None,.0020),'cabo','#d8cfb4',.06)
if __name__=='__main__':
    P=Barco(1711)
    for f in(catalejo,catalejo_p,catalejo_c,cana_atada):
        with P.grupo(f.__name__):f(P)
    if len(sys.argv)>1:
        import ver
        ver.monta(P);import bpy
        for k,(n,ojo,ob,le) in enumerate((('catalejo',(.75,.35,.1),(0,0,.42),45),('catalejo',(.16,.10,-.16),(0,0,.04),40),('catalejo_c',(.28,.10,.42),(0,-.14,0),50),('catalejo_c',(-.25,.16,-.32),(0,-.06,0),40),('cana_atada',(.5,.35,.6),(0,.0,0),40),('cana_atada',(.9,.3,2.4),(0,.0,0),45))):
            for o in bpy.context.scene.objects:
                if o.type=='MESH':o.hide_render=o.name.split('.')[0]!=n
            ver.foto(f'/tmp/f/q{k}.png',ojo,ob,le,640,480)
    else:
        saca_barco(P,'equipo_b.glb',{},.25,())
        import subprocess,os;subprocess.run([os.environ.get('GLTFPACK','gltfpack'),'-i','equipo_b.glb','-o','../../rec/equipo.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True)
