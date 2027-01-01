"""Mete en rec/movimientos.json los movimientos hechos (pr/clip_*.json). Los lentos, a 15 por segundo: pesan la mitad y no se nota. python3 mete.py nombre…"""
import json,sys,os
p=os.environ.get('MOV','/home/claude/an/her/rec/movimientos.json');M=json.load(open(p));DE=os.environ.get('CLIPS','/home/claude/an/pr')
for n in sys.argv[1:]:
    c=json.load(open(f'{DE}/clip_{n}.json'));T=len(c['t']);I=list(range(0,T,1 if n=='derriba_c' else 2))
    if I[-1]!=T-1:I.append(T-1)
    M[n]=dict(dur=round(c['dur'],5),t=[round(c['t'][i],4) for i in I],q={h:[round(x,4) for i in I for x in v[i*4:i*4+4]] for h,v in c['q'].items()},p=[round(x,3) for i in I for x in c['p'][i*3:i*3+3]],**{k:c[k] for k in('bucle','velocidad') if k in c})
json.dump(M,open(p,'w'),separators=(',',':'))
