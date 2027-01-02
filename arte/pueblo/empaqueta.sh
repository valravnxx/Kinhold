#!/bin/bash
# Pueblo costero -> rec/. bash arte/pueblo/empaqueta.sh A|D <carpeta con lo sacado de los HTML> <carpeta con node_modules: gltfpack, @gltf-transform/*, meshoptimizer>
set -e; ID=$1; S=$2; N=$3; U=$([ $ID = A ] || echo _$ID); R=$(pwd)/rec; T=/tmp/pueblo_t$U; mkdir -p $T $R/pueblo; K="-cc -kn -km -kv -ke -vtf"
cp arte/pueblo/parte.mjs $N/parte.mjs; (cd $N; node parte.mjs $S/pc/calle.glb $T $ID)
(cd $N; npx gltfpack -i $T/c_plantas.glb -o $R/pueblo_plantas$U.glb $K -vp 16 -si 0.3 -se 0.0015 -sp; npx gltfpack -i $T/c_resto.glb -o $R/pueblo_calle$U.glb $K -vp 16 -si 0.4 -se 0.0012 -sp) >/dev/null
for f in $S/pc/*_l.glb; do n=$(basename $f _l.glb); (cd $N; npx gltfpack -i $f -o $T/l_$n.glb $K -vp 14 -si 0.45 -sp -se 0.02; npx gltfpack -i $S/pc/$n.glb -o $R/pueblo/$n.glb $K -vp 15; npx gltfpack -i $S/pc/$n.glb -o $R/pueblo/${n}_m.glb $K -vp 15 -si 0.42 -se 0.0015) >/dev/null 2>&1; cp $T/l_$n.glb $R/pueblo/${n}_l.glb; done
# para el móvil: calle, plantas y casas de lejos con muchos menos triángulos
A="$K -sp -sa"
(cd $N; npx gltfpack -i $T/c_plantas.glb -o $R/pueblo_plantas${U}_m.glb $A -vp 16 -si 0.15 -se 0.01; npx gltfpack -i $T/c_resto.glb -o $R/pueblo_calle${U}_m.glb $K -vp 16 -si 0.2 -se 0.002) >/dev/null 2>&1
# las casas de lejos del móvil: las tejas, por un lado, y lo demás, por otro
cp arte/pueblo/separa.mjs $N/
(cd $N; for f in $S/pc/*_l.glb; do n=$(basename $f _l.glb); node separa.mjs $f $T/b.glb $T/o.glb; npx gltfpack -i $T/b.glb -o $T/b2.glb $K -noq -si 0.15 -se 0.01 -sp -sa; npx gltfpack -i $T/o.glb -o $T/o2.glb $K -noq $([[ $ID = [GCKT] ]] && echo "-si 0.4 -se 0.008" || echo "-si 0.2 -se 0.03") -sp; node separa.mjs junta $T/b2.glb $T/o2.glb $T/j.glb; npx gltfpack -i $T/j.glb -o $R/pueblo/${n}_x.glb $K -vp 14; done) >/dev/null 2>&1
# El Carenero y Los Corrales tienen mucho árbol: las hojas, una a una, para que no se queden pelados (hojas.mjs)
if [[ $ID = [CKT] ]]; then cp arte/pueblo/hojas.mjs arte/pueblo/separa.mjs $N/; Q="-kn -km -kv -ke -vtf -noq"; [[ $ID = C ]] && { r=0.42; q=".22 .16 1.8"; m="-si 0.08 -se 0.004"; } || { r=0.3; q=".3 .28 1.75"; m="-si 0.08 -se 0.004"; }
 (cd $N; J="node --max-old-space-size=5000 hojas.mjs $T/c_plantas.glb"; $J $T/ph.glb $T/pr.glb .55 .4 1.25; npx gltfpack -i $T/pr.glb -o $T/pr2.glb $Q -si $r -se 0.003 -sp; node separa.mjs junta $T/ph.glb $T/pr2.glb $T/pj.glb; npx gltfpack -i $T/pj.glb -o $R/pueblo_plantas$U.glb $K -vp 16
  $J $T/mh.glb $T/mr.glb $q; npx gltfpack -i $T/mr.glb -o $T/mr2.glb $Q $m -sp; node separa.mjs junta $T/mh.glb $T/mr2.glb $T/mj.glb; npx gltfpack -i $T/mj.glb -o $R/pueblo_plantas${U}_m.glb $K -vp 16); fi
[[ $ID = [CKT] ]] && for f in $R/pueblo/${ID,}_*.glb; do [[ $f = *_[mlx].glb ]] || rm "$f"; done   # la de calidad alta era casi igual que la _m
gzip -9 -n -f $R/pueblo/*.glb   # los .gz son los mismos que se publican: git guarda uno solo
python3 - $S $R <<'P'
import sys,glob,os
from PIL import Image
S,R=sys.argv[1:]
for f in sorted(glob.glob(S+'/pc/t_*_c.webp'))+sorted(glob.glob(S+'/pc/t_*_n.webp')):
    n=os.path.basename(f)[2:];i=Image.open(f).convert('RGB');k=1024 if n.endswith('_c.webp') else 512;i=i.resize((min(k,i.width),min(k,i.height)),Image.LANCZOS) if max(i.size)>k else i;i.save(R+'/pueblo/t_'+n,quality=80 if n.endswith('_c.webp') else 82,method=6)
P
du -sh $R/pueblo; ls -la $R/pueblo_*.glb
