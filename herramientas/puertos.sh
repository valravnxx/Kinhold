set -e
cd arte/puerto; python3 puerto.py A >/tmp/pA.log & python3 puerto.py D >/tmp/pD.log; wait; cd ../..
G=/home/claude/herr/node_modules/.bin/gltfpack
for f in puerto_A puerto_D; do $G -i arte/puerto/$f.glb -o rec/$f.glb -kn -km -kv -vpf -vtf -si 0.42 -se 0.0002 -sp -cc 2>/dev/null; done
cp arte/puerto/terreno_*.bin rec/; cp arte/puerto/puerto_*.json src/logica/
