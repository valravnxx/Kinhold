# Los cuerpos, vestidos y trabajando. python3 pruebas/cuerpos.py [vestidor tipos faenas] [movil] -> capt/c_*.jpg
import sys,time;sys.path.insert(0,'pruebas')
from foto import abre
from vestidor import espera,viste
from playwright.sync_api import sync_playwright
from PIL import Image
import io
mo='movil' in sys.argv;W,H=(390,844) if mo else (1100,760);n='m' if mo else 'p'
def junta(L,f,h=560,rec=None):
    I=[Image.open(io.BytesIO(x)) for x in L];I=[i.crop(rec(i)) if rec else i for i in I];I=[i.resize((int(i.width*h/i.height),h)) for i in I];S=Image.new('RGB',(sum(i.width for i in I),h));x=0
    for i in I:S.paste(i,(x,0));x+=i.width
    S.save(f,quality=88)
if __name__=='__main__':
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&calidad=media',mo);g.wait_for_timeout(300);espera(g,4);print('figura',g.evaluate('K.figura'));g.evaluate('K.vest.abre();0');foto=lambda:g.screenshot(type='jpeg',quality=90)
        P=[2,3,6,5,4,8,7];SO=[int(q) for q in sys.argv if q.isdigit()] or range(7)
        for s in (0,1):
            L=[]
            for t in SO:
                a=[P[t],t,1,1+t%2,t%4,1+(t//2)%2,t%3,1,t%4,0,0];c=g.evaluate('([a,s,t])=>K.conCuerpo(a,s,t)',[a,s,t]);t0=time.time();viste(g,c);d=time.time()-t0;espera(g,14);print(s,t,round(d,2),g.evaluate('K.yoV.altura'),g.evaluate('K.ms'));L.append(foto())
            junta(L,f'capt/c_{n}_tipos{s}.jpg',rec=(lambda i:(0,0,i.width,int(i.height*.62))) if mo else (lambda i:(100,0,560,760)))
        open(f'capt/c_{n}_panel.jpg','wb').write(L[-1]);print('errores',g.errores);b.close()
