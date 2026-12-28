# Silueta de arriba de la máquina, para que las letras pasen por detrás → fotos/capas/*.webp
from PIL import Image,ImageFilter,ImageDraw
import os
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../fotos/');os.makedirs(B+'capas',exist_ok=True)
A=[(36,372),(38,160),(50,148),(110,122),(173,116),(173,62),(182,52),(250,43),(395,33),(470,29),(640,31),(795,38),(800,45),(800,95),(826,98),(832,110),(832,372)]
C={'ms-cocina':(430,660,.8273,A),'ms-living':(430,660,.8273,A),
'ms-cafes':(430,640,.8273,[(75,372),(75,150),(92,118),(115,104),(115,60),(125,45),(180,34),(300,29),(500,29),(620,33),(665,45),(678,60),(678,100),(705,115),(717,150),(717,372)]),
'ms-panel':(0,650,.5008,[(35,372),(35,145),(60,125),(125,108),(125,55),(135,45),(250,35),(400,25),(560,27),(780,45),(785,60),(785,112),(840,125),(873,145),(878,372)])}
for f,(x,y,s,p) in C.items():
    im=Image.open(B+f+'.jpg').convert('RGB');M=Image.new('L',im.size,0);d=ImageDraw.Draw(M);q=[(x+a/s,y+b/s) for a,b in p]
    d.polygon(q,fill=255);d.rectangle((q[0][0],q[0][1]-2,q[-1][0],im.height),fill=255)
    im.putalpha(M.filter(ImageFilter.GaussianBlur(4 if f=='ms-panel' else 1.6)));im.save(B+f'capas/{f}.webp',quality=93)
