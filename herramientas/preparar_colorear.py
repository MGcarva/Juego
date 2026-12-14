# Prepara dibujos para el juego Colorear: líneas negras puras sobre blanco (sin grises), sin manchitas
# y con un marco negro que cierra las zonas que tocan el borde.
#
# Uso para UNA imagen (lo normal):
#   python preparar_colorear.py lineas  entrada.png  imagenes/colorear/salida.png   (dibujo de líneas)
#   python preparar_colorear.py color   entrada.png  imagenes/colorear/salida.png   (imagen a color → líneas)
# Después, agregar la línea correspondiente en imagenes/lista.js (IMAGENES_COLOREAR).
import sys, os, base64, json
import numpy as np
from PIL import Image, ImageFilter

MODO_UNO = len(sys.argv) == 4 and sys.argv[1] in ('lineas', 'color')
if not MODO_UNO:
    pegadas, proyecto = sys.argv[1], sys.argv[2]
    salida = os.path.join(proyecto, 'imagenes', 'colorear')
    os.makedirs(salida, exist_ok=True)
LADO = 1000

def escalar(img):
    w, h = img.size
    k = LADO / max(w, h)
    return img.resize((round(w * k), round(h * k)), Image.LANCZOS)

def engrosar(m, veces=1):
    for _ in range(veces):
        n = m.copy()
        n[1:, :] |= m[:-1, :]; n[:-1, :] |= m[1:, :]
        n[:, 1:] |= m[:, :-1]; n[:, :-1] |= m[:, 1:]
        m = n
    return m

def sin_manchitas(m, minimo=40):
    """Quita grupos sueltos de pixeles negros más chicos que 'minimo' (ruido de la foto)."""
    h, w = m.shape
    visto = np.zeros_like(m)
    plano = m.ravel(); vis = visto.ravel()
    for inicio in np.flatnonzero(plano):
        if vis[inicio]: continue
        pila = [inicio]; grupo = [inicio]; vis[inicio] = True
        while pila:
            p = pila.pop(); y, x = divmod(p, w)
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < h and 0 <= xx < w:
                        q = yy * w + xx
                        if plano[q] and not vis[q]:
                            vis[q] = True; pila.append(q); grupo.append(q)
        if len(grupo) < minimo:
            plano[grupo] = False
    return m

def desde_lineas(ruta, borrar=(), umbral=165, suave=0, minimo=30):
    """Dibujo que ya es para colorear: solo se limpia y se pasa a blanco y negro."""
    img = Image.open(ruta).convert('L')
    a = np.array(img)
    for (x0, y0, x1, y1) in borrar:          # en proporción del tamaño original
        h, w = a.shape
        a[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = 255
    img = escalar(Image.fromarray(a)).filter(ImageFilter.GaussianBlur(suave))
    m = np.array(img) < umbral
    return sin_manchitas(engrosar(m, 1), minimo)

def desde_color(ruta, colores=8):
    """Imagen a color: se simplifica (achica, suaviza, pocos colores, sin manchitas)
    y se dibuja el borde entre zonas de distinto color."""
    img = Image.open(ruta).convert('RGB')
    grande = escalar(img)
    chica = grande.resize((grande.width // 2, grande.height // 2), Image.LANCZOS)
    chica = chica.filter(ImageFilter.MedianFilter(5))
    q = chica.quantize(colores, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    q = Image.fromarray(np.array(q).astype('uint8'), 'L').filter(ImageFilter.ModeFilter(5))
    q = np.array(q.resize(grande.size, Image.NEAREST))
    borde = np.zeros(q.shape, bool)
    borde[:, 1:] |= q[:, 1:] != q[:, :-1]
    borde[1:, :] |= q[1:, :] != q[:-1, :]
    return sin_manchitas(engrosar(borde, 1), 120)

def guardar(m, nombre):
    m[:3, :] = m[-3:, :] = True; m[:, :3] = m[:, -3:] = True   # marco negro: cierra las zonas que tocan el borde
    img = Image.fromarray(np.where(m, 0, 255).astype('uint8')).convert('1')
    ruta = nombre if MODO_UNO else os.path.join(salida, nombre)
    img.save(ruta, optimize=True)
    return ruta

if MODO_UNO:
    modo, entrada, destino = sys.argv[1:]
    r = guardar(desde_lineas(entrada) if modo == 'lineas' else desde_color(entrada), destino)
    print(destino, os.path.getsize(r), Image.open(r).size)
    sys.exit(0)

# Lote con que se hicieron los primeros 8 dibujos (imágenes pegadas en el chat + carpeta imagenes/).
trabajos = [
    ('tractor-en-el-campo.png', 'tractor en el campo', lambda: desde_lineas(os.path.join(pegadas, '15.png'))),
    ('tractor-con-fardos.png', 'tractor con fardos', lambda: desde_lineas(os.path.join(pegadas, '16.png'))),
    ('rayo-mcqueen-rayo.png', 'Rayo McQueen', lambda: desde_lineas(os.path.join(pegadas, '17.png'), borrar=[(0, 0, 0.35, 0.03), (0.70, 0.82, 0.90, 0.95)])),
    ('amigos-de-cars.png', 'amigos de Cars', lambda: desde_lineas(os.path.join(pegadas, '18.png'), borrar=[(0, 0.97, 1, 1), (0, 0, 0.012, 1)], umbral=150, suave=0.7, minimo=25)),
    ('cars.png', 'Cars', lambda: desde_color(os.path.join(proyecto, 'imagenes', 'cars.png'))),
    ('senales-de-transito.png', 'señales de tránsito', lambda: desde_color(os.path.join(proyecto, 'imagenes', 'senales-de-transito.png'))),
    ('tractor-azul.png', 'tractor azul', lambda: desde_color(os.path.join(proyecto, 'imagenes', 'tractor-azul.png'))),
    ('ministerio-de-salud.png', 'Ministerio de Salud', lambda: desde_color(os.path.join(proyecto, 'imagenes', 'ministerio-de-salud.png'), colores=5)),
]
solo = sys.argv[3:]   # opcional: rehacer solo algunos
for archivo, nombre, hacer in trabajos:
    if solo and archivo not in solo: continue
    r = guardar(hacer(), archivo)
    print(archivo, os.path.getsize(r), Image.open(r).size)
