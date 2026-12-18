# Prepara el proyecto Android: ícono de flor, color de fondo y firma fija.
import math, shutil, sys
from PIL import Image, ImageDraw

RES = 'android/app/src/main/res'

def flower(size, with_bg, round_mask=False, scale=1.0):
    S = size * 4
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if with_bg:
        d.rectangle([0, 0, S, S], fill=(236, 210, 224, 255))
    cx = cy = S / 2
    R = S * 0.20 * scale
    pr = S * 0.17 * scale
    cols = [(217, 102, 159), (229, 139, 196)]
    for k in range(6):
        a = math.radians(k * 60 - 90)
        px, py = cx + R * math.cos(a), cy + R * math.sin(a)
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=cols[k % 2] + (255,))
    cr = S * 0.11 * scale
    d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=(255, 214, 102, 255))
    im = im.resize((size, size), Image.LANCZOS)
    if round_mask:
        m = Image.new('L', (size, size), 0)
        ImageDraw.Draw(m).ellipse([0, 0, size - 1, size - 1], fill=255)
        out = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        out.paste(im, (0, 0), m)
        im = out
    return im

for n, s in {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}.items():
    p = f'{RES}/mipmap-{n}'
    flower(s, True).save(f'{p}/ic_launcher.png')
    flower(s, True, True).save(f'{p}/ic_launcher_round.png')
    flower(int(s * 108 / 48), False, False, 0.62).save(f'{p}/ic_launcher_foreground.png')

p = f'{RES}/values/ic_launcher_background.xml'
t = open(p).read().replace('#FFFFFF', '#ECD2E0')
open(p, 'w').write(t)

shutil.copy('mibilletera.keystore', 'android/mibilletera.keystore')
p = 'android/app/build.gradle'
t = open(p).read()
if 'mibilletera.keystore' not in t:
    firma = """    signingConfigs {
        debug {
            storeFile file('../mibilletera.keystore')
            storePassword 'billetera2026'
            keyAlias 'mibilletera'
            keyPassword 'billetera2026'
        }
    }
    buildTypes {"""
    nuevo = t.replace('    buildTypes {', firma, 1)
    if nuevo == t:
        sys.exit('No pude agregar la firma al proyecto')
    open(p, 'w').write(nuevo)
print('Proyecto Android preparado')
