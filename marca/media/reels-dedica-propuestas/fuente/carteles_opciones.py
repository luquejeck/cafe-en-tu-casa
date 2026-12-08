"""5 estilos de cartel más chicos. Todos tapan la franja de subtítulos viejos (y 1450-1580)."""
from PIL import Image, ImageDraw, ImageFilter
from engine import font, text_w, W, H
INK=(29,29,31); OLV=(91,110,50); OLVL=(200,226,146); CREMA=(250,250,248)
B0, B1 = 1448, 1584     # franja a tapar
def frosted(img, tint=(250,250,248), a=120, rad=28):
    box=(0,B0,W,B1); reg=img.crop(box).filter(ImageFilter.GaussianBlur(rad)).filter(ImageFilter.GaussianBlur(rad))
    ov=Image.new('RGBA',reg.size,tint+(a,)); reg=Image.alpha_composite(reg.convert('RGBA'),ov)
    # bordes suaves arriba/abajo
    m=Image.new('L',reg.size,255); d=ImageDraw.Draw(m)
    for i in range(18): d.line([(0,i),(W,i)],fill=int(255*i/18)); d.line([(0,reg.size[1]-1-i),(W,reg.size[1]-1-i)],fill=int(255*i/18))
    img.paste(reg,(0,B0),m)
def txt(d,s,f,x,y,col,track=-0.02,anchor='mm'):
    d.text((x,y),s,font=f,fill=col,anchor=anchor)
def opt1(img, epi, title):  # Franja fina blanca, una línea
    d=ImageDraw.Draw(img,'RGBA'); d.rectangle([0,B0,W,B1],fill=CREMA+(246,))
    d.rectangle([0,B0,W,B0+5],fill=OLV+(255,))
    txt(d,epi.upper(),font('Inter-Bold.otf',24),540,B0+38,OLV)
    txt(d,title,font('InterDisplay-Bold.otf',50),540,B0+88,INK)
def opt2(img, epi, title):  # Vidrio esmerilado + cartelito blanco
    frosted(img); d=ImageDraw.Draw(img,'RGBA')
    f=font('InterDisplay-Bold.otf',46); fe=font('Inter-Bold.otf',22)
    w=max(d.textlength(title,font=f), d.textlength(epi.upper(),font=fe))+80; x0=540-w/2
    d.rounded_rectangle([x0,B0+8,x0+w,B1-8],28,fill=CREMA+(250,))
    txt(d,epi.upper(),fe,540,B0+40,OLV); txt(d,title,f,540,B0+86,INK)
def opt3(img, epi, title):  # Vidrio + píldora oliva
    frosted(img, a=90); d=ImageDraw.Draw(img,'RGBA')
    f=font('InterDisplay-Bold.otf',44); fe=font('Inter-Bold.otf',22)
    w=d.textlength(title,font=f)+90; x0=540-w/2
    ew=d.textlength(epi.upper(),font=fe)+40
    d.rounded_rectangle([540-ew/2,B0+6,540+ew/2,B0+42],18,fill=CREMA+(240,)); txt(d,epi.upper(),fe,540,B0+24,OLV)
    d.rounded_rectangle([x0,B0+52,x0+w,B1-6],38,fill=OLV+(245,)); txt(d,title,f,540,B0+92,(255,255,255))
def opt4(img, epi, title):  # Vidrio oscuro tipo subtítulo de cine
    frosted(img, tint=(20,20,22), a=150); d=ImageDraw.Draw(img,'RGBA')
    txt(d,epi.upper(),font('Inter-Bold.otf',24),540,B0+40,OLVL)
    txt(d,title,font('InterDisplay-Bold.otf',50),540,B0+90,(255,255,255))
def opt5(img, epi, title):  # Etiqueta lateral: número grande + título, alineado a la izquierda
    frosted(img, a=150); d=ImageDraw.Draw(img,'RGBA')
    num, q = (epi.split(' · ')+[''])[:2] if ' · ' in epi else ('', epi)
    d.rounded_rectangle([60,B0+14,170,B1-14],26,fill=OLV+(255,))
    txt(d,num or '★',font('InterDisplay-Bold.otf',64),115,(B0+B1)/2,(255,255,255))
    txt(d,q.upper(),font('Inter-Bold.otf',22),196,B0+44,OLV,anchor='lm')
    txt(d,title,font('InterDisplay-Bold.otf',46),194,B0+92,INK,anchor='lm')
OPTS=[('1 · Franja fina',opt1),('2 · Vidrio + cartelito',opt2),('3 · Píldora oliva',opt3),('4 · Oscuro tipo cine',opt4),('5 · Número al costado',opt5)]
if __name__=='__main__':
    base=Image.open('fr/lucas2/%04d.jpg'%int(33.6*24)).convert('RGB')
    tiles=[]
    for name,fn in OPTS:
        im=base.copy().convert('RGBA'); fn(im,'4 · ¿Da trabajo mantenerla?','Muy poco: vaciás el cajón')
        im=im.convert('RGB'); im.save(f'cartel_{name[0]}.jpg',quality=92)
        t=im.resize((432,768)); dd=ImageDraw.Draw(t); dd.rectangle([0,0,432,56],fill=(29,29,31))
        dd.text((216,28),name,font=font('Inter-Bold.otf',26),fill='white',anchor='mm'); tiles.append(t)
    sheet=Image.new('RGB',(432*5+40,768),(29,29,31))
    for i,t in enumerate(tiles): sheet.paste(t,(i*(432+10),0))
    sheet.save('carteles_5_opciones.jpg',quality=92)
