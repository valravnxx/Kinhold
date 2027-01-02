import numpy as np,struct
from quien import DIR,TODAS
z=np.load(DIR+'piel_fina.npz');n0=int(z['n0']);t0=int(z['t0']);n=len(z['P']);O=DIR+'sal/';f=lambda a,t:np.asarray(a).astype(t).tobytes()
open(O+'fina.bin','wb').write(struct.pack('<4I',n0,n,t0,len(z['F']))+f(z['P'][n0:],'<f4')+f(z['N'][n0:],'<f4')+f(z['U'][n0:],'<f4')+f(z['W'][n0:],'<f4')+f(z['J'][n0:],'<u4')+f(z['F'],'<u4'))
import sys
for k in sys.argv[1:] or TODAS:
    a=np.load(f'{DIR}a_{k}.npz');nn=np.load(f'{DIR}n_{k}.npz');m=(a['P'][:,1]>.58);P=a['P'][m];open(O+k+'.bin','wb').write(struct.pack('<I',len(P))+b''.join(f(x,'<f4') for x in (P,a['R'][m],np.nan_to_num(nn['N'][m]))));print(k,len(P))
