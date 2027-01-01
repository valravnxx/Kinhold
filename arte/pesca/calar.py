"""Lo de calar la red: la boya con su banderola, la potala y la tabla por donde corre. python3 calar.py -> ../../rec/calar_red.glb"""
from aparejo import *
def boya(P):
    """boya de barrilete, con su asta y su trapo. Origen: el centro del barrilete; +y hacia el asta"""
    n=14; pf=np.interp
    R=lambda y:.152-.040*(abs(y)/.20)**2
    for k in range(n):
        a0,a1=(k+.02)*2*PI/n,(k+.98)*2*PI/n; F=[]
        for y in np.linspace(-.20,.20,9): r=R(y); F.append([(q*math.cos(-t),y,q*math.sin(-t)) for q,t in((r,a0),(r+.0015,(a0+a1)/2),(r,a1),(r-.018,a1),(r-.018,a0))])
        P(cose(F),'roble',('claro','forro','claro','roble')[k%4],.10)
    for y in(-.176,.176): P(torno([(.001,y-.008),(R(y)-.016,y-.008),(R(y)-.016,y+.008),(.001,y+.008)],22),'roble','roble2',.06)
    for y in(-.165,-.075,.075,.165): P(anillo([(R(y)-.002,y-.013),(R(y)+.0045,y-.013),(R(y)+.0045,y+.013),(R(y)-.002,y+.013)],30),'hierro','hierro')
    P(torno(suave([(.001,-.36),(.013,-.36),(.016,-.30),(.018,0),(.017,.6),(.013,1.02),(.008,1.05),(.001,1.052)],2),12),'roble','palo',.04)
    for y in(.196,-.196): P(torno([(.018,y-.01),(.034,y-.008),(.036,y),(.034,y+.008),(.018,y+.01),(.001,y)],14),'cabo','cabo2',soga=.008)
    # el trapo, deshilachado
    G=[[(.014+.36*i/12,.99-.25*j/8+.018*math.sin(i*.8+j*.25)-.05*(i/12)**1.6,.045*math.sin(i*.62+j*.3)*(i/12)**.6) for j in range(9)] for i in range(13)]; G[-1]=[(p[0]+(.022 if j%2 else -.020),p[1],p[2]) for j,p in enumerate(G[-1])]
    P(lamina(G,.0022),'lona','rojo',.06)
    for y in(.985,.80): P(aro(.017,.0045,12,6).en((0,y,0)),'cabo','cabo2',soga=.0045)
    P(aro(.030,.0085,18,7).en((0,-.385,0),rot(PI/2,0,0)),'cabo','cabo',soga=.0085)
def potala(P):
    """potala: una piedra enjaulada en dos maderos, para fondear la red. Origen: el centro"""
    r=np.random.default_rng(5); n=26; F=[]
    for i in range(15):
        f=PI*(i+.5)/15; F.append([((.118+.010*math.sin(3*a+i*.5)+.007*math.sin(5*a+1.3*i))*math.sin(f)**.72*math.cos(-a),.155*math.cos(f)+.004*math.sin(4*a),(.098+.008*math.sin(4*a+i*.4)+.004*math.sin(9*a))*math.sin(f)**.72*math.sin(-a)) for a in np.arange(n)*2*PI/n])
    P(cose(F),'liso','#77736a',.05)
    for z in(-.105,.105): P(barre(curva([(-.27,-.175,z*.9),(-.15,-.165,z),(0,-.160,z*1.02),(.15,-.165,z),(.27,-.175,z*.9)],11),redondo(.045,.036,.011,2),(0,1,0),[.5,.8,1,1,1,1,1,1,1,.8,.5]),'roble','roble2',.08)
    for x in(-.10,.10):
        P(barre([[x,-.165,-.16],[x,-.170,0],[x,-.165,.16]],redondo(.036,.032,.010),(0,1,0)),'roble','oscura',.08)
        for z in(-.112,.112): P(barre(curva([(x,-.16,z),(x*1.05,-.02,z*1.02),(x*.70,.13,z*.62),(x*.18,.215,z*.12)],10),[(.0095*math.cos(t),.0095*math.sin(t)) for t in np.arange(8)*2*PI/8],(0,0,1)),'roble','costilla',.08)
    for k in range(4): P(aro(.026,.0078,16,7).en((0,.196+k*.0145,0)),'cabo','cabo2',soga=.0078)
    P(aro(.034,.010,20,8).en((0,.285,0),rot(PI/2,0,0)),'cabo','cabo',soga=.010)
def tabla(P):
    """la tabla trincada sobre la regala, redondeada y gastada por el roce. Origen: su centro, arriba; a lo largo de x"""
    t=np.linspace(-PI*.5,PI*.5,11); pf=[(.105*math.sin(q),.040*math.cos(q)-.040) for q in t]+[(.105,-.062),(-.105,-.062)]; pf=[(-a,b) for a,b in pf]
    xs=np.linspace(-.86,.86,19); F=[[(x,b-.006*math.exp(-(x/.5)**2)*(1 if b>-.03 else 0),a) for a,b in pf] for x in xs]; P(cose(F),'roble','claro',.04)
    for s in(1,-1):
        for k in range(4): P(barre(curva([(s*(.74+k*.018),.004,0),(s*(.74+k*.018),-.010,.085),(s*(.74+k*.018),-.055,.125),(s*(.74+k*.018),-.16,.135),(s*(.74+k*.018),-.235,.09),(s*(.74+k*.018),-.250,0),(s*(.74+k*.018),-.235,-.09),(s*(.74+k*.018),-.16,-.135),(s*(.74+k*.018),-.055,-.125),(s*(.74+k*.018),-.010,-.085),(s*(.74+k*.018),.004,-.004)],40),[(.0085*math.cos(q),.0085*math.sin(q)) for q in np.arange(7)*2*PI/7],(1,0,0)),'cabo','cabo2',.05,soga=.0085)
def aduja(P):
    """el orinque, adujado. Origen: la cubierta"""
    r=np.random.default_rng(3); q=[]
    for i in range(330): a=i*.21; k=i/330; R=.20+.035*math.sin(i*.05)-.03*(k>.55)+.006*r.uniform(-1,1); q.append((R*math.cos(a),.012+.105*k+.003*math.sin(i*.7),R*math.sin(a)*1.05))
    P(tubo(q,.0105,7),'cabo','cabo2',.08,soga=.0105)
if __name__=='__main__':
    P=Barco(1711); L=(('boya',boya),('potala',potala),('tabla_red',tabla),('aduja',aduja))
    for i,(g,f) in enumerate(L):
        with P.grupo(g),P.en((i*6.,0,0)): f(P)
    print('abiertas',P.malas[:5]); saca_barco(P,'calar_b.glb',{g:(i*6.,0,0) for i,(g,f) in enumerate(L)},.5,(),28)
    import subprocess; subprocess.run([os.environ.get('GLTFPACK','gltfpack'),'-i','calar_b.glb','-o','../../rec/calar_red.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True)
    sys.path.insert(0,'../balandra'); import ver
    Q=Barco(1711)
    for i,(g,f) in enumerate(L):
        with Q.grupo(g),Q.en(((0,.8,1.5,2.7)[i],(.4,.25,.3,0)[i],0)): f(Q)
    ver.monta(Q); ver.foto('/tmp/f/ca1.png',(1.4,1.3,2.6),(1.3,.55,0),30,1400,760); ver.foto('/tmp/f/ca2.png',(.8,.7,.9),(.8,.25,0),45,1000,700)
