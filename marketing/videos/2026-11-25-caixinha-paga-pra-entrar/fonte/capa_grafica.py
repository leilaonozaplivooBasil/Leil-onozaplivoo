# Capa sem rosto (25/11): ponto de interrogação gigante dourado + moedas e notas voando. 3 variações de fundo.
# Conteúdo só entre y 260 e 1660 (grade do perfil).
import os, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = f'{os.path.dirname(AQ)}/capas'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126)
OURO = [(122, 84, 18), (201, 150, 46), (247, 216, 128), (255, 240, 190), (214, 166, 60), (140, 98, 24)]
def grad(w, h, cores, horiz=False):
    n = w if horiz else h; v = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(cores)), [0] * 0 + list(range(len(cores))))
    a = np.zeros((h, w, 3))
    for c in range(3):
        col = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(cores)), [k[c] for k in cores])
        a[..., c] = col[None, :] if horiz else col[:, None]
    return Image.fromarray(a.astype('uint8')).convert('RGBA')
def texto_ouro(t, f, prof=14, cor_prof=VE):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 40, y1 - y0 + 40
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((20 - x0, 20 - y0), t, font=f, fill=255)
    out = Image.new('RGBA', (w + prof, h + prof), (0, 0, 0, 0))
    for i in range(prof, 0, -1): out.paste(Image.new('RGBA', (w, h), cor_prof + (255,)), (i, i), m)   # extrusão 3D
    out.paste(grad(w, h, OURO), (0, 0), m)
    brilho = Image.new('L', (w, h), 0); ImageDraw.Draw(brilho).polygon([(0, h * .18), (w, h * .02), (w, h * .14), (0, h * .32)], fill=110)
    out.paste(Image.new('RGBA', (w, h), (255, 255, 255, 255)), (0, 0), Image.fromarray(np.minimum(np.array(brilho), np.array(m))))
    return out
def moeda(r):
    e = Image.new('RGBA', (2 * r + 10, 2 * r + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(e)
    d.ellipse((6, 10, 2 * r + 6, 2 * r + 10), fill=OURO[0]); g = grad(2 * r, 2 * r, OURO[1:5]); m = Image.new('L', (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255); e.paste(g, (0, 0), m)
    d.ellipse((r * .14, r * .14, r * 1.86, r * 1.86), outline=OURO[0], width=max(3, r // 14)); d.text((r, r), 'R$', font=F('Black', int(r * .8)), fill=OURO[0], anchor='mm'); return e
def nota(w):
    h = int(w * .48); e = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(e)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 14, fill=(46, 160, 98)); d.rounded_rectangle((10, 10, w - 11, h - 11), 10, outline=(200, 240, 214), width=4)
    d.ellipse((w / 2 - h * .32, h * .18, w / 2 + h * .32, h * .82), fill=(200, 240, 214)); d.text((w / 2, h / 2), 'R$', font=F('Black', int(h * .3)), fill=VE, anchor='mm')
    d.text((22, 20), '100', font=F('Black', int(h * .16)), fill=BR); d.text((w - 22, h - 20), '100', font=F('Black', int(h * .16)), fill=BR, anchor='rb'); return e
def cola(b, el, cx, cy, ang=0, sh=True):
    el = el.rotate(ang, Image.BICUBIC, expand=True); x, y = int(cx - el.width / 2), int(cy - el.height / 2)
    if sh: s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 110), (x + 10, y + 20), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(18)))
    b.alpha_composite(el, (x, y))
def fundo(tipo):
    y, x = np.mgrid[0:H, 0:W]; d1 = np.clip(np.hypot(x - W / 2, y - 760) / 1150, 0, 1)[..., None]
    if tipo == 'verde': c0, c1 = np.array((70, 200, 120)), np.array((8, 70, 42))
    elif tipo == 'escuro': c0, c1 = np.array((30, 108, 66)), np.array((6, 40, 24))
    else: c0, c1 = np.array((255, 255, 255)), np.array((214, 236, 221))
    b = Image.fromarray((c0 * (1 - d1) + c1 * d1).astype('uint8')).convert('RGBA'); r = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(r)
    for ang in range(0, 360, 15):
        a0, a1 = math.radians(ang), math.radians(ang + 5); L = 1700
        d.polygon([(W / 2, 760), (W / 2 + L * math.cos(a0), 760 + L * math.sin(a0)), (W / 2 + L * math.cos(a1), 760 + L * math.sin(a1))], fill=(255, 255, 255, 26) if tipo != 'claro' else (214, 166, 60, 30))
    b.alpha_composite(r.filter(ImageFilter.GaussianBlur(4))); return b
def capa(tipo, nome):
    b = fundo(tipo); claro = tipo == 'claro'
    for (cx, cy, w, a) in [(170, 420, 300, -22), (900, 520, 280, 18), (150, 1050, 260, 14), (930, 1080, 300, -16)]: cola(b, nota(w), cx, cy, a)
    q = texto_ouro('?', F('Black', 760), 22); cola(b, q, W / 2, 770, -6)
    for (cx, cy, r) in [(330, 320, 70), (780, 330, 54), (250, 760, 60), (860, 820, 78), (420, 1130, 50), (700, 1150, 64), (960, 300, 40), (110, 600, 44)]: cola(b, moeda(r), cx, cy, 0)
    d = ImageDraw.Draw(b)
    def pil(cy, t, f, fu, co, px=36):
        w = d.textlength(t, font=f); d.rounded_rectangle((W / 2 - w / 2 - px, cy - f.size * .85, W / 2 + w / 2 + px, cy + f.size * .85), f.size, fill=fu); d.text((W / 2, cy), t, font=f, fill=co, anchor='mm')
    pil(1290, 'CAIXINHA DE PERGUNTAS', F('Black', 40), VE if claro else BR, NEON if claro else VE)
    for i, (t, c) in enumerate([('PRECISA PAGAR', VE if claro else BR), ('PRA ENTRAR?', VM if claro else NEON)]):
        y = 1420 + i * 125
        if not claro: d.text((W / 2 + 6, y + 8), t, font=F('Black', 118), fill=(4, 30, 18), anchor='mm')
        d.text((W / 2, y), t, font=F('Black', 118), fill=c, anchor='mm')
    im = b.convert('RGB'); im.save(f'{OUT}/{nome}.jpg', quality=94); return im
ims = [capa('verde', 'CAPA-sem-rosto-A-verde-vivo'), capa('escuro', 'CAPA-sem-rosto-B-verde-placa'), capa('claro', 'CAPA-sem-rosto-C-claro-dourado')]
sheet = Image.new('RGB', (3 * 370 + 10, 1440 // 3 * 1 + 20), 'white')
for i, im in enumerate(ims): sheet.paste(im.crop((0, 240, 1080, 1680)).resize((360, 480)), (10 + i * 370, 10))
sheet.save(f'{OUT}/00-sem-rosto-recorte-da-grade.jpg', quality=92); print('ok')
