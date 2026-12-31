# un ciclo entero de lado: ciclo.py quien clase|- salida
import sys;sys.path.insert(0,'.')
from car import *
q,k,sal=int(sys.argv[1]),sys.argv[2],sys.argv[3]
with sync_playwright() as p:
    c=C(p,360,480);c.viste(q);c.g.evaluate("k=>{lleva(k,30);K.tec.add('KeyW');0}",None if k=='-' else int(k));c.pasa(40);I=[]
    for v in(((3.4,1.0,0),(0,.92,.05)),((0,1.1,3.6),(0,.92,.05))):
        c.ve(*v,36);[(c.pasa(2,.88/8/3),I.append(c.tira(.88/8/3))) for i in range(8)]
    o=Image.new('RGB',(360*8,960));[o.paste(im,(i%8*360,i//8*480)) for i,im in enumerate(I)];o.resize((1920,640)).save(sal,quality=92);print(c.g.errores[:3]);c.b.close()
