#!/bin/bash
# El barrio pesquero de Puerto Aldaba -> rec/. bash arte/pueblo/empaqueta_barrio.sh <carpeta r/ del taller> <carpeta con node_modules>
set -e; S=$1; N=$2; R=$(pwd)/rec; T=/tmp/pueblo_t2; mkdir -p $T; K="-cc -kn -km -kv -ke -vtf"; cp arte/pueblo/parte.mjs arte/pueblo/separa.mjs $N/
(cd $N; node parte.mjs $S/a_calle.glb $T B
npx gltfpack -i $T/c_plantas.glb -o $R/pueblo_plantas2.glb $K -vp 16 -si 0.3 -se 0.0015 -sp; npx gltfpack -i $T/c_resto.glb -o $R/pueblo_calle2.glb $K -vp 16 -si 0.55 -se 0.0012 -sp
npx gltfpack -i $T/c_plantas.glb -o $R/pueblo_plantas2_m.glb $K -sp -sa -vp 16 -si 0.15 -se 0.01; npx gltfpack -i $T/c_resto.glb -o $R/pueblo_calle2_m.glb $K -vp 16 -si 0.2 -se 0.002)
python3 - $S $T <<'P'
# de cada casa, lo que se ve de lejos: obra, ventanas, tejado, lo de la puerta y las hojas de la calle
import json,struct,sys
S,T=sys.argv[1:]
for c in('casa_e','casa_f','casa_g','casa_h'):
    b=open(f'{S}/{c}.glb','rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);bi=b[28+n:];P={p['g'] for p in json.load(open(f'{S}/{c}.json'))['puertas'] if 'fuera' in p['entre']}
    j['nodes']=[q for q in j['nodes'] if q['name'] in('obra','ventanas','tejado','afuera') or q['name'] in P];j['scenes'][0]['nodes']=list(range(len(j['nodes'])));J=json.dumps(j).encode();J+=b' '*(-len(J)%4);open(f'{T}/{c}_l0.glb','wb').write(struct.pack('<4sII',b'glTF',2,28+len(J)+len(bi))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(bi),b'BIN\0')+bi)
P
for n in casa_e casa_f casa_g casa_h; do (cd $N
npx gltfpack -i $T/${n}_l0.glb -o $T/${n}_l1.glb $K -vpf -si 0.16; npx gltfpack -i $T/${n}_l1.glb -o $R/pueblo/${n}_l.glb $K -vp 14 -si 0.45 -sp -se 0.02
npx gltfpack -i $S/$n.glb -o $R/pueblo/$n.glb $K -vp 15; npx gltfpack -i $S/$n.glb -o $R/pueblo/${n}_m.glb $K -vp 15 -si 0.42 -se 0.0015
node separa.mjs $T/${n}_l1.glb $T/b.glb $T/o.glb; npx gltfpack -i $T/b.glb -o $T/b2.glb $K -noq -si 0.15 -se 0.01 -sp -sa; npx gltfpack -i $T/o.glb -o $T/o2.glb $K -noq -si 0.2 -se 0.03 -sp; node separa.mjs junta $T/b2.glb $T/o2.glb $T/j.glb; npx gltfpack -i $T/j.glb -o $R/pueblo/${n}_x.glb $K -vp 14) >/dev/null; done
gzip -9 -n -f $R/pueblo/casa_[efgh]*.glb
