# Contagem do iPhone 18 v3 — CADA ARTE UMA IDEIA (método do PROMPT-DESIGNER-SENIOR.md):
# amanhã = folha de calendário · hoje = caixa abrindo · 12h = ampulheta · 16h = bateria · 18h30 = linha de chegada
# 19h30 = cartão de embarque (última chamada) · 19h50 = placar digital gigante. Uso: contagem_v3.py [lance]
import os, sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); MK = '/home/user/Leil-onozaplivoo/marketing'; OUT = f'{AQ}/contagem-v3'
S = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/ip18'
LANCE = sys.argv[1] if len(sys.argv) > 1 else '197'; ROT = 'LANCE INICIAL' if LANCE == '197' else 'LANCE AGORA'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
MONO = lambda t: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (226, 52, 52)
OURO = [(122, 84, 18), (201, 150, 46), (247, 216, 128), (255, 240, 190), (214, 166, 60), (140, 98, 24)]
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def emoji(e, s_):
    im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((70, 70), e, font=EMO, embedded_color=True, anchor='mm'); im = im.crop(im.getbbox()); return im.resize((s_, int(s_ * im.height / im.width)), Image.LANCZOS)
def grad(w, h, cores, horiz=False):
    n = w if horiz else h; a = np.zeros((h, w, 3))
    for c in range(3):
        col = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(cores)), [k[c] for k in cores]); a[..., c] = col[None, :] if horiz else col[:, None]
    return Image.fromarray(a.astype('uint8')).convert('RGBA')
def ouro(t, f, prof=12):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 40, y1 - y0 + 40
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((20 - x0, 20 - y0), t, font=f, fill=255)
    out = Image.new('RGBA', (w + prof + 4, h + prof + 4), (0, 0, 0, 0))
    for i in range(prof, 0, -2): out.paste(Image.new('RGBA', (w, h), (4, 30, 18, 255)), (i, i), m)
    out.paste(grad(w, h, OURO), (0, 0), m); return out
def cola(b, el, cx, cy, ang=0, sh=True, alfa=120):
    if ang: el = el.rotate(ang, Image.BICUBIC, expand=True)
    x, y = int(cx - el.width / 2), int(cy - el.height / 2)
    if sh: s = Image.new('RGBA', b.size); s.paste((0, 0, 0, alfa), (x + 12, y + 24), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(22)))
    b.alpha_composite(el, (x, y))
def pil(d, cx, cy, t, f, fu, co, px=34):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .85, cx + w / 2 + px, cy + f.size * .85), f.size, fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
def radial(c0, c1, cy=900, rr=1200):
    y, x = np.mgrid[0:H, 0:W]; d = np.clip(np.hypot(x - W / 2, y - cy) / rr, 0, 1)[..., None]; return Image.fromarray((np.array(c0) * (1 - d) + np.array(c1) * d).astype('uint8')).convert('RGBA')
def iphone(larg, halo=True):
    im = Image.open(f'{S}/ip_preto.webp').convert('RGBA'); a = np.array(im).astype(float); lum = a[..., :3].mean(2); a[..., 3] = np.clip((246 - lum) / 14, 0, 1) * 255
    im = Image.fromarray(a.astype('uint8')); im = im.crop(im.getbbox()); im = im.resize((larg, int(im.height * larg / im.width)), Image.LANCZOS)
    if not halo: return im
    P = 200; h = Image.new('RGBA', (im.width + 2 * P, im.height + 2 * P), (0, 0, 0, 0)); ImageDraw.Draw(h).ellipse((P - 50, P - 30, P + im.width + 50, P + im.height + 30), fill=(255, 255, 255, 150))
    o = h.filter(ImageFilter.GaussianBlur(60)); o.alpha_composite(im, (P, P)); return o
def logo(b, y, larg=200, fundo=VE):
    lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((larg, larg)); x = (W - lg.width) // 2
    ImageDraw.Draw(b).rounded_rectangle((x - 22, y - 12, x + lg.width + 22, y + lg.height + 12), 30, fill=fundo); b.alpha_composite(lg, (x, y))
def cta(b, y=1640, fundo=VE, cor=NEON):
    d = ImageDraw.Draw(b); pil(d, W / 2, y, 'responde EU QUERO que eu te mando o link', F('Black', 36), fundo, cor, 36)
def salva(b, n): b.convert('RGB').save(f'{OUT}/STORY-{n}.jpg', quality=94); print('ok', n)
PRECO = f'R$ {LANCE}'

# 1 · AMANHÃ — folha de calendário destacável
b = radial((52, 170, 100), (8, 60, 36)); d = ImageDraw.Draw(b); logo(b, 230)
cal = Image.new('RGBA', (720, 860), (0, 0, 0, 0)); dc = ImageDraw.Draw(cal)
dc.rounded_rectangle((0, 40, 719, 859), 50, fill=(252, 250, 244)); dc.rounded_rectangle((0, 40, 719, 250), 50, fill=VERM); dc.rectangle((0, 180, 719, 250), fill=VERM)
for x in (170, 550): dc.rounded_rectangle((x - 18, 0, x + 18, 90), 18, fill=(70, 70, 70))
dc.text((360, 150), 'NOVEMBRO', font=F('Black', 72), fill=BR, anchor='mm'); dc.text((360, 470), '28', font=F('Black', 330), fill=VE, anchor='mm'); dc.text((50, 690), 'SÁBADO', font=F('Black', 76), fill=VM, anchor='lm')
dc.ellipse((470, 560, 690, 780), outline=VERM, width=12); dc.text((580, 670), '20H', font=F('Black', 70), fill=VERM, anchor='mm')
for i in range(0, 720, 30): dc.line((i, 818, i + 15, 818), fill=(200, 200, 190), width=3)
cola(b, cal, W / 2 + 40, 830, -4)
cola(b, iphone(250), 170, 1180, -12, sh=False)
d = ImageDraw.Draw(b); d.text((W / 2, 1360), 'MARCA AÍ:', font=F('Black', 60), fill=MENTA, anchor='mm')
cola(b, ouro('iPHONE 18 PRO MAX', F('Black', 92)), W / 2, 1460, sh=False); d = ImageDraw.Draw(b); d.text((W / 2, 1560), f'{ROT.lower()} de {PRECO} · ao vivo no site', font=F('Bold', 38), fill=BR, anchor='mm')
cta(b, 1660); salva(b, 'amanha-calendario')

# 2 · HOJE (8h30) — a caixa abrindo com luz saindo
b = radial((40, 150, 88), (6, 44, 26), cy=1050); d = ImageDraw.Draw(b)
r = Image.new('RGBA', (W, H)); dr = ImageDraw.Draw(r)
for a in range(-80, 81, 8):
    t = math.radians(-90 + a); dr.polygon([(W / 2, 1150), (W / 2 + 1500 * math.cos(t - .035), 1150 + 1500 * math.sin(t - .035)), (W / 2 + 1500 * math.cos(t + .035), 1150 + 1500 * math.sin(t + .035))], fill=(255, 245, 200, 40))
b.alpha_composite(r.filter(ImageFilter.GaussianBlur(6)))
cola(b, iphone(420), W / 2, 760, -6, sh=False)
cx = Image.new('RGBA', (640, 460), (0, 0, 0, 0)); dcx = ImageDraw.Draw(cx); dcx.polygon([(40, 0), (600, 0), (640, 460), (0, 460)], fill=(245, 245, 242)); dcx.polygon([(40, 0), (600, 0), (580, 60), (60, 60)], fill=(225, 228, 224))
dcx.text((320, 250), 'iPhone 18 Pro Max', font=F('Bold', 46), fill=(60, 60, 60), anchor='mm')
cola(b, cx, W / 2, 1290)
d = ImageDraw.Draw(b); cola(b, ouro('É HOJE!', F('Black', 200)), W / 2, 260, sh=False)
d = ImageDraw.Draw(b); pil(d, W / 2, 1600, f'20H · AO VIVO · {ROT.lower()} {PRECO}', F('Black', 40), BR, VE, 34); cta(b, 1720, VE, NEON); salva(b, 'hoje-caixa')

# 3 · 12H — ampulheta (faltam 8h)
b = Image.new('RGBA', (W, H), MENTA + (255,)); d = ImageDraw.Draw(b)
for i in range(-10, 40): d.line((i * 80, 0, i * 80 - H * .45, H), fill=(200, 228, 210), width=6)
d.text((W / 2, 300), 'FALTAM', font=F('Black', 110), fill=VE, anchor='mm'); d.text((W / 2, 470), '8 HORAS', font=F('Black', 190), fill=VM, anchor='mm')
am = Image.new('RGBA', (520, 760), (0, 0, 0, 0)); da = ImageDraw.Draw(am)
da.rounded_rectangle((0, 0, 519, 50), 20, fill=VE); da.rounded_rectangle((0, 710, 519, 759), 20, fill=VE)
vid = [(60, 50), (460, 50), (290, 380), (460, 710), (60, 710), (230, 380)]; da.polygon(vid, fill=(255, 255, 255, 120)); da.line(vid + [vid[0]], fill=VE, width=10)
da.polygon([(120, 110), (400, 110), (275, 340), (245, 340)], fill=OURO[2]); da.polygon([(255, 390), (265, 390), (265, 700), (255, 700)], fill=OURO[1]); da.polygon([(170, 700), (350, 700), (260, 620)], fill=OURO[1])
cola(b, am, 330, 1050, -6)
cola(b, iphone(300), 790, 1080, 8, sh=False)
d = ImageDraw.Draw(b); d.rounded_rectangle((110, 1470, W - 110, 1610), 40, fill=VE); d.text((W / 2, 1515), 'iPHONE 18 PRO MAX · 20H', font=F('Black', 46), fill=NEON, anchor='mm'); d.text((W / 2, 1575), f'{ROT.lower()} {PRECO} · ainda dá tempo', font=F('Bold', 36), fill=BR, anchor='mm')
cta(b, 1700); salva(b, '12h-ampulheta')

# 4 · 16H — bateria acabando (faltam 4h)
b = radial((30, 120, 72), (6, 40, 24), cy=850); d = ImageDraw.Draw(b)
d.text((W / 2, 300), 'A BATERIA', font=F('Black', 110), fill=BR, anchor='mm'); d.text((W / 2, 420), 'DA ESPERA TÁ', font=F('Black', 96), fill=BR, anchor='mm'); d.text((W / 2, 530), 'ACABANDO', font=F('Black', 120), fill=NEON, anchor='mm')
bat = Image.new('RGBA', (820, 380), (0, 0, 0, 0)); dbt = ImageDraw.Draw(bat); dbt.rounded_rectangle((0, 0, 760, 379), 70, outline=BR, width=22); dbt.rounded_rectangle((770, 120, 819, 260), 20, fill=BR)
for i in range(4): dbt.rounded_rectangle((50 + i * 172, 50, 50 + i * 172 + 150, 329), 26, fill=NEON if i < 1 else (255, 255, 255, 40))
dbt.text((620, 190), '3H', font=F('Black', 150), fill=BR, anchor='mm')
g = Image.new('RGBA', (W, H)); g.alpha_composite(bat, ((W - 820) // 2, 700)); b.alpha_composite(g.filter(ImageFilter.GaussianBlur(24))); b.alpha_composite(bat, ((W - 820) // 2, 700))
cola(b, iphone(300), W / 2, 1310, -6, sh=False)
d = ImageDraw.Draw(b); pil(d, W / 2, 1560, f'iPHONE 18 PRO MAX · 20H · {PRECO}', F('Black', 40), BR, VE, 34); cta(b, 1680); salva(b, '16h-bateria')

# 5 · 18H30 — linha de chegada (reta final)
b = radial((60, 180, 110), (10, 70, 40), cy=1100); d = ImageDraw.Draw(b)
d.polygon([(W / 2 - 60, 900), (W / 2 + 60, 900), (W + 300, H), (-300, H)], fill=(40, 60, 50))
for k in range(8):
    y0 = 920 + k ** 1.9 * 18; y1 = y0 + 12 + k * 6; xw = 10 + k * 6; d.polygon([(W / 2 - xw, y0), (W / 2 + xw, y0), (W / 2 + xw * 1.1, y1), (W / 2 - xw * 1.1, y1)], fill=BR)
fx = Image.new('RGBA', (1000, 140), (0, 0, 0, 0)); dfx = ImageDraw.Draw(fx)
for i in range(25):
    for j in range(3): dfx.rectangle((i * 40, j * 46, i * 40 + 40, j * 46 + 46), fill=BR if (i + j) % 2 == 0 else VE)
cola(b, fx, W / 2, 820, -3)
d = ImageDraw.Draw(b); cola(b, ouro('RETA FINAL', F('Black', 150)), W / 2, 330, sh=False); d = ImageDraw.Draw(b)
d.text((W / 2, 470), 'falta 1h30 pro martelo bater', font=F('Black', 60), fill=BR, anchor='mm')
cola(b, iphone(220), W / 2, 680, 0, sh=False)
d = ImageDraw.Draw(b); d.rounded_rectangle((120, 1380, W - 120, 1540), 40, fill=BR); d.text((W / 2, 1430), 'iPHONE 18 PRO MAX', font=F('Black', 58), fill=VE, anchor='mm'); d.text((W / 2, 1500), f'20h · {ROT.lower()} {PRECO}', font=F('Bold', 38), fill=VM, anchor='mm')
cta(b, 1640); salva(b, '18h30-chegada')

# 6 · 19H30 — cartão de embarque: última chamada
b = radial((214, 236, 221), (150, 200, 168), cy=900, rr=1400); d = ImageDraw.Draw(b)
d.text((W / 2, 290), 'ÚLTIMA', font=F('Black', 140), fill=VE, anchor='mm'); d.text((W / 2, 430), 'CHAMADA', font=F('Black', 140), fill=VERM, anchor='mm')
cp = Image.new('RGBA', (880, 900), (0, 0, 0, 0)); dp = ImageDraw.Draw(cp); dp.rounded_rectangle((0, 0, 879, 899), 50, fill=BR); dp.rounded_rectangle((0, 0, 879, 160), 50, fill=VE); dp.rectangle((0, 110, 879, 160), fill=VE)
dp.text((50, 80), 'CARTÃO DE EMBARQUE', font=F('Black', 44), fill=NEON, anchor='lm'); dp.text((830, 80), '✈', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 56), fill=BR, anchor='rm')
def campo(x, y, r, v, fv=58, cor=VE): dp.text((x, y), r, font=F('Bold', 28), fill=(120, 130, 125), anchor='lm'); dp.text((x, y + 55), v, font=F('Black', fv), fill=cor, anchor='lm')
campo(50, 220, 'DESTINO', 'iPHONE 18 PRO MAX', 62); campo(50, 360, 'EMBARQUE', '20:00', 80, VERM); campo(480, 360, 'PORTÃO', 'LEILÃO NO ZAP', 50)
campo(50, 500, 'PASSAGEM', f'{PRECO} ({ROT.lower()})', 54); campo(50, 640, 'DATA', 'SÁB · 28/11', 54)
for i in range(30, 850, 26): dp.line((i, 780, i + 13, 780), fill=(190, 200, 195), width=4)
for i in range(60, 820, 14): dp.rectangle((i, 810, i + (8 if i % 28 else 4), 870), fill=(40, 40, 40))
cola(b, cp, W / 2, 1060, -3)
cta(b, 1640, VE, NEON); d = ImageDraw.Draw(b); d.text((W / 2, 1560), 'faltam 30 minutos · o portão fecha às 20h', font=F('Black', 38), fill=VE, anchor='mm'); salva(b, '19h30-embarque')

# 7 · 19H50 — placar digital gigante
b = radial((20, 90, 52), (4, 30, 18), cy=900); d = ImageDraw.Draw(b)
pil(d, W / 2, 300, '● AO VIVO EM 10 MINUTOS', F('Black', 46), VERM, BR)
pl = Image.new('RGBA', (980, 400), (0, 0, 0, 0)); dpl = ImageDraw.Draw(pl); dpl.rounded_rectangle((0, 0, 979, 399), 50, fill=(8, 40, 24), outline=NEON, width=8)
fd = MONO(230); dpl.text((490, 205), '10:00', font=fd, fill=NEON, anchor='mm')
gl = Image.new('RGBA', (W, H)); gl.alpha_composite(pl, (50, 480)); b.alpha_composite(gl.filter(ImageFilter.GaussianBlur(30))); b.alpha_composite(pl, (50, 480))
d = ImageDraw.Draw(b); d.text((W / 2, 930), 'MINUTOS PRO MARTELO BATER', font=F('Black', 52), fill=BR, anchor='mm')
cola(b, iphone(330), W / 2, 1220, -6, sh=False)
cola(b, ouro('É AGORA!', F('Black', 150)), W / 2, 1520, sh=False)
d = ImageDraw.Draw(b); pil(d, W / 2, 1660, f'iPHONE 18 PRO MAX · {ROT.lower()} {PRECO}', F('Black', 38), BR, VE, 34)
salva(b, '19h50-placar')
