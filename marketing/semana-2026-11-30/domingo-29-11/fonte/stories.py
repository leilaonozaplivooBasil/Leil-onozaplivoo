# Stories de domingo 29/11 — 4 ideias diferentes: (1) carga nova + caixinha, (2) enquete móveis x eletro,
# (3) cupom "resumo da semana" com os arremates reais, (4) placa da PCX "faltam 6 dias". Sem nome de cliente, sem %, sem link.
import os, numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
MONO = lambda t: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', t)
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (226, 52, 52)
OURO = [(122, 84, 18), (201, 150, 46), (247, 216, 128), (255, 240, 190), (214, 166, 60), (140, 98, 24)]
LOGO = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); LOGO.thumbnail((230, 90))
FT = f'{MK}/semana-2026-11-16/sabado-21-11-pcx/fonte/fotos'
def emoji(e, s):
    im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((70, 70), e, font=EMO, embedded_color=True, anchor='mm'); im = im.crop(im.getbbox()); return im.resize((s, int(s * im.height / im.width)), Image.LANCZOS)
def fundo(c1=(40, 150, 90), c2=(6, 46, 28), cy=700):
    y, x = np.mgrid[0:H, 0:W]; d = np.clip(np.hypot(x - W / 2, y - cy) / 1300, 0, 1)[..., None]
    return Image.fromarray((np.array(c1) * (1 - d) + np.array(c2) * d).astype('uint8')).convert('RGBA')
def ouro(t, f):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 40, y1 - y0 + 40
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((20 - x0, 20 - y0), t, font=f, fill=255); a = np.zeros((h, w, 3))
    for c in range(3): a[..., c] = np.interp(np.linspace(0, 1, h), np.linspace(0, 1, len(OURO)), [k[c] for k in OURO])[:, None]
    o = Image.new('RGBA', (w + 14, h + 16), (0, 0, 0, 0))
    for i in range(12, 0, -2): o.paste(Image.new('RGBA', (w, h), (4, 30, 18, 255)), (i, i + 2), m)
    o.paste(Image.fromarray(a.astype('uint8')).convert('RGBA'), (0, 0), m); return o
def cola(b, el, cx, cy, ang=0, sh=True):
    if ang: el = el.rotate(ang, Image.BICUBIC, expand=True)
    x, y = int(cx - el.width / 2), int(cy - el.height / 2)
    if sh: s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 120), (x + 10, y + 16), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(18)))
    b.alpha_composite(el, (x, y))
def pil(d, cx, cy, t, f, fu, co, px=34):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .85, cx + w / 2 + px, cy + f.size * .85), int(f.size), fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
def logo(b, y=1690): b.alpha_composite(LOGO, ((W - LOGO.width) // 2, y))
def salva(b, n): b.convert('RGB').save(f'{OUT}/{n}.jpg', quality=94); print('ok', n)

# 1 · CARGA NOVA + caixinha (foto real do galpão, sem etiqueta legível)
fr = f'/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/ipc/carga_bg.jpg'
subprocess.run(f'ffmpeg -v error -y -ss 13 -i {MK}/videos/2026-11-25-chegou-carga-nova/CHEGOU-CARGA-NOVA.mp4 -frames:v 1 -vf "crop=720:1280:180:0,scale=1080:1920" {fr}', shell=True, check=True)
b = Image.open(fr).convert('RGBA').resize((W, H)).filter(ImageFilter.GaussianBlur(3))
g = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(g)
for y in range(H): gd.line([(0, y), (W, y)], fill=VE + (int(235 - 120 * np.sin(np.pi * y / H)),))
b.alpha_composite(g); d = ImageDraw.Draw(b)
pil(d, W / 2, 330, '● DIRETO DO GALPÃO', F('Black', 40), VERM, BR)
cola(b, ouro('CHEGOU', F('Black', 170)), W / 2, 500, sh=False); cola(b, ouro('CARGA NOVA', F('Black', 140)), W / 2, 670, sh=False)
d = ImageDraw.Draw(b); d.text((W / 2, 800), 'final de ano chegando… rô, rô, rô!', font=F('Bold', 46), fill=MENTA, anchor='mm')
d.rounded_rectangle((110, 960, W - 110, 1380), 48, fill=BR)
d.text((W / 2, 1050), 'O QUE VOCÊ QUER', font=F('Black', 64), fill=VE, anchor='mm'); d.text((W / 2, 1130), 'NO PRÓXIMO LEILÃO?', font=F('Black', 64), fill=VM, anchor='mm')
d.rounded_rectangle((170, 1200, W - 170, 1320), 30, outline=MENTA, width=5); d.text((W / 2, 1260), 'coloque a caixinha aqui', font=F('Bold', 34), fill=(150, 175, 160), anchor='mm')
logo(b); salva(b, 'STORY-1-chegou-carga-nova')

# 2 · ENQUETE: móveis x eletro (tela dividida)
b = Image.new('RGBA', (W, H), BR); d = ImageDraw.Draw(b)
d.rectangle((0, 0, W, H // 2), fill=VM); d.rectangle((0, H // 2, W, H), fill=VE)
pil(d, W / 2, 300, 'ENQUETE DE DOMINGO', F('Black', 40), BR, VE)
d.text((W / 2, 410), 'Qual leilão você', font=F('Black', 76), fill=BR, anchor='mm'); d.text((W / 2, 500), 'quer ver primeiro?', font=F('Black', 76), fill=NEON, anchor='mm')
cola(b, emoji('🛋️', 230), W / 2, 680, -6); d = ImageDraw.Draw(b); d.text((W / 2, 825), 'MÓVEIS', font=F('Black', 96), fill=BR, anchor='mm')
d.ellipse((W / 2 - 75, H / 2 - 75, W / 2 + 75, H / 2 + 75), fill=BR, outline=NEON, width=8); d.text((W / 2, H / 2 + 4), 'OU', font=F('Black', 56), fill=VE, anchor='mm')
gel = Image.new('RGBA', (150, 230), (0, 0, 0, 0)); dg = ImageDraw.Draw(gel); dg.rounded_rectangle((0, 0, 149, 229), 22, fill=BR); dg.line([(8, 80), (141, 80)], fill=(190, 205, 196), width=6)
dg.rounded_rectangle((118, 22, 128, 62), 5, fill=(150, 170, 160)); dg.rounded_rectangle((118, 100, 128, 160), 5, fill=(150, 170, 160))
cola(b, gel, W / 2, 1170, 6); d = ImageDraw.Draw(b); d.text((W / 2, 1350), 'ELETRO', font=F('Black', 96), fill=BR, anchor='mm')
d.text((W / 2, 1425), 'geladeira, fogão, máquina…', font=F('Bold', 40), fill=MENTA, anchor='mm')
d.rounded_rectangle((170, 1490, W - 170, 1610), 30, outline=(60, 120, 90), width=5); d.text((W / 2, 1550), 'coloque a enquete aqui', font=F('Bold', 34), fill=(120, 170, 140), anchor='mm')
logo(b, 1700); salva(b, 'STORY-2-enquete-moveis-ou-eletro')

# 3 · CUPOM "resumo da semana" (arremates reais da semana)
b = fundo(); d = ImageDraw.Draw(b)
cola(b, ouro('A SEMANA', F('Black', 130)), W / 2, 330, sh=False); cola(b, ouro('NO LEILÃO', F('Black', 120)), W / 2, 470, sh=False)
cup = Image.new('RGBA', (820, 1080), (0, 0, 0, 0)); dc = ImageDraw.Draw(cup)
dc.rectangle((0, 0, 820, 1055), fill=(252, 250, 242))
for x in range(0, 820, 40): dc.polygon([(x, 1055), (x + 20, 1080), (x + 40, 1055)], fill=(252, 250, 242))
M = MONO; tx = (40, 40, 40)
dc.text((410, 70), 'LEILÃO NO ZAP', font=M(46), fill=tx, anchor='mm'); dc.text((410, 125), 'CUPOM DA SEMANA · 23 a 29/11', font=M(28), fill=(90, 90, 90), anchor='mm')
dc.line([(40, 170), (780, 170)], fill=(120, 120, 120), width=3)
linhas = [('QUA 25/11', 'GTA VI', 'R$ 86,47'), ('SÁB 28/11', 'iPHONE 18 PRO MAX', 'R$ 7.237')]
y = 230
for dia, item, val in linhas:
    dc.text((40, y), dia, font=M(30), fill=(90, 90, 90), anchor='lm'); dc.text((40, y + 55), item, font=M(42), fill=tx, anchor='lm'); dc.text((780, y + 55), val, font=M(42), fill=tx, anchor='rm')
    dc.text((40, y + 105), 'ARREMATADO ✓', font=M(30), fill=VM, anchor='lm'); y += 190
dc.text((40, y), 'SÁB 28/11 · 84 LANCES AO VIVO', font=M(30), fill=(90, 90, 90), anchor='lm'); y += 80
dc.line([(40, y), (780, y)], fill=(120, 120, 120), width=3); y += 60
dc.text((40, y), 'PRÓXIMO', font=M(42), fill=tx, anchor='lm'); dc.text((780, y), 'SÁB 05/12', font=M(42), fill=VERM, anchor='rm'); y += 60
dc.text((40, y), 'HONDA PCX 160', font=M(42), fill=tx, anchor='lm'); dc.text((780, y), '20H', font=M(42), fill=VERM, anchor='rm'); y += 90
dc.text((410, y), '* O PRÓXIMO DONO PODE SER VOCÊ *', font=M(30), fill=tx, anchor='mm')
for i in range(48): dc.rectangle((120 + i * 12, 960, 120 + i * 12 + (4 if i % 3 else 8), 1010), fill=tx)
cola(b, cup, W / 2, 1130, -2)
logo(b, 1700); salva(b, 'STORY-3-cupom-da-semana')

# 4 · PCX: placa "FALTAM 6 DIAS"
b = fundo((40, 150, 90), (6, 46, 28), 950); d = ImageDraw.Draw(b)
pil(d, W / 2, 300, '● SÁBADO 05/12 · 20H · AO VIVO', F('Black', 40), VERM, BR)
cola(b, ouro('HONDA PCX 160', F('Black', 100)), W / 2, 440, sh=False)
L = Image.open(f'{FT}/pcx-plataforma-lado.webp').convert('RGBA'); L = L.crop(L.getbbox()); L = L.resize((900, int(L.height * 900 / L.width)), Image.LANCZOS)
cola(b, L, W / 2, 860)
pl = Image.new('RGBA', (820, 270), (0, 0, 0, 0)); dp = ImageDraw.Draw(pl)
dp.rounded_rectangle((0, 0, 819, 269), 26, fill=BR, outline=(40, 40, 40), width=8); dp.rounded_rectangle((8, 8, 811, 78), 18, fill=VM)
dp.text((410, 43), 'LEILÃO NO ZAP', font=F('Black', 40), fill=BR, anchor='mm'); dp.text((60, 43), 'BR', font=F('Black', 30), fill=BR, anchor='mm')
dp.text((410, 175), 'FALTAM 6', font=MONO(118), fill=(25, 25, 25), anchor='mm')
cola(b, pl, W / 2, 1290, -3); d = ImageDraw.Draw(b)
d.text((W / 2, 1450), 'DIAS', font=F('Black', 80), fill=BR, anchor='mm')
pil(d, W / 2, 1580, 'lance inicial de R$ 497', F('Black', 50), BR, VE, 40)
logo(b, 1680); salva(b, 'STORY-4-pcx-faltam-6-dias')
