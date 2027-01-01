"""Los movimientos de los heridos, de la biblioteca libre (Mesh2Motion, CC0): andar herido, estar dolido, caer, ayudar a alguien y clavar un tapón."""
from pasa import *
import sys
for nom,f,bu in(('cojear','walk-injured',1),('dolido','idle-hurt',1),('derriba_a','death-a',0),('derriba_b','death-b',0),('derriba_c','death-c',0),('ayudar','help-two-arms',0),('clavar','hammering',1),('arrodillado','fixing-kneeling',1),('alza','laytoidle',0)):
    try:
        O,dur,e=pasa(f'm2m/{f}.glb');fa=max(piernas(o) for o in O)
        for o in O:antebrazo(o)
        guarda(nom,O,dur,dict(bucle=bu));P=np.array([o['pos']['Hips'] for o in O]);H=np.array([o['pos']['Head'] for o in O]);T=np.array([o['pos']['LeftFoot'] for o in O])
        print(nom,round(dur,2),len(O),'no llega',round(float(fa),3),'cadera',P[0].round(2),P[-1].round(2),'cabeza',H[0].round(2),H[-1].round(2))
    except Exception as x:print(nom,'MAL',repr(x)[:200])
