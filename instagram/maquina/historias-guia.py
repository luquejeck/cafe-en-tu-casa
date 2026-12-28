# Hoja para Lucas: dónde va el sticker de cada historia de enero (no se publica)
from PIL import Image,ImageDraw,ImageFont
import glob,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
T=[('Lun 4/1','ENCUESTA|Solo / Con leche',620,1010),('Mié 6/1','ENCUESTA|Entra / Tengo que medir',700,930),('Vie 8/1','LINK al sitio|"Ver el precio"',650,820),('Lun 11/1','DESLIZADOR|con el emoji ☕',650,900),('Mié 13/1','ENCUESTA|Cocina / Comedor',650,870),('Vie 15/1','LINK al sitio|"Ver el precio"',760,930),('Lun 18/1','ENCUESTA|Sí / No, en frasco',610,900),('Mié 20/1','ENCUESTA|Fino / Grueso',760,1080),('Vie 22/1','PREGUNTAS|"¿Qué querés saber?"',620,880),('Lun 25/1','ENCUESTA|Cápsula / Grano',1430,1640),('Mié 27/1','CUESTIONARIO|Tiene azúcar ✓ / Es viejo',620,950),('Vie 29/1','LINK al sitio|"Ver el precio"',650,840)]
F=lambda s,w=700:ImageFont.truetype(f'{os.environ["TTF"]}/i{w}.ttf',s)
fs=sorted(glob.glob('assets/img/ig/historias/enero/*.jpg'));w,h=480,853;W=Image.new('RGB',(4*(w+24)-24,3*(h+100)),'#fff');d=ImageDraw.Draw(W)
for i,(f,(dia,t,a,b)) in enumerate(zip(fs,T)):
    x,y=i%4*(w+24),i//4*(h+100);d.text((x+4,y+24),dia,'#33431a',F(36));W.paste(Image.open(f).resize((w,h),Image.LANCZOS),(x,y+80));k=w/1080
    A,B=y+80+a*k,y+80+b*k;d.rounded_rectangle((x+50,A,x+w-50,B),18,'#fffdf2',outline='#33431a',width=3)
    p,q=t.replace('☕','de café').replace(' ✓','').split('|');m=(A+B)/2
    d.text((x+w/2,m-15),p,'#33431a',F(24),anchor='mm');d.text((x+w/2,m+15),q,'#33431a',F(22,500),anchor='mm')
W.save('marketing/cambios/img/historias-enero-guia.jpg',quality=90)
