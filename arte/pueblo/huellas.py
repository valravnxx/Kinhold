# Las sombras del suelo de las casas (huellas), de PNG en base64 dentro del JSON a WebP aparte, que se baja al acercarse a la casa. python3 arte/pueblo/huellas.py
# Se pasa después de empaquetar un pueblo. Lo que ya está hecho no se toca. Dice cuánto cambia como mucho un punto.
import base64,io,json,glob
import numpy as np
from PIL import Image
a=b=0
for f in sorted(glob.glob('rec/pueblo_casas*.json')):
    d=json.load(open(f,encoding='utf-8'));n=0;peor=0;med=0
    for k,c in d['casas'].items():
        for i,h in enumerate(c.get('huellas') or []):
            if not h or not h.startswith('data:'):continue
            B=base64.b64decode(h.split(',')[1]);m=Image.open(io.BytesIO(B));modo=m.mode;s=f'sombra_{k}_{i}';m=m.convert('RGB' if m.mode in('L','1','P','RGB') else 'RGBA');o=io.BytesIO();m.save(o,'WEBP',quality=85,method=6);open(f'rec/pueblo/{s}.webp','wb').write(o.getvalue())
            q=np.abs(np.asarray(Image.open(io.BytesIO(o.getvalue())).convert(m.mode)).astype(int)-np.asarray(m).astype(int));peor=max(peor,int(q.max()));med=max(med,float(q.mean()));a+=len(B);b+=len(o.getvalue());c['huellas'][i]=s;n+=1
    if n:json.dump(d,open(f,'w',encoding='utf-8'),separators=(',',':'),ensure_ascii=False)
    print(f,n,'sombras; un punto cambia como mucho',peor,'de 255; de media',round(med,2),modo if n else '')
print(round(a/1e6,2),'->',round(b/1e6,2),'MB')
