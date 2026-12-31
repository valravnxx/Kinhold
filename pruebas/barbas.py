# Las barbas y los tonos de piel, de cerca, dentro del juego. python3 pruebas/barbas.py [movil] -> capt/b_*.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from vestidor import espera,viste
from cuerpos import junta
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1100,760);n='m' if mo else 'p'
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media'),mo);g.wait_for_timeout(300);espera(g,4);g.evaluate('K.vest.abre();0');foto=lambda:g.screenshot(type='jpeg',quality=90)
    boton=lambda h:g.evaluate("h=>{[...document.querySelectorAll('#vhuecos button')].find(b=>b.textContent===h).click()}",h);rec=(lambda i:(40,120,350,520)) if mo else (lambda i:(120,60,640,700))
    N=['','','bigote','perilla','patillas','corta','cerrada','larga','trenzas'];L=[];boton('Barba')
    for k in (() if "soloellas" in sys.argv else range(9) if "soloellos" not in sys.argv else (3,8)):
        a=g.evaluate('([a,s,t,b,c])=>K.conCuerpo(a,s,t,b,c)',[[[2,0,1,2,0,1,0,1,0,0,0],[6,2,1,2,0,1,0,1,0,0,0],[3,1,0,1,1,1,0,1,0,0,0],[8,6,1,2,2,1,0,1,0,0,0],[1,5,0,1,3,1,0,1,0,0,0]][k%5],0,[0,1,3,4,5,6,0,2,3][k],k,[0,3,5,8,2][k%5]]);viste(g,a)
        if N[k]:g.wait_for_function('n=>K.yoV.barba===n',arg=N[k],timeout=60000)
        espera(g,50);L.append(foto())
    if L:junta(L,f'capt/b_{n}_barbas.jpg',rec=rec,h=420);open(f'capt/b_{n}_panel.jpg','wb').write(L[-1])
    boton('Piel')
    for s in(1,) if "soloellas" in sys.argv else (0,1) if "soloellos" not in sys.argv else (0,):
        L=[]
        for k in range(11):viste(g,g.evaluate('([a,s,t,b,c])=>K.conCuerpo(a,s,t,b,c)',[[4 if s else 2,k%8,1,1,k%4,1,0,0,0,0,0],s,k%7,[1,0,5][k%3] if not s else 0,k]));espera(g,50 if k==0 else 14);L.append(foto())
        junta(L,f'capt/b_{n}_piel{s}.jpg',rec=(lambda i:(60,60,330,560)) if mo else (lambda i:(180,40,580,740)),h=420)
    print('errores',g.errores[:4]);b.close()
