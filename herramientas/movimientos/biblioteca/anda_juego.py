"""Andar y andar cargado, a la velocidad del juego (1,75 m/s). python3 anda2.py -> pr/clip_andar.json, pr/clip_cargado_andar.json, pr/clip_cargado.json
La zancada se alarga para que la cadencia sea de persona; los pies que apoyan van exactos a la velocidad; el tronco, casi recto."""
import sys;sys.path.insert(0,'/home/claude/an/carga/herramientas/movimientos/biblioteca')
from pasa import *
import mide2
from scipy.ndimage import gaussian_filter1d as gf
R_=lambda ax,g:Ro.from_rotvec(U(ax)*np.radians(g)).as_matrix()
exec(open('/home/claude/an/carga/herramientas/movimientos/biblioteca/anda.py').read().split("def velocidad")[0].split("L=[('andar'")[1].split("\n",1)[1])
exec("def velocidad"+open('/home/claude/an/carga/herramientas/movimientos/biblioteca/anda.py').read().split("def velocidad")[1].split("def zancada")[0])
VJ=1.75;HO=13.;BR=6.;l_=lambda a,b:np.linalg.norm(B[a]-B[b]);PIERNA=l_('LeftUpLeg','LeftLeg')+l_('LeftLeg','LeftFoot')
def ciclo(sal,de,k,cad,carga=False):
    O,dur,e=pasa(f'm2m/{de}.glb',fps=48);n=len(O)-1
    if not carga:
        # el ciclo de la biblioteca pierde un par de fotogramas en la costura: se reparte el salto alrededor
        HH=np.array([o['pos']['Hips'] for o in O[:n]]);HH=np.c_[[gf(HH[:,k],3.2,mode='wrap') for k in range(3)]].T
        for h in list(O[0]['D']):
            Rm=Ro.from_matrix(np.array([o['D'][h] for o in O[:n]]));m=Rm.mean();v=(Rm*m.inv()).as_rotvec();v=np.c_[[gf(v[:,k],2.,mode='wrap') for k in range(3)]].T;V_=(Ro.from_rotvec(v)*m).as_matrix()
            for i in range(n):O[i]['D'][h]=V_[i]
        dH=[HH[i]-O[i]['pos']['Hips'] for i in range(n)]
        for i in range(n):O[i]['pos']['Hips']=HH[i];O[i]['pie']={S:O[i]['pie'][S]+dH[i]*[0,0,0] for S in O[i]['pie']};cola(O[i],'Hips')
    for o in O:
        if carga:
            # el tronco: casi recto, apenas echado atrás para compensar el peso, y con la mitad de vaivén
            pass
    H=np.array([o['pos']['Hips'] for o in O[:n]]);hm=H.mean(0)
    # tronco y cadera: se separa lo medio de lo que se balancea
    def templa(h,amp,extra):
        Rm=[Ro.from_matrix(o['D'][h]) for o in O[:n]];med=Ro.concatenate(Rm).mean();q=[Ro.from_rotvec((r*med.inv()).as_rotvec()*amp) for r in Rm];return [ (extra*qq*med).as_matrix() for qq in q]
    f=lambda h:float(np.degrees(np.arctan2(*(np.mean([o['D'][h]@[0,1.,0] for o in O[:n]],0)[[2,1]]))))
    print(sal,'inclinación media cadera',round(f('Hips'),1),'pecho',round(f('Spine'),1),'cabeza',round(f('Head'),1),'bote cadera cm',round(np.ptp(H[:,1])*100,1))
    meta=dict(Hips=0.,Spine02=-1.,Spine01=-3.,Spine=-5.,neck=2.,Head=0.) if carga else dict(Hips=f('Hips')*.6,Spine02=f('Spine02')*.6+1.5,Spine01=f('Spine01')*.6+2.,Spine=min(3.,f('Spine')*.6)+2.,neck=6.,Head=0.)
    amp=dict(Hips=.55,Spine02=.4,Spine01=.3,Spine=.25,neck=.3,Head=.3) if carga else dict(Hips=.95,Spine02=.95,Spine01=.95,Spine=.95,neck=.6,Head=.5)
    N={h:templa(h,amp[h],Ro.from_rotvec([np.radians(meta[h]-f(h)),0,0])) for h in meta}
    hombros={}
    for i,o in enumerate(O[:n]):
        o['pel']={S:o['pos'][S+'UpLeg'].copy() for S in('Left','Right')}
        gir=N['Spine'][i]@o['D']['Spine'].T
        for h in meta:o['D'][h]=N[h][i]
        # los brazos cuelgan como en el original: al enderezar el tronco no se adelantan
        o['pos']['Hips']=hm+(H[i]-hm)*[.8 if not carga else .7,1.0 if not carga else .9,.6];cola(o,'Hips')
    # pies: la puntera apoyada va recta y a la velocidad del juego; el talón se levanta lo que haga falta para que la pierna llegue
    T=dur*cad;paso=VJ*T/2;OF={S:B[S+'ToeBase']-B[S+'Foot'] for S in('Left','Right')};DF={S:[o['D'][S+'Foot'].copy() for o in O[:n]] for S in OF};P={S:np.array([o['pie'][S] for o in O[:n]]) for S in OF};toe={S:np.array([P[S][i]+DF[S][i]@OF[S] for i in range(n)]) for S in OF}
    zc=np.mean([o['pel'][S][2] for o in O[:n] for S in P]);vq=-VJ*T/n;AP=.55 if not carga else .565;CEN=-.018
    # cuándo pisa y cuándo despega cada pie en el original: pisa cuando el talón llega más adelante; despega cuando la puntera queda más atrás
    hs0=int(np.argmax(P['Left'][:,2]-P['Right'][:,2]))
    for S,fz in(('Left',0),('Right',n//2)):
        hs=int(np.argmax(P[S][:,2]));to=int(np.argmin(toe[S][:,2]));Ls=(to-hs)%n;Ln=int(round(AP*n));ini=(hs0+fz)%n
        TO=toe[S].copy();PD=[q.copy() for q in DF[S]];y0=np.percentile(TO[:,1],8);nt=np.zeros((n,3));nD=[None]*n;rot=Ro.from_matrix(np.array(PD))
        def en(x):
            i=int(np.floor(x))%n;f=x-np.floor(x);j=(i+1)%n;return TO[i]*(1-f)+TO[j]*f,(rot[i]*Ro.from_rotvec((rot[i].inv()*rot[j]).as_rotvec()*f)).as_matrix()
        z_a=CEN-vq*Ln/2;z_b=CEN+vq*Ln/2
        for j in range(n):
            i=(ini+j)%n
            if j<Ln:p,D_=en(hs+j/Ln*Ls);z=z_a+vq*j;y=y0+(p[1]-y0)*(1-min(1,j/(.16*Ln)))**2 if j<.16*Ln else y0
            else:
                u=(j-Ln)/(n-Ln);p,D_=en(hs+Ls+u*(n-Ls));m_=vq*(n-Ln);h00,h10,h01,h11=2*u**3-3*u*u+1,u**3-2*u*u+u,-2*u**3+3*u*u,u**3-u*u;z=h00*z_b+h10*m_+h01*z_a+h11*m_;y=y0+max(0,p[1]-y0)*(1-.68*min(1,1.7*np.sin(np.pi*min(1,u*1.02))**1.6))
            nt[i]=[p[0]*.9,y,z+zc];nD[i]=D_
        toe[S]=np.c_[gf(nt[:,0],1.5,mode='wrap'),gf(nt[:,1],1.0,mode='wrap'),nt[:,2]];DF[S]=nD
        print('  ',S,'apoyo original',round(Ls/n*100),'% nuevo',round(AP*100),'% pisa a',round(z_a,2),'despega a',round(z_b,2))
    BAJA=.006 if not carga else .002;SUBE=np.zeros((n,2))
    def alcanza(i,S,g):
        F=R_([1,0,0],g)@DF[S][i];an=toe[S][i]-F@OF[S];d=an-O[i]['pos'][S+'UpLeg'];return np.linalg.norm(d)-PIERNA*(.990 if not carga else .995),F,an
    for o in O[:n]:o['pos']['Hips']=o['pos']['Hips']-[0,BAJA,0];cola(o,'Hips')
    for i in range(n):
        for k_,S in enumerate(OF):
            detras=toe[S][i][2]<zc;g=0
            while alcanza(i,S,g)[0]>0 and abs(g)<(48 if detras else 14):g+=1 if detras else -1
            SUBE[i,k_]=g
    for k_ in(0,1):SUBE[:,k_]=np.sign(SUBE[:,k_])*np.maximum(np.abs(SUBE[:,k_]),np.abs(gf(SUBE[:,k_],1.6,mode='wrap')));SUBE[:,k_]=gf(SUBE[:,k_],1.1,mode='wrap')
    mal=0
    for i in range(n):
        for k_,S in enumerate(OF):
            f_,F,an=alcanza(i,S,SUBE[i,k_]);mal=max(mal,f_);o=O[i];o['D'][S+'Foot']=F
            # la puntera sigue plana mientras el talón sube
            o['pie'][S]=an
    print('   talón extra grados',SUBE.min().round(),SUBE.max().round(),'le falta mm',round(mal*1000,1))
    O=O[:n]+[O[0]]
    cz=[piernas(o) for o in O]
    if not carga:
        W=pasa('m2m/walk-relaxed.glb')[0];FO={S:forma(W[0],S) for S in('Left','Right')}
        for o in O[:-1]:
            for S,sg in(('Left',1),('Right',-1)):
                # el balanceo, centrado en la cadera: el original lo lleva adelantado porque iba inclinado
                q=R_([1,0,0],BR)@R_([0,0,1],-sg*3)
                # el hombro, en su sitio: adelantado y bajo; el original lleva los omóplatos juntos y atrás
                o['D'][S+'Shoulder']=R_([0,1,0],-sg*HO)@R_([0,0,1],-sg*5)@o['D'][S+'Shoulder']
                for h in MAPA:
                    if h in(S+'Arm',S+'ForeArm',S+'Hand') or h[-2:]=='_'+S[0].lower():o['D'][h]=q@o['D'][h]
                cola(o,S+'Shoulder')
                # la palma mira al muslo
                ax=U(o['pos'][S+'Hand']-o['pos'][S+'ForeArm']);nn=palma(o,S)[1];nn=nn-ax*(nn@ax);t=np.array([-sg*1.,0,-.25]);t=t-ax*(t@ax);an=np.arctan2(np.cross(nn,t)@ax,nn@t);g=Ro.from_rotvec(ax*an*.85).as_matrix()
                for h in MAPA:
                    if h==S+'Hand' or h[-2:]=='_'+S[0].lower():o['D'][h]=g@o['D'][h]
                cola(o,S+'Hand');dedos(o,S,FO[S],1.,13.)
    a=int(np.argmax([o['pie']['Left'][2]-o['pie']['Right'][2] for o in O[:n]]));O=O[a:n]+O[:a+1]
    [antebrazo(o) for o in O[:-1]];h=np.array([o['pos']['Hips'][1] for o in O])
    guarda(sal,O,T,dict(bucle=1));j=mide2.lee(sal);vv,F=velocidad(j);j['velocidad']=round(VJ,3);json.dump(j,open(f'pr/clip_{sal}.json','w'))
    kn=[np.degrees(np.arccos(np.clip(U(o['pos'][S+'UpLeg']-o['pos'][S+'Leg'])@U(o['pos'][S+'Foot']-o['pos'][S+'Leg']),-1,1))) for o in O for S in('Left',)];print('   rodilla por el ciclo',np.round(kn[::4]).astype(int).tolist());print(sal,'dur',round(T,2),'pasos/s',round(2/T,2),'paso m',round(paso,2),'velocidad medida',round(vv,2),'le falta a la pierna mm',round(max(cz)*1000,1),'bote',round(np.ptp(h)*100,1))
ciclo('andar','walk',1,.84/1.62);ciclo('cargado_andar','walk',1,.86/1.62,True)
if 'v' in sys.argv:
    print('pierna',PIERNA,'pie',B['LeftToeBase']-B['LeftFoot']);O,d,e=pasa('m2m/walk.glb',fps=48);[print(i,'cad',o['pos']['LeftUpLeg'].round(3),'tob',o['pie']['Left'].round(3),'punt',(o['pie']['Left']+o['D']['LeftFoot']@(B['LeftToeBase']-B['LeftFoot'])).round(3),'dist',round(np.linalg.norm(o['pie']['Left']-o['pos']['LeftUpLeg']),3)) for i,o in enumerate(O) if i%6==0]
