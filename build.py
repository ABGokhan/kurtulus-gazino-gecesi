"""Builds the single-file game (index.html) from src/game.html + assets/.
Usage:  python3 build.py        (needs Pillow: pip install pillow)"""
import base64, io, json, os
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG, AUD = os.path.join(ROOT, 'assets', 'img'), os.path.join(ROOT, 'assets', 'audio')

def b64(path):
    with open(path, 'rb') as f:
        return base64.b64encode(f.read()).decode()

img = {}
for k in ['p1', 'p2', 'p3', 'p4', 'fbg', 'poster1', 'poster2']:
    img[k] = 'data:image/jpeg;base64,' + b64(os.path.join(IMG, k + '.jpg'))
for k in ['ibo', 'ibo_soft', 'yil', 't1', 't2', 't3', 't4', 'ibo_cut', 'yil_cut']:
    buf = io.BytesIO()
    im = Image.open(os.path.join(IMG, k + '.png'))
    (im if k.endswith('_cut') else im.resize((160, 160), Image.LANCZOS)).save(buf, 'WEBP', quality=88)
    img[k] = 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()

SOUNDS = ['a1', 'a2', 'a3', 'a41', 'a42',                      # voice lines
          'm_acilis', 'm_kosu', 'm_dovus', 'm_final',          # music loops
          'a_gerilim', 'a_kapi', 'a_yagmur',                   # ambience loops
          'j_baslik', 'j_gecme', 'j_over']                     # jingles
snd = {k: 'data:audio/mpeg;base64,' + b64(os.path.join(AUD, k + '.mp3')) for k in SOUNDS}
meta = json.load(open(os.path.join(AUD, 'audio_meta.json')))

html = open(os.path.join(ROOT, 'src', 'game.html'), encoding='utf-8').read()
html = html.replace('__ASSETS__', json.dumps({'img': img, 'snd': snd, 'meta': meta}))
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(html)
print('index.html', len(html) // 1024, 'KB')
