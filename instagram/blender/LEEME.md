# Reels en 3D (Blender por código)

Pedido de Lucas, 21/12: subir la vara de imagen. Cada reel es un script; no hay modelos ajenos ni créditos.

```bash
uv venv -p 3.13 bl && uv pip install -p bl/bin/python bpy==5.3.1 numpy pillow scipy brotli fonttools
bl/bin/python v1_pileta.py cuadros/v1              # render completo (retoma donde quedó)
PCT=25 bl/bin/python v1_pileta.py prueba ver 0 4.5 # pruebas rápidas en esos segundos
bl/bin/python sonido3d.py v1 v1.wav
bl/bin/python componer.py v1 cuadros/v1 mudo.mp4   # tipografía de marca + color
```

| Script | Reel |
|---|---|
| `v1_pileta.py` | La pileta más chica |
| `v2_cortado.py` | Cortado al medio |
| `v3_domino.py` | No me hables |
| `v4_carrera.py` | ¿Cuál llega primero? (antes de componer: `v4_carrera.py v4_pos.json pos`) |
| `v5_boton.py` | Adentro del botón (cierra con la foto de la Magnifica S) |

- `kit3d.py`: materiales de marca, tazas, granos, vapor, luz de ventana, cámara. 1 unidad = 1 cm.
- Se renderiza a 724 × 1286 con pocas muestras y reducción de ruido, y se amplía; el texto se dibuja a 1080 × 1920.
- Un cuadro tarda 8 a 12 s con 4 núcleos: unos 40 minutos por reel.
- Para cambiar un texto no hace falta volver a renderizar: solo `componer.py`.
