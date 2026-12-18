import json, subprocess, sys, os
from PIL import Image
F = '../../fotos/'
H = [
 ('primero-de-enero', 'ENCUESTA · VOTÁ ABAJO 👇', '1 de enero:', '¿café o más sidra?', False, '45% 50%'),
 ('iced-latte-magnifica', 'MAGNIFICA S', 'Hace calor.', 'Iced latte en casa.', True, '60% 50%'),
 ('brindis-oficina', 'BRINDIS DE FIN DE AÑO', '¿Quién lleva el café', 'a la oficina?', False, '55% 50%'),
 ('manana-manos-taza', 'MAGNIFICA S', 'Un botón.', 'Café recién molido.', True, '45% 50%'),
 ('pareja-domingo-60', 'DOMINGO', 'Domingo sin apuro,', 'café en el sillón.', False, '70% 50%'),
 ('familia-cafe-mesa', 'NAVIDAD EN FAMILIA', 'Cada uno', 'con su café.', False, '50% 50%'),
 ('manana-sin-apuro-55', 'QUIZ · ADIVINÁ 👇', '¿Cuántos cafés', 'salen de un kilo?', False, '55% 50%'),
 ('pareja-magnifica', 'REGALO DE NAVIDAD', 'Un regalo', 'para los dos.', False, '45% 50%'),
 ('no-entraba-magnifica', 'MAGNIFICA S · 24 CM DE ANCHO', '¿Entra en', 'tu mesada?', False, '40% 50%'),
 ('amigo-invisible-cafe', 'IDEAS DE REGALO 👇', 'Amigo invisible', 'para el cafetero.', False, '50% 50%'),
]
plantilla = open('plantilla.html').read()
datos = []
for i, (f, et, a, b, precio, off) in enumerate(H, 1):
    im = Image.open(F + f + '.jpg').convert('RGB')
    franja = im.crop((0, 0, im.width, 8)).resize((1, 1), Image.BOX).getpixel((0, 0))
    color = '#%02x%02x%02x' % franja
    pr = ('<div class="p1"><b>$1.199.494</b> por transferencia · 20% OFF</div>'
          '<div class="p2">o 9 cuotas sin interés de $166.596 en Mercado Libre</div>') if precio else ''
    subprocess.run(['python3', '../../extender-foto.py', F + f + '.jpg', f'_base/{f}.jpg', '474'], check=True)
    html = (plantilla.replace('{COLOR}', color).replace('{FOTO}', f'_base/{f}.jpg').replace('{OFF}', off)
            .replace('{ET}', et).replace('{A}', a).replace('{B}', b).replace('{PRECIO}', pr))
    open(f'_h{i}.html', 'w').write(html)
    datos.append((f'_h{i}.html', f'historia-{i:02d}-{f}.jpg'))
json.dump(datos, open('_lista.json', 'w'))
