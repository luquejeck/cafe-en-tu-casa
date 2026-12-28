# Dedica y Krups sin fondo blanco → fotos/producto/{dedica,krups}.webp
from PIL import Image,ImageFilter
import numpy as np,os
from scipy import ndimage as n
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../')
for f,o,u,e in (('dedica','dedica',252,1),('krups-roma','krups',238,1)):
    im=Image.open(R+f'assets/img/{f}.webp').convert('RGB');a=np.asarray(im).min(2)
    l,k=n.label(a>=u);b=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);b.discard(0)
    m=~np.isin(l,list(b));m=n.binary_opening(m,iterations=2);l,k=n.label(m);m=l==1+np.argmax(n.sum(m,l,range(1,k+1)))
    if o=='dedica':  # la base es negra: afuera la sombra gris de la foto
        h=int(len(m)*.76);b=a[h:]<120;b=n.binary_closing(b,iterations=6);l,k=n.label(b);b=l==1+np.argmax(n.sum(b,l,range(1,k+1)));q=np.maximum.accumulate(b,1)&np.maximum.accumulate(b[:,::-1],1)[:,::-1];z=q.sum(1)<.8*m[h:].sum(1);z[int(len(z)*.45):]=False;q[z]=True;m[h:]&=q
    m=n.binary_erosion(n.binary_fill_holes(m),iterations=e)
    im.putalpha(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)));im=im.crop(im.getbbox());print(o,im.size);im.save(R+f'instagram/fotos/producto/{o}.webp',quality=94)
