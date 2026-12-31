"""Mete en rec/movimientos.json los movimientos de nadar sacados con biblioteca/nada.py. python3 herramientas/movimientos/mete_nado.py <carpeta con clip_*.json>"""
import json,sys
d=json.load(open('rec/movimientos.json'))
for nom,f,paso in(('nadar','nadar',2),('bracear','bracear2',2),('flotar','flotar',3)):   # una de cada dos o tres claves: sobra para lo lento que va
    c=json.load(open(f'{sys.argv[1]}/clip_{f}.json'));n=len(c['t']);ix=list(range(0,n-1,paso))+[n-1]
    d[nom]=dict(dur=c['dur'],bucle=1,t=[c['t'][i] for i in ix],q={h:[v for i in ix for v in q[i*4:i*4+4]] for h,q in c['q'].items()},p=[v for i in ix for v in c['p'][i*3:i*3+3]])
json.dump(d,open('rec/movimientos.json','w'),separators=(',',':'))
