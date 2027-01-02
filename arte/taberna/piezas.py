"""Lo que se usa al beber en la taberna: el jarro de estaño, lo que lleva dentro y la bandeja. Se ejecuta con el taller de 03_Arte/Pueblo costero a mano:
python3 piezas.py <carpeta del taller> <salida.glb>"""
import sys,os;sys.path.insert(0,sys.argv[1]);os.chdir(sys.argv[1])
from enseres import *
T=Taller(7)
def jarro(T,h=.13):
    """el mismo perfil que el jarro del pueblo (la mano está medida sobre él), con más vueltas, dos cordones y un asa de sección plana"""
    pf=[(.044,0),(.0485,.003),(.0485,.008),(.0435,.013),(.0420,.020),(.0415,h*.30),(.0428,h*.315),(.0428,h*.345),(.0410,h*.36),(.0385,h*.70),(.0397,h*.715),(.0397,h*.745),(.0378,h*.76),(.0370,h-.012),(.0385,h-.004),(.0385,h)]
    g=.0028;i=[(r-g,y) for r,y in((.0385,h),(.0378,h-.006),(.0372,h*.76),(.0395,h*.36),(.0415,.022),(.038,.014))];T.pon(torno(A(pf+i+[(.001,.013)]),44),'estano')
    C=curva([A(p,float) for p in((-.0365,h*.90,0),(-.052,h*.985,0),(-.0800,h*.86,0),(-.0860,h*.55,0),(-.074,h*.22,0),(-.0400,h*.13,0))],22);S=[]
    for k,p in enumerate(C):
        t=nz(A([C[min(k+1,len(C)-1)]-C[max(k-1,0)]]))[0];n=np.cross(t,[0,0,1.]);f=k/(len(C)-1);a,b=.0032+.0012*(1-f),.0080-.0022*f
        S.append([p+n*a*math.cos(q)+A([0,0,1.])*b*math.sin(q) for q in np.arange(10)*2*PI/10])
    T.pon(cose(S),'estano',.95)
    T.pon(torno([(.0035,0),(.0060,.0015),(.0055,.006),(.002,.0085)],10).en((-.052,h*.955,0),rot(0,0,.35)),'estano',1.05)
def bandeja(T,R=.205):
    """madera torneada de una pieza, con labio; por debajo, rebaje y pie para meter los dedos"""
    T.pon(torno([(R*.70,0),(R*.74,.002),(R*.75,.007),(R*.93,.011),(R*.985,.020),(R,.030),(R*.995,.034),(R*.975,.0345),(R*.960,.030),(R*.940,.0205),(R*.915,.0175),(R*.5,.0168),(R*.02,.0165)],64),'tabla',.92,.03)
with T.grupo('jarro'):jarro(T)
with T.grupo('liquido'):T.pon(torno([(.001,-.0015),(.0362,-.0015),(.0362,0),(.001,.0004)],36),'liso',1.,0.)
with T.grupo('bandeja'):bandeja(T)
print('abiertas',T.malas);saca(T,sys.argv[2],.25,suelo=False)
