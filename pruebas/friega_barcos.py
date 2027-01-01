# los cinco barcos: python3 pruebas/friega_barcos.py f1 [movil] [calidad]  ->  capt/fb_<barco>_*.png. Un robot friega un trozo de cada suelo y se saca una foto de cada zona
import sys
s=open('pruebas/friega.py').read();bar=sys.argv.pop(1)
s=s.replace("Fregar el cuter.html?","Fregar el barco.html?barco="+bar+"&").replace("/home/claude/bh/","/home/claude/bh/").replace("capt/fr_{tag}","capt/fb_"+bar+"{tag}").replace("exec(open('pruebas/friega_pasos.py').read())","exec(open('/tmp/pasosb.py').read())")
s=s.replace("K.friega().s[K.pos.nivel].z_","(K.friega().s[K.pos.nivel]?.z_||[])").replace("q=>[q.nombre,q.capa,...q.h.map(h=>+(h/q.n).toFixed(2))]","q=>q.capa+':'+(q.h[Math.min(q.capa,2)-1]/q.n).toFixed(2)")
exec(s)
