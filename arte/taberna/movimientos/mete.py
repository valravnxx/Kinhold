import json,sys
M='../../../rec/movimientos.json';d=json.load(open(M))
for n in sys.argv[1:]:
    c=json.load(open(f'pr/clip_{n}.json'));o=d[n];N=len(c['t']);I=list(range(0,N,2));I=I+([N-1] if I[-1]!=N-1 else [])
    o['dur']=round(c['dur'],4);o['t']=[round(c['t'][i],4) for i in I];o['q']={h:[round(x,4) for i in I for x in v[4*i:4*i+4]] for h,v in c['q'].items() if h in o['q']};o['p']=[round(x,3) for i in I for x in c['p'][3*i:3*i+3]]
json.dump(d,open(M,'w'),separators=(',',':'),ensure_ascii=False)
