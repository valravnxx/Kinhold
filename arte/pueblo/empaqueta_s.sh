#!/bin/bash
# San Telmo del Abrigo -> rec/. bash arte/pueblo/empaqueta_s.sh <carpeta con pc/, pueblo.json y lo aligerado en o/> <carpeta con node_modules>
# Es una ciudad: 51 casas con sala, 1.400 piezas repetidas (un modelo y muchas copias: src/juego/ciudad.js) y las tejas, que van sueltas. Lo de o/ lo hace aligera_s.py
set -e; S=$1; N=$2; R=$(pwd)/rec; T=/tmp/pueblo_t_S; mkdir -p $T/calle $T/ar $R/pueblo; K="-cc -kn -km -kv -ke -vtf"
cp arte/pueblo/parte.mjs $N/parte.mjs; (cd $N; for q in m l; do for c in calle ar; do mkdir -p $T/$c$q; node parte.mjs $S/o/${c}_$q.glb $T/$c$q S; done; done
g() { npx gltfpack -i $1 -o $2 $K -vp 16 >/dev/null; }
g $T/callem/c_resto.glb $R/pueblo_calle_S.glb; g $T/callel/c_resto.glb $R/pueblo_calle_S_m.glb; g $T/arm/c_resto.glb $R/pueblo_ar_S.glb; g $T/arl/c_resto.glb $R/pueblo_ar_S_m.glb; g $T/callem/c_plantas.glb $R/pueblo_plantas_S.glb; g $T/callel/c_plantas.glb $R/pueblo_plantas_S_m.glb)
for f in $S/o/s_*.glb; do cp $f $R/pueblo/; done; for f in $S/pc/s_*.tejas; do gzip -9 -n -c $f > $R/pueblo/$(basename $f).gz; done
gzip -9 -n -f $R/pueblo/s_*.glb; (cd $N; npx gltfpack -i $S/pc/tejas.glb -o $R/pueblo_tejas.glb -noq -kn -km -ke -kv >/dev/null)
for n in fibra_c fibra_n; do cp $S/pc/t_$n.webp $R/pueblo/; done; ls -la $R/pueblo_*S*.glb $R/pueblo_tejas.glb
