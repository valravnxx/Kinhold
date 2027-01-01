"""El sable de abordaje: hoja ancha y algo curva con su vaceo y contrafilo, guarda de dos conchas de hierro batido, guardamano de fleje, puño de madera con alambre y pomo.
Origen en el centro del puño; y, hacia la punta; z, el lado del filo; x, el grueso. Metros. python3 sable.py -> ../../rec/sable.glb"""
import sys,subprocess;sys.path.insert(0,'../cuter2')
from base import *
lee=lambda x,p:np.interp(x,[q[0] for q in p],[q[1] for q in p])
def hoja(P,y0=.066,L=.615):
    S=[];N=56;ts=np.r_[np.linspace(0,.80,34),np.linspace(.80,1,24)[1:]]
    for t in ts:
        y=y0+L*t;w=lee(t,[(0,.0350),(.10,.0335),(.55,.0320),(.80,.0325),(1,.031)]);g=lee(t,[(0,.0062),(.5,.0046),(.85,.0032),(1,.0020)]);cz=-.052*t**2.1
        # la punta: el filo sube en curva y el contrafilo baja menos
        u=max(0,(t-.80)/.20);zf=cz+w*(.60-1.02*(1-math.sqrt(max(0,1-u**2.3)))*.86);zl=cz-w*(.40-.10*u**2);u<1 or 0
        if zf<zl+.0016:zf=zl+.0016
        A_=zf-zl;va=lee(t,[(0,0),(.03,.0),(.07,1),(.62,1),(.72,0),(1,0)])*.30;h=g/2;cf=lee(t,[(0,0),(.74,0),(.84,1),(1,1)])
        # medio perfil del lomo al filo: (parte del ancho, parte del grueso)
        m=[(0,.92*(1-.80*cf)),(.035,1*(1-.55*cf)),(.10,1-.18*cf),(.15,1-.25*va),(.21,1-1.05*va),(.29,1-1.25*va),(.37,1-1.05*va),(.43,1-.25*va),(.48,.99),(.62,.84),(.80,.52),(.94,.20),(1,.05)]
        S.append([(h*b,y+(.0),zl+A_*a) for a,b in m]+[(-h*b,y,zl+A_*a) for a,b in m[::-1]])
    P(cose(S),'hierro','#c9ccce',.0,1.5)
def conchas(P,y=.062):
    """dos conchas en una sola plancha: rejilla redonda con lóbulos, abombada hacia la punta, el borde vuelto y las estrías batidas"""
    nr,na=8,60;G=[];e=.0024
    def r(a):   # a=0 hacia el filo
        s=abs(math.sin(a));return .034+.031*s**1.5+(.010 if math.cos(a)>0 else .001)*abs(math.cos(a))**2+.0011*math.cos(18*a)*s
    def alto(q,a):return -.0165*q**2.2*(.55+.45*abs(math.sin(a)))+.0011*math.cos(18*a)*abs(math.sin(a))*q**1.5*(q<.96)
    top=[];bot=[]
    for i in range(nr):
        q=.10+.90*i/(nr-1);f1=[];f2=[]
        for k in range(na):
            a=-2*PI*k/na;R=r(a)*q;x,z=R*math.sin(a),R*math.cos(a)+.004;h=y+alto(q,a);f1.append((x,h+e/2,z));f2.append((x,h-e/2,z))
        top.append(f1);bot.append(f2)
    bo=[]   # borde vuelto, redondo
    for j in range(1,6):
        t=PI*j/6;bo.append([(r(-2*PI*k/na)*math.sin(-2*PI*k/na)*(1+.024*math.sin(t)),y+alto(1,-2*PI*k/na)+e*.95*math.cos(t),r(-2*PI*k/na)*math.cos(-2*PI*k/na)*(1+.024*math.sin(t))+.004) for k in range(na)])
    P(cose(top+bo+bot[::-1]),'hierro','#84878b',.0,.8)
    P(caja((0,y+.0035,-.0035),(.017,.008,.041),None,.002,2,2),'hierro','#8b8e92',.0)                       # recazo
    for s in(-1,1):P(torno([(.001,0),(.0042,.0004),(.0038,.0022),(.001,.0030)],12).en((s*.030,y+.0007-.0035,.004)),'hierro','#9a9da0',.0)
def guardamano(P):
    """fleje de hierro que baja de la guarda al pomo por delante de los nudillos, más ancho en medio; detrás, un gavilán corto en voluta"""
    q=curva([(0,.0575,.036),(0,.052,.056),(0,.030,.0665),(0,0,.0685),(0,-.034,.064),(0,-.060,.046),(0,-.0725,.022),(0,-.0745,.006)],46);n=len(q);X=A([1.,0,0]);T=nz(np.gradient(q,axis=0));S=[]
    for i in range(n):
        t=i/(n-1);w=lee(t,[(0,.0085),(.12,.0075),(.45,.0125),(.85,.0070),(1,.0075)]);B_=nz(np.cross(X,T[i]));pf=[(1,.35),(.82,.95),(.4,1.25),(0,1.32),(-.4,1.25),(-.82,.95),(-1,.35),(-1,-.35),(-.8,-.8),(0,-.85),(.8,-.8),(1,-.35)];S.append([q[i]+X*w*a+B_*.00155*b for a,b in pf])
    P(cose(S),'hierro','#84878b',.0)
    g=curva([(0,.0595,-.022),(0,.0575,-.040),(0,.0610,-.056),(0,.0705,-.062),(0,.0765,-.0555),(0,.0730,-.0495)],30);P(tubo(g,np.linspace(.0052,.0030,30),12),'hierro','#84878b',.0);P(torno([(.0002,-.0052),(.0037,-.0037),(.0052,0),(.0037,.0037),(.0002,.0052)],14).en(g[-1]),'hierro','#84878b',.0)
def puno(P,y0=-.066,y1=.054):
    """madera forrada: óvalo que engorda en medio, con el canal en espiral y dos alambres de latón dentro"""
    N=88;M=20;S=[];VU=8.5
    for i in range(N):
        t=i/(N-1);y=y0+(y1-y0)*t;b=lee(t,[(0,.0128),(.10,.0138),(.45,.0160),(.80,.0143),(1,.0132)]);f=[]
        for k in range(M):
            a=-2*PI*k/M;fa=((a/(2*PI)-t*VU)%1.)-.5;ca=math.exp(-(fa/.13)**2);R=b*(1-.085*ca+.02*math.cos(2*PI*fa));f.append((R*.80*math.cos(a),y,R*1.02*math.sin(a)-.0055*math.sin(PI*(t-.1))*.4))
        S.append(f)
    P(cose(S),'roble','#4b2c1c',.0,.6)
    for d in(-.0011,.0011):
        q=[];n=170
        for i in range(n):
            t=.01+.98*i/(n-1);y=y0+(y1-y0)*t;b=lee(t,[(0,.0128),(.10,.0138),(.45,.0160),(.80,.0143),(1,.0132)]);a=2*PI*((t*VU)+.5)-0;R=b*.93+.0004;q.append((R*.80*math.cos(a),y+d,R*1.02*math.sin(a)-.0055*math.sin(PI*(t-.1))*.4))
        P(tubo(q,.0010,5),'bronce','#c79a4a',.0)
    for y,r in((y1+.001,.0150),(y0-.001,.0146)):P(torno(suave([(.002,-.0045),(r*.96,-.0045),(r,-.003),(r,.003),(r*.96,.0045),(.002,.0045)],2),28).en((0,y,0),None,(.86,1,1.04)),'hierro','#8b8e92',.0)
def pomo(P,y=-.0665):
    P(torno(suave([(.002,.002),(.0140,.000),(.0165,-.005),(.0182,-.0105),(.0165,-.0165),(.0105,-.0205),(.0058,-.0220),(.0052,-.0245),(.0040,-.0265),(.0003,-.0272)],3),30).en((0,y,0),None,(.86,1,1.05)),'hierro','#84878b',.0)
if __name__=='__main__':
    P=Barco(1710)
    with P.grupo('sable'):hoja(P);conchas(P);guardamano(P);puno(P);pomo(P)
    print('abiertas:',P.malas);saca_barco(P,'/tmp/sable.glb',{},.12,(),32);subprocess.run([sys.argv[1] if len(sys.argv)>1 else 'gltfpack','-i','/tmp/sable.glb','-o','../../rec/sable.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True)
