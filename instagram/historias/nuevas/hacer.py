import json, subprocess, sys, os
from PIL import Image
F = '../../fotos/'
H = [
 # archivo, etiqueta, linea1, linea2, precio, desplazamiento
 ('hora-23-insomne', 'ENCUESTA · VOTÁ ABAJO 👇', '¿Café después', 'de las 23?', False, 610),
 ('hora-17-merienda', 'LA MERIENDA', 'A las 5 de la tarde,', 'café para dos.', False, 200),
 ('hora-11-compu', 'HOME OFFICE', 'El café de las 11', 'es sagrado.', False, 290),
 ('oler-paquete', 'QUIZ · ADIVINÁ 👇', '¿Cuánto dura fresco', 'el grano abierto?', False, 560),
 ('primer-sorbo', 'MAGNIFICA S', 'El primer sorbo,', 'sin salir de casa.', True, 520),
 ('caja-regalo-kraft', 'REGALO DE NAVIDAD', 'Este año, el regalo', 'es para vos.', False, 260),
 ('tiene-todo-60', 'PREGUNTA 👇', '¿Qué le regalás', 'al que tiene todo?', False, 380),
 ('suegra-70', 'NAVIDAD EN FAMILIA', 'La suegra', 'probando tu café.', False, 590),
 ('jefe-55', 'MAGNIFICA S', 'Llegás tarde.', 'Tu café ya está.', True, 560),
 ('taza-microondas', 'ENCUESTA · VOTÁ ABAJO 👇', '¿Recalentás el café', 'en el microondas?', False, 90),
]
plantilla = open('plantilla.html').read()
datos = []
for i, (f, et, a, b, precio, off) in enumerate(H, 1):
    im = Image.open(F + f + '.jpg').convert('RGB')
    franja = im.crop((0, 0, im.width, 8)).resize((1, 1), Image.BOX).getpixel((0, 0))
    color = '#%02x%02x%02x' % franja
    pr = ('<div class="p1"><b>$1.199.494</b> por transferencia · 20% OFF</div>'
          '<div class="p2">o 9 cuotas sin interés de $166.596 en Mercado Libre</div>') if precio else ''
    html = (plantilla.replace('{COLOR}', color).replace('{FOTO}', F + f + '.jpg').replace('{OFF}', str(off))
            .replace('{ET}', et).replace('{A}', a).replace('{B}', b).replace('{PRECIO}', pr))
    open(f'_h{i}.html', 'w').write(html)
    datos.append((f'_h{i}.html', f'historia-{i:02d}-{f}.jpg'))
json.dump(datos, open('_lista.json', 'w'))
