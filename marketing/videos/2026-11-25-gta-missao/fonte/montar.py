# Vídeo curto (~12s) do leilão do GTA VI, quarta 25/11 20h. Animação própria (sem imagens do jogo, só a foto da caixa à venda).
# Cenas: 1 "GTA VI por R$ 1,97?!" · 2 "MISSÃO DE HOJE" · 3 +R$ 10 (cadastro + seguir) · 4 +R$ 10 por amigo (até 5) · 5 chamada.
import os, subprocess, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
FOT = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/arrem'
TMP = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/gtavid'; os.makedirs(TMP, exist_ok=True)
for f in os.listdir(TMP): os.remove(f'{TMP}/{f}')
MUS = f'{MK}/videos/2026-11-03-quem-posta-e-a-gente/fonte/trilha-C-house-brasileiro.mp3'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H, FPS = 1080, 1920, 30; VE, VM, MENTA, BR, NEON, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (226, 52, 52)
OURO = [(122, 84, 18), (201, 150, 46), (247, 216, 128), (255, 240, 190), (214, 166, 60), (140, 98, 24)]
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def pop(x):   # passa um pouco do tamanho e volta
    x = max(0, min(1, x)); return 1 + 0.18 * math.sin(math.pi * x) if x < 1 else 1
def fundo(cy, c0=(70, 200, 120), c1=(8, 70, 42), ang0=0):
    y, x = np.mgrid[0:H, 0:W]; d1 = np.clip(np.hypot(x - W / 2, y - cy) / 1150, 0, 1)[..., None]
    b = Image.fromarray((np.array(c0) * (1 - d1) + np.array(c1) * d1).astype('uint8')).convert('RGBA'); return b
def raios(cy, ang0, cor=(255, 255, 255, 28)):
    r = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(r)
    for a in range(0, 360, 20):
        a0, a1 = math.radians(a + ang0), math.radians(a + ang0 + 8); L = 1800
        d.polygon([(W / 2, cy), (W / 2 + L * math.cos(a0), cy + L * math.sin(a0)), (W / 2 + L * math.cos(a1), cy + L * math.sin(a1))], fill=cor)
    return r
def gta(w):
    im = Image.open(f'{FOT}/gta0.jpg').convert('RGBA'); g = np.array(im.convert('L')); ys, xs = np.where(g < 245)
    im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
def cola(b, el, cx, cy, esc=1.0, ang=0, alfa=1.0, sh=True):
    if esc <= 0.01 or alfa <= 0: return
    el = el.resize((max(1, int(el.width * esc)), max(1, int(el.height * esc))), Image.BICUBIC)
    if ang: el = el.rotate(ang, Image.BICUBIC, expand=True)
    if alfa < 1: el.putalpha(Image.fromarray((np.array(el.split()[3]) * alfa).astype('uint8')))
    x, y = int(cx - el.width / 2), int(cy - el.height / 2)
    if sh: s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, int(100 * alfa)), (x + 10, y + 18), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
    b.alpha_composite(el, (x, y))
def t_img(t, f, cor, sombra=(4, 30, 18), pad=30):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad
    e = Image.new('RGBA', (w + 10, h + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(e)
    if sombra: d.text((pad - x0 + 7, pad - y0 + 9), t, font=f, fill=sombra)
    d.text((pad - x0, pad - y0), t, font=f, fill=cor); return e
def ouro(t, f):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 40, y1 - y0 + 40
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((20 - x0, 20 - y0), t, font=f, fill=255)
    a = np.zeros((h, w, 3))
    for c in range(3): a[..., c] = np.interp(np.linspace(0, 1, h), np.linspace(0, 1, len(OURO)), [k[c] for k in OURO])[:, None]
    out = Image.new('RGBA', (w + 16, h + 18), (0, 0, 0, 0))
    for i in range(14, 0, -2): out.paste(Image.new('RGBA', (w, h), VE + (255,)), (i, i + 2), m)
    out.paste(Image.fromarray(a.astype('uint8')).convert('RGBA'), (0, 0), m); return out
def pilula(t, f, fu, co, px=40):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); w = d0.textlength(t, font=f); h = int(f.size * 1.7)
    e = Image.new('RGBA', (int(w + 2 * px), h), (0, 0, 0, 0)); d = ImageDraw.Draw(e); d.rounded_rectangle((0, 0, e.width - 1, h - 1), h // 2, fill=fu); d.text((e.width / 2, h / 2), t, font=f, fill=co, anchor='mm'); return e
def moeda(r, txt='+R$ 10'):
    e = Image.new('RGBA', (2 * r + 12, 2 * r + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(e); d.ellipse((8, 12, 2 * r + 8, 2 * r + 12), fill=OURO[0])
    a = np.zeros((2 * r, 2 * r, 3))
    for c in range(3): a[..., c] = np.interp(np.linspace(0, 1, 2 * r), np.linspace(0, 1, 4), [k[c] for k in OURO[1:5]])[:, None]
    m = Image.new('L', (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255); e.paste(Image.fromarray(a.astype('uint8')).convert('RGBA'), (0, 0), m)
    d.ellipse((r * .12, r * .12, r * 1.88, r * 1.88), outline=OURO[0], width=8); d.text((r, r), txt, font=F('Black', int(r * .52)), fill=VE, anchor='mm'); return e
def pessoa(c):
    e = Image.new('RGBA', (150, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(e); d.ellipse((40, 0, 110, 70), fill=c); d.rounded_rectangle((10, 80, 140, 170), 60, fill=c); return e
G = gta(520); G_peq = gta(300)
BG = {k: fundo(*v) for k, v in {'a': (900,), 'b': (800, (30, 108, 66), (6, 40, 24)), 'c': (850, (250, 251, 248), (214, 236, 221)), 'd': (900,)}.items()}
n = 0
def salva(b):
    global n; b.convert('RGB').save(f'{TMP}/f{n:04d}.jpg', quality=90); n += 1
# CENA 1 (0–2.6s): caixa entra girando + "R$ 1,97?!"
for i in range(int(2.6 * FPS)):
    t = i / FPS; b = BG['a'].copy(); b.alpha_composite(raios(900, t * 30))
    cola(b, ouro('GTA VI', F('Black', 170)), W / 2, 330, ease(t / .35), 0)
    cola(b, G, W / 2, 900, ease(t / .45) * pop(t / .6) * (1 + .03 * t), -8 + 10 * ease(t / .6))
    if t > .9: cola(b, t_img('POR R$ 1,97?!', F('Black', 120), BR), W / 2, 1420, pop((t - .9) / .35) * ease((t - .9) / .2), -3)
    if t > 1.5: cola(b, pilula('lance inicial · ao vivo', F('Black', 44), VE, NEON), W / 2, 1580, 1, 0, ease((t - 1.5) / .3))
    salva(b)
# CENA 2 (2.6–5.0s): MISSÃO DE HOJE
for i in range(int(2.4 * FPS)):
    t = i / FPS; b = BG['b'].copy(); b.alpha_composite(raios(800, -t * 25, (255, 255, 255, 18)))
    cola(b, pilula('● MISSÃO DE HOJE', F('Black', 50), VERM, BR), W / 2, 420, ease(t / .25))
    cola(b, t_img('ARREMATAR', F('Black', 150), BR), W / 2 - 600 * (1 - ease(t / .3)), 600)
    cola(b, t_img('O GTA VI', F('Black', 150), NEON), W / 2 + 600 * (1 - ease((t - .15) / .3)), 760)
    cola(b, G_peq, W / 2, 1150, ease((t - .3) / .3), 6)
    if t > .8: cola(b, ouro('HOJE · 20H', F('Black', 130)), W / 2, 1500, pop((t - .8) / .35) * ease((t - .8) / .2))
    salva(b)
# CENA 3 (5.0–7.8s): +R$ 10 no cadastro
for i in range(int(2.8 * FPS)):
    t = i / FPS; b = BG['c'].copy(); b.alpha_composite(raios(850, t * 20, (214, 166, 60, 34)))
    cola(b, t_img('É NOVO AQUI?', F('Black', 110), VE, None), W / 2, 380, ease(t / .3))
    cola(b, moeda(230), W / 2, 790, pop(t / .5) * ease(t / .3), 8 * math.sin(t * 6))
    for k, (tx, y) in enumerate([('1. faz o cadastro', 1160), ('2. segue o @leilaonozapoficial', 1270), ('3. manda o print', 1380)]):
        if t > .7 + k * .35: cola(b, pilula(tx, F('Black', 46), VE, BR), W / 2 + 500 * (1 - ease((t - .7 - k * .35) / .25)), y)
    if t > 1.9: cola(b, t_img('de crédito pra dar lance', F('Black', 54), VM, None), W / 2, 1520, 1, 0, ease((t - 1.9) / .3))
    salva(b)
# CENA 4 (7.8–10.4s): amigos
cores = [(255, 255, 255), MENTA, NEON, (247, 216, 128), (200, 240, 214)]
for i in range(int(2.6 * FPS)):
    t = i / FPS; b = BG['d'].copy(); b.alpha_composite(raios(900, -t * 30))
    cola(b, t_img('CHAMA ATÉ', F('Black', 120), BR), W / 2, 380, ease(t / .25)); cola(b, t_img('5 AMIGOS', F('Black', 150), NEON), W / 2, 540, pop(t / .4) * ease(t / .25))
    for k in range(5):
        tk = t - .3 - k * .15
        if tk > 0: cola(b, pessoa(cores[k]), 150 + k * 195, 860, pop(tk / .3) * ease(tk / .15))
        if tk > .2: cola(b, moeda(62), 150 + k * 195, 1010, ease((tk - .2) / .2), 0)
    if t > 1.4: cola(b, ouro('+R$ 10 POR AMIGO', F('Black', 96)), W / 2, 1300, pop((t - 1.4) / .35) * ease((t - 1.4) / .2))
    if t > 1.8: cola(b, pilula('até R$ 50 em crédito', F('Black', 48), VE, BR), W / 2, 1490, 1, 0, ease((t - 1.8) / .3))
    salva(b)
# CENA 5 (10.4–13.4s): chamada final
for i in range(int(3.0 * FPS)):
    t = i / FPS; b = BG['a'].copy(); b.alpha_composite(raios(820, t * 30))
    cola(b, pilula('● HOJE · 20H · AO VIVO', F('Black', 50), VERM, BR), W / 2, 330, ease(t / .25))
    cola(b, G, W / 2, 800, ease(t / .3) * (1 + .02 * t), -4)
    cola(b, t_img('COMENTA GTA', F('Black', 130), BR), W / 2, 1300, pop(t / .4) * ease(t / .2))
    if t > .5: cola(b, t_img('que eu te mando o link', F('Black', 64), NEON), W / 2, 1440, 1, 0, ease((t - .5) / .3))
    if t > 1.0: cola(b, pilula('crédito só p/ o leilão do GTA VI · liberado após conferência', F('Bold', 28), VE, MENTA, 30), W / 2, 1590, 1, 0, ease((t - 1.0) / .3), sh=False)
    salva(b)
TT = n / FPS
subprocess.run(f'ffmpeg -nostdin -v error -y -framerate {FPS} -i {TMP}/f%04d.jpg -ss 8 -t {TT:.2f} -i "{MUS}" -filter_complex "[1:a]volume=0.8,afade=t=in:d=0.3,afade=t=out:st={TT - 0.8:.2f}:d=0.8[a]" -map 0:v -map "[a]" -c:v libx264 -pix_fmt yuv420p -crf 19 -c:a aac -b:a 160k -shortest -movflags +faststart {OUT}/GTA-missao-de-hoje-13s.mp4', shell=True, check=True)
print('ok', round(TT, 2))
