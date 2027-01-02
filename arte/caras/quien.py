# De quién es la cara: ELLA=1 en el entorno, las de mujer. Cada uno tiene su carpeta de trabajo (base/, las esculturas ya encajadas y lo que va saliendo)
import os
import numpy as np
ELLA=bool(os.environ.get('ELLA'));DIR='/tmp/caras_ella/' if ELLA else '/tmp/caras/'
ELLOS=['viejo','joven','ancho','labios','aguileno','redondo'];ELLAS=['mayor','joven_ella','mandibula','labios_ella','afilada','redonda'];TODAS=ELLAS if ELLA else ELLOS
OC=(.0345,.8205) if ELLA else (.0345,.8235)   # el centro del ojo en la cabeza de siempre
DN=.0025 if ELLA else 0.                       # cuánto más arriba tiene la base de la nariz
# la pintura está pensada sobre la cabeza de él: a qué altura de la suya cae cada altura de la de ella (mm)
_Y=np.array([(680,680),(704,703),(736,740.5),(749.5,749),(759,757.5),(769.5,767),(782.5,783),(820.5,823.5),(844,847.5),(880,882),(920,920)],float)
def suya(y):return np.interp(y,_Y[:,0],_Y[:,1]) if ELLA else y
def desuya(y):return np.interp(y,_Y[:,1],_Y[:,0]) if ELLA else y
