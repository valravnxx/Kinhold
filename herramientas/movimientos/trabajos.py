"""Posturas de trabajo del marinero: el cuerpo entero acompaña a las manos, que en el juego van agarradas al cabo, la barra o la palanca.
Con el mismo motor que los demás movimientos (03_Arte/Animaciones, «Animaciones generadores.zip»). El juego no las deja correr solas:
pone el segundo que toca según lo que lleve hecho la faena, así cuerpo y manos van siempre a una.
python3 trabajos.py <kit de ropa.glb> <salida.glb>   (desde la carpeta de motor.py, gestos.py y andares.py)"""
import sys
from motor import *
from gestos import Q0, FIR, RE, asienta
from andares import ST, DE, PU, anda, RIT
AG = dict(de_i=(.55, .6, .4), de_d=(.55, .6, .4))
def trabajos(m):
    A = {}; I = {}
    def pon(n, K, dur=None, bucle=False, **q): A[n] = m.claves(K, dur, bucle, q.pop('ret', .5)); I[n] = dict(bucle=bucle, **q)
    # tirar de un cabo que baja del palo, mano sobre mano. 0: arriba la izquierda, abajo la derecha; 1: al revés. Cada tirón baja el cuerpo
    T = con(FIR, **AG, pel=(0, -.05, .03), pr=(6, 0, 0), tor=(3, 0, 0), cab=(-12, 0, 0), pie_i=(.13, .17, 0), pie_d=(-.13, -.17, 0), gp_i=(0, 12, 0), gp_d=(0, 22, 0), ro_i=4, ro_d=6, br_i=(120, 6, 10), co_i=40, br_d=(62, 10, 14), co_d=78)
    def tir(g):      # g=1 tira la derecha
        s = 1 if g > 0 else -1
        return con(T, pel=(-.028 * s, -.135, .0), pr=(15, 5 * s, 0), tor=(12, 9 * s, 5 * s), cab=(-24, -10 * s, 0), ho_i=((10, 4) if g > 0 else (-2, 0)), ho_d=((-2, 0) if g > 0 else (10, 4)))
    al = lambda s: con(T, pel=(0, -.022, .02), pr=(2, 0, 0), tor=(-2, -5 * s, -4 * s), cab=(-16, 4 * s, 0), ho_i=(9, 3), ho_d=(9, 3))
    pon('tirar', [(0, tir(1)), (.30, al(1)), (.72, mas(al(1), pel=(0, -.03, 0), pr=(3, 0, 0))), (1.0, tir(-1)), (1.30, al(-1)), (1.72, mas(al(-1), pel=(0, -.03, 0), pr=(3, 0, 0)))], 2.0, True)
    # cobrar un cabo que viene de fuera: un pie contra la borda, el peso atrás, y a cada tirón se deja caer
    C = con(FIR, **AG, pel=(0, -.11, -.05), pr=(4, 0, 0), tor=(8, 0, 0), cab=(6, 0, 0), pie_i=(.13, .26, 0), pie_d=(-.14, -.20, 0), gp_i=(0, 6, 0), gp_d=(0, 34, 0), ro_i=5, ro_d=12, br_i=(54, 10, 10), br_d=(50, 10, 10), co_i=50, co_d=56)
    ec = lambda s: con(C, pel=(0, -.17, -.17), pr=(-9, -6 * s, 0), tor=(2, -12 * s, 2 * s), cab=(14, 14 * s, 0)); co = lambda s: con(C, pel=(0, -.13, .02), pr=(17, 3 * s, 0), tor=(15, 8 * s, 0), cab=(-6, -6 * s, 0))
    pon('cobrar', [(0, ec(1)), (.45, co(1)), (.62, co(-1)), (1.0, ec(-1)), (1.45, co(-1)), (1.62, co(1))], 2.0, True)
    # molinete: empuja la barra hacia abajo y hacia delante con todo el peso y vuelve a por la siguiente
    M0 = con(FIR, **AG, pel=(0, -.03, -.03), pr=(6, 0, 0), tor=(6, 0, 0), cab=(6, 0, 0), pie_i=(.14, .22, 0), pie_d=(-.15, -.20, 0), gp_i=(0, 8, 0), gp_d=(0, 24, 0), ro_i=6, ro_d=8, br_i=(66, 14, 12), br_d=(66, 14, 12), co_i=44, co_d=44)
    M1 = con(M0, pel=(0, -.20, .10), pr=(26, 0, 0), tor=(22, 0, 0), cab=(-18, 0, 0), gp_d=(24, 24, 0), ho_i=(-3, 8), ho_d=(-3, 8), br_i=(52, 14, 12), br_d=(52, 14, 12), co_i=14, co_d=14)
    pon('molinete', [(0, M0), (.34, mas(M0, pel=(0, -.09, .05), pr=(10, 0, 0), tor=(9, 0, 0))), (.74, M1), (.88, mas(M0, pel=(0, -.05, .02), pr=(6, 0, 0)))], 1.0, True, ret=.2)
    # bomba: 0, la palanca arriba; 1, abajo
    B0 = con(FIR, **AG, pel=(0, -.02, -.03), pr=(5, 0, 0), tor=(4, 0, 0), cab=(12, 0, 0), pie_i=(.15, .12, 0), pie_d=(-.15, -.12, 0), gp_i=(0, 10, 0), gp_d=(0, 16, 0), ro_i=6, ro_d=6, ho_i=(5, 5), ho_d=(5, 5), br_i=(62, 12, 12), br_d=(62, 12, 12), co_i=36, co_d=36); B1 = con(B0, pel=(0, -.21, -.10), pr=(31, 0, 0), tor=(20, 0, 0), cab=(-16, 0, 0), br_i=(50, 12, 12), br_d=(50, 12, 12), co_i=22, co_d=22, ro_i=12, ro_d=12, ho_i=(-4, 6), ho_d=(-4, 6))
    pon('bombear', [(0, B0), (.5, mas(B0, pel=(0, -.085, -.04), pr=(13, 0, 0), tor=(8, 0, 0), cab=(-12, 0, 0))), (1.0, B1)], ret=0.)
    # lanzar la guía: 0 a 1, coge vuelo (la fuerza que lleva); 1 a 1,35, el latigazo; después recoge
    L0 = con(FIR, pel=(-.02, -.04, 0), pr=(3, -14, 0), tor=(2, -12, 0), cab=(-3, 26, 0), pie_i=(.12, .20, 0), pie_d=(-.13, -.16, 0), gp_i=(0, 6, 0), gp_d=(0, 34, 0), de_d=(.7, .75, .5), br_d=(10, 24, 6), co_d=40, br_i=(26, 24, 10), co_i=40)
    L1 = con(L0, pel=(-.05, -.13, -.15), pr=(-6, -36, 6), tor=(-8, -30, 10), cab=(-2, 60, -8), gp_i=(-10, 6, 0), pie_i=(.10, .24, .02), br_d=(-52, 34, 10), co_d=26, br_i=(82, 16, 0), co_i=14, ho_d=(4, -10), ho_i=(6, 10), ro_d=14); L2 = con(L0, pel=(.02, -.09, .16), pr=(16, 24, 0), tor=(16, 26, -6), cab=(-20, -42, 4), pie_i=(.11, .32, 0), pie_d=(-.12, -.22, 0), gp_d=(48, 20, 0), br_d=(112, 6, 6), co_d=6, br_i=(-28, 26, 0), co_i=40, ho_d=(9, 14), de_d=(.05, .08, .05))
    pon('lanzar', [(0, L0), (.5, mas(L0, pel=(-.02, -.04, -.06), pr=(-4, -10, 3), tor=(-4, -10, 4), cab=(0, 16, -3), br_d=(-30, 6, 2), br_i=(30, -4, -4))), (1.0, L1), (1.20, con(mas(L1, pel=(.05, .02, .20)), pr=(6, 2, 2), tor=(4, 0, 0), cab=(-8, 4, 0), br_d=(30, 62, 6), co_d=60, pie_i=(.11, .32, 0), gp_i=(0, 6, 0))), (1.36, L2), (1.62, mas(L2, tor=(5, 8, 0), br_d=(-46, 0, 0), pel=(0, -.02, .01))), (2.4, mas(L0, pr=(0, 10, 0), tor=(0, 8, 0), cab=(0, -18, 0)))], ret=.3)
    # a la caña: piernas abiertas y flojas, el peso que va y viene con el barco, la vista en la proa y un vistazo a la vela
    P = con(FIR, pel=(-.02, -.045, 0), pr=(3, -3, 0), tor=(1, 2, 0), cab=(-3, 1, 0), pie_i=(.19, .07, 0), pie_d=(-.19, -.05, 0), gp_i=(0, 16, 0), gp_d=(0, 16, 0), ro_i=6, ro_d=6, br_i=(4, 14, 14), co_i=26, br_d=(30, 22, 10), co_d=58, de_d=(.6, .65, .4)); w = lambda x, y=0, **q: mas(P, pel=(x, y, 0), pr=(0, 0, -x * 60), tor=(0, 0, x * 95), cab=(0, 0, -x * 40), **q)
    pon('timonel', [(0, w(-.03)), (1.6, w(.035, -.012)), (3.3, w(-.02)), (4.1, con(w(.01), cab=(-24, 10, 3))), (5.2, con(w(.03, -.01), cab=(-26, 14, 4))), (6.1, w(.0)), (7.6, w(-.035, -.012)), (9.0, con(w(.02), cab=(-2, -22, 0))), (9.9, con(w(.03), cab=(-2, -26, 0)))], 11.2, True)
    # atar o soltar: encorvado sobre las manos
    N = con(FIR, **AG, pel=(0, -.075, -.07), pr=(16, 0, 0), tor=(14, 0, 0), cab=(16, 0, 0), pie_i=(.14, .14, 0), pie_d=(-.14, -.08, 0), gp_i=(0, 12, 0), gp_d=(0, 18, 0), ro_i=6, ro_d=6, br_i=(36, 14, 22), br_d=(36, 14, 22), co_i=62, co_d=62)
    pon('atar', [(0, N), (.7, mas(N, pel=(.012, -.01, 0), tor=(2, 4, 2), cab=(0, 3, -2))), (1.5, mas(N, tor=(-1, -4, -2), cab=(1, -4, 2))), (2.2, mas(N, pel=(-.01, -.006, 0), tor=(2, 2, 0)))], 2.8, True)
    # con un barril en brazos: el peso delante, así que el pecho va atrás; pasos cortos y pies abiertos
    K = con(ST, **DE(.34, .38, .2), pel=(0, -.045, -.04), pr=(-2, 0, 0), tor=(-7, 0, 0), cab=(7, 0, 0), pie_i=(.12, 0, 0), pie_d=(-.12, 0, 0), gp_i=(0, 16, 0), gp_d=(0, 16, 0), ro_i=5, ro_d=5, ho_i=(-3, 6), ho_d=(-3, 6), br_i=(30, 16, 22), br_d=(30, 16, 22), co_i=78, co_d=78, mu_i=(-40, 6, 0), mu_d=(-40, 6, 0))
    pon('cargado', [(0, K), (1.3, mas(K, pel=(.022, -.004, 0), tor=(-2, 0, 2), ho_i=(2, 0), ho_d=(2, 0), pr=(0, 0, -1.5))), (2.5, mas(K, pel=(0, -.01, 0))), (3.9, mas(K, pel=(-.022, -.004, 0), tor=(-2, 0, -2), ho_i=(2, 0), ho_d=(2, 0), pr=(0, 0, 1.5)))], 5.2, True)
    esc = m.LP / .743; RIT[0] = math.sqrt(esc); L = anda(con(K, pie_i=(.10, 0, 0), pie_d=(-.10, 0, 0)), 1.08, .92, ap=.64, talon=9, punta=36, alza=.055, patada=54, bote=.018, vaiven=.028, giro=3, cae=2.6, pecho=3, brazo=0, bra0=0, codo=0, codo2=0, hombros=0, cabecea=1.4, sale=.5, zc=-.05, ladea=1.2)
    # de culo al suelo: los pies se van hacia delante, los brazos buscan dónde agarrarse, bota al caer y se queda sentado, aturdido
    S = con(Q0, pel=(0, -.79, -.14), pr=(-12, 0, 0), tor=(20, 0, 0), cab=(-4, 0, 0), pie_i=(.13, .34, 0), gp_i=(0, 14, 0), pie_d=(-.13, .30, 0), gp_d=(0, 14, 0), ro_i=16, ro_d=16, br_i=(-30, 34, 0), br_d=(-30, 34, 0), co_i=10, co_d=10, mu_i=(-30, 0, 0), mu_d=(-30, 0, 0), de_i=(.05, .08, 0), de_d=(.05, .08, 0))
    if m.cad > .95: q = [m.estado(S)]; asienta(m, q); S = con(S, pel=tuple(q[0]['pel']))
    A0 = con(Q0, de_i=(0, .05, 0), de_d=(0, .05, 0)); C1 = con(A0, pel=(0, -.10, -.10), pr=(-20, 0, 6), tor=(-10, 0, -4), cab=(16, 0, 0), pie_i=(.14, .26, .10), pie_d=(-.12, .10, 0), gp_i=(-22, 10, 0), br_i=(74, 66, 0), br_d=(64, 78, 0), co_i=22, co_d=16)
    C2 = con(A0, pel=(0, -.44, -.26), pr=(-30, 0, 4), tor=(4, 0, 0), cab=(22, 0, 0), pie_i=(.17, .46, .30), pie_d=(-.17, .40, .22), gp_i=(-34, 12, 0), gp_d=(-30, 12, 0), br_i=(96, 58, 0), br_d=(88, 62, 0), co_i=14, co_d=10); C3 = mas(S, pel=(0, .0, -.10), pr=(-14, 0, 0), tor=(6, 0, 0), cab=(16, 0, 0), pie_i=(.03, .10, .20), pie_d=(-.03, .10, .16), gp_i=(-24, 0, 0), gp_d=(-24, 0, 0))
    pon('caer', [(0, Q0), (.12, C1), (.30, C2), (.44, C3), (.54, mas(C3, pel=(0, .05, .01), pie_i=(0, 0, .04), pie_d=(0, 0, .04))), (.66, mas(S, pel=(0, 0, -.05), pr=(-4, 0, 0), cab=(6, 0, 0))), (.86, mas(S, cab=(4, 16, 5))), (1.04, mas(S, cab=(6, -16, -5))), (1.22, mas(S, cab=(2, 6, 0)))], ret=.0)
    A['cargado_andar'] = [m.estado(p) for p in L]; I['cargado_andar'] = dict(bucle=True, velocidad=round(RIT[1] * esc / RIT[3], 3)); return A, I
if __name__ == '__main__':
    m = Taller(sys.argv[1]); A, I = trabajos(m); print('no llega:', m.guarda(A, sys.argv[2], I)); print({k: (round(len(v) / FPS, 2), I[k]) for k, v in A.items()})
