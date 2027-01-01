# Las ventanas y chimeneas de un edificio, para la luz que entra (rec/pueblo_vanos.json): ejecuta su generador sin dibujar nada. python3 vanos.py <clave>, con los .py del ZIP de generadores del pueblo en /tmp/gen -> /tmp/van_<clave>.json
import sys,json,os;K=sys.argv[1];sys.path.insert(0,'/tmp/gen');os.chdir('/tmp/gen')
import atexit,taller,obra,enseres,edificio as ed
V=[];H=[]
def fin():
    if V or H:json.dump(dict(v=V,h=H),open(f'/tmp/van_{K}.json','w'))
f=lambda x:round(float(x),3)
def ventana(x,z,ry,w,h,y,mat='verde',vuelo=.24):V.append([f(x),f(z),f(ry),f(w),f(h),f(y)])
def chimenea(x,z,y0,y1,w=.86,d=.52,cho=()):H.append([f(x),f(y1+.48),f(z)])
g0=ed.exterior;ed.ventana=ventana;ed.chimenea=chimenea
taller.Taller.pon=lambda *a,**k:None
def para(*a,**k):fin();os._exit(0)
for n in('acaba','guarda','termina','cierra'):
    if hasattr(ed,n):setattr(ed,n,para)
atexit.register(fin)
S=K+'.py'
if not os.path.exists(S):S={'g':'g_casas.py','h':'h_casas.py','c':'c_casas.py','k':'k_casas.py'}[K[0]]
sys.argv=[S,K]
try:exec(compile(open(S).read(),S,'exec'),{'__name__':'__main__','__file__':S})
except SystemExit:pass
