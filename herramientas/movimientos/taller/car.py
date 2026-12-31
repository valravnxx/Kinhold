import sys,os,io,json;R=os.environ.get('RAIZ','/home/claude/an/carga');sys.path.insert(0,R+'/pruebas');os.chdir(R)
from foto import abre
from playwright.sync_api import sync_playwright
from PIL import Image
AS=[[2,1,0,3,0,3,0,0,0,0,0,0,35,100,100,100,0,100,100,100,5,0,0,0,0,0,0,0,0,0],[6,1,0,3,0,3,0,0,0,0,0,1,23,100,100,100,0,100,100,100,0,3,0,0,0,0,0,0,0,0],[1,1,0,3,0,3,0,0,0,0,0,0,17,185,55,50,55,90,70,100,1,1,0,0,0,0,0,0,0,0],[7,1,0,3,0,3,0,0,0,0,0,1,2,30,50,30,0,60,110,100,0,2,0,0,0,0,0,0,0,0],[1,1,0,3,0,3,0,0,0,0,0,0,45,170,190,130,25,180,100,100,6,5,0,0,0,0,0,0,0,0]]
class C:
    def __init__(s,p,w,h,cal='media'):
        s.b,s.g=abre(p,w,h,'entra&calidad='+cal);g=s.g;g.wait_for_timeout(400);s.t=500.;s.pasa(5)
        g.evaluate("""()=>{document.head.insertAdjacentHTML('beforeend','<style>.ui,#pluz,#dice,#marca,#nodo,#barra,#vueltas,#faena,#velo{visibility:hidden!important}</style>');
          const M=K.red.mundo,j=[...M.gente.values()].find(q=>q.id===K.co.yo)||[...M.gente.values()][0];window.J=j;window.MU=M;
          let n=M.naveDe(j);if(!n){const T=M.tablon.l[0][0],q=M.cerca;M.cerca=()=>true;Object.assign(j,{marco:'p0',nivel:'cubierta'});M.m_toma(j,{id:T.id});M.cerca=q;n=[...M.naves.values()].at(-1)}window.N=n;n.b.x=-5600;n.b.z=-7250;n.fase='mar';M.cambio(n);
          Object.defineProperty(K.yoV,'siempreCerca',{get:()=>true,set(){}});
          window.lleva=(k,z=14)=>{Object.assign(j,{marco:'p0',x:0,z,nivel:'cubierta',nave:n.id});if(k===null){j.carga=j.pz=null}else{const L=n.encargo?.l||(n.encargo={n:4,de:0,a:1,muelle:0,bodega:0,entregados:0,ya:'',cl:'0123',l:{muelle:[],bodega:[],entregados:[]}}).l;n.encargo.p='bcsf';M.cambio(n);j.carga=n.id;j.pz=k}j.toca=true;K.al({tipo:'sitio',marco:'p0',x:0,z,nivel:'cubierta'})};window.INFO=()=>[K.cargado,JSON.stringify(n.encargo).slice(0,200)]}""")
    def pasa(s,n=1,d=.05,m=1):
        for _ in range(n):s.t+=d;s.g.evaluate('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[d,s.t,m])
    def viste(s,i):s.g.evaluate('a=>{K.yoV.viste(a);0}',AS[i]);s.pasa(3)
    def foto(s,a,o,fov=34):
        s.g.evaluate("([a,o,f])=>{window.CAM=(P,O,up)=>{K.cam.fov=f;K.cam.updateProjectionMatrix();const m=K.yoV.grupo;m.updateMatrixWorld(true);P.set(...a);m.localToWorld(P);O.set(...o);m.localToWorld(O);up.set(0,1,0)};K.E.U.uM.value=0;0}",[a,o,fov]);s.pasa(1,.0001,0);return Image.open(io.BytesIO(s.g.screenshot(type='jpeg',quality=93))).convert('RGB')
    def ve(s,a,o,fov=34):s.g.evaluate("([a,o,f])=>{window.CAM=(P,O,up)=>{K.cam.fov=f;K.cam.updateProjectionMatrix();const m=K.yoV.grupo;m.updateMatrixWorld(true);P.set(...a);m.localToWorld(P);O.set(...o);m.localToWorld(O);up.set(0,1,0)};K.E.U.uM.value=0;0}",[a,o,fov])
    def tira(s,d):s.pasa(1,d,0);return Image.open(io.BytesIO(s.g.screenshot(type='jpeg',quality=93))).convert('RGB')
VI=dict(lado=((3.1,1.2,.1),(0,.88,.1)),tres=((1.9,1.35,2.3),(0,.88,.15)),fre=((0,1.2,3.1),(0,.9,.1)),man=((1.0,1.0,1.1),(0,.95,.3)),baj=((.75,.35,1.15),(0,.85,.3)),alt=((.5,1.9,1.1),(0,.95,.25)))
