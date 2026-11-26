# 3 capas novas para o resultado do GTA VI (o feed já tem 2 posts com a caixa grande do jogo → aqui a caixa vira detalhe).
# A = cupom fiscal · B = choque (😱 + etiqueta) em fundo claro · C = "plantão do leilão" estilo manchete. Texto entre y 260 e 1660.
import os, math, random, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = f'{os.path.dirname(AQ)}/capas'
FOT = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/arrem'; MK = '/home/user/Leil-onozaplivoo/marketing'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
MONO = lambda t: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (220, 40, 40)
OURO = [(122, 84, 18), (201, 150, 46), (247, 216, 128), (255, 240, 190), (214, 166, 60), (140, 98, 24)]
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def emoji(e, s_):
    im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((70, 70), e, font=EMO, embedded_color=True, anchor='mm'); im = im.crop(im.getbbox()); return im.resize((s_, int(s_ * im.height / im.width)), Image.LANCZOS)
def ouro(t, f, prof=12):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 40, y1 - y0 + 40
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((20 - x0, 20 - y0), t, font=f, fill=255); a = np.zeros((h, w, 3))
    for c in range(3): a[..., c] = np.interp(np.linspace(0, 1, h), np.linspace(0, 1, len(OURO)), [k[c] for k in OURO])[:, None]
    out = Image.new('RGBA', (w + prof + 4, h + prof + 4), (0, 0, 0, 0))
    for i in range(prof, 0, -2): out.paste(Image.new('RGBA', (w, h), VE + (255,)), (i, i), m)
    out.paste(Image.fromarray(a.astype('uint8')).convert('RGBA'), (0, 0), m); return out
def cola(b, el, cx, cy, ang=0, sh=True, alfa=110):
    if ang: el = el.rotate(ang, Image.BICUBIC, expand=True)
    x, y = int(cx - el.width / 2), int(cy - el.height / 2)
    if sh: s = Image.new('RGBA', b.size); s.paste((0, 0, 0, alfa), (x + 12, y + 22), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(20)))
    b.alpha_composite(el, (x, y))
def gta(w):
    im = Image.open(f'{FOT}/gta0.jpg').convert('RGBA'); g = np.array(im.convert('L')); ys, xs = np.where(g < 245)
    im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
def verde(cy=900):
    y, x = np.mgrid[0:H, 0:W]; d = np.clip(np.hypot(x - W / 2, y - cy) / 1150, 0, 1)[..., None]
    b = Image.fromarray((np.array((36, 140, 84)) * (1 - d) + np.array((8, 56, 34)) * d).astype('uint8')).convert('RGBA'); return b
def pil(d, cx, cy, t, f, fu, co, px=34):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .85, cx + w / 2 + px, cy + f.size * .85), f.size, fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')

# ===== A · CUPOM FISCAL
b = verde(); d = ImageDraw.Draw(b)
d.text((W / 2, 330), 'VOCÊS NÃO VÃO', font=F('Black', 84), fill=BR, anchor='mm'); d.text((W / 2, 425), 'ACREDITAR NISSO', font=F('Black', 84), fill=NEON, anchor='mm')
cw, ch = 700, 1080; c = Image.new('RGBA', (cw, ch + 30), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
pts = [(0, 0), (cw, 0)] + [(cw - x, ch + (18 if (x // 35) % 2 == 0 else 0)) for x in range(0, cw + 1, 35)]
dc.polygon([(0, 0), (cw, 0), (cw, ch)] + [(cw - x, ch + (22 if (x // 35) % 2 else 0)) for x in range(0, cw + 1, 35)] + [(0, ch)], fill=(252, 250, 243))
mono = MONO(34); y = 60
def ln(t, f=mono, cor=(40, 40, 40), al='mm', x=cw / 2):
    global y; dc.text((x, y), t, font=f, fill=cor, anchor=al); y += f.size * 1.35
ln('LEILÃO NO ZAP', MONO(44), VE); ln('CUPOM DO ARREMATE'); ln('25/11 · 20H03 · AO VIVO', MONO(28), (110, 110, 110)); ln('- ' * 17, MONO(28), (150, 150, 150))
g = gta(170); c.alpha_composite(g, (40, int(y))); dc = ImageDraw.Draw(c)
dc.text((240, y + 40), 'JOGO GTA VI', font=MONO(38), fill=(40, 40, 40), anchor='lm'); dc.text((240, y + 95), 'PS5 · NOVO', font=MONO(30), fill=(110, 110, 110), anchor='lm'); y += g.height + 40
ln('- ' * 17, MONO(28), (150, 150, 150))
dc.text((50, y), 'PREÇO NA LOJA', font=mono, fill=(40, 40, 40), anchor='lm'); dc.text((cw - 50, y), 'R$ 338', font=mono, fill=(40, 40, 40), anchor='rm')
dc.line((cw - 200, y + 2, cw - 40, y - 2), fill=VERM, width=6); y += 60
dc.text((50, y), 'LANCE INICIAL', font=mono, fill=(40, 40, 40), anchor='lm'); dc.text((cw - 50, y), 'R$ 1,97', font=mono, fill=(40, 40, 40), anchor='rm'); y += 60
dc.text((50, y), 'LANCES', font=mono, fill=(40, 40, 40), anchor='lm'); dc.text((cw - 50, y), '33', font=mono, fill=(40, 40, 40), anchor='rm'); y += 60
ln('= ' * 17, MONO(28), (150, 150, 150)); dc.text((cw / 2, y + 20), 'SAIU POR', font=MONO(40), fill=VE, anchor='mm'); y += 110
dc.text((cw / 2, y), 'R$ 86,47', font=F('Black', 130), fill=VE, anchor='mm')
cola(b, c, W / 2, 1110, -4)
st = Image.new('RGBA', (360, 150), (0, 0, 0, 0)); ds = ImageDraw.Draw(st); ds.rounded_rectangle((4, 4, 356, 146), 20, outline=VERM, width=10); ds.text((180, 75), 'ARREMATADO', font=F('Black', 50), fill=VERM, anchor='mm')
b.alpha_composite(st.rotate(14, expand=True), (660, 560))
b.convert('RGB').save(f'{OUT}/CAPA-A-cupom.jpg', quality=94)

# ===== B · CHOQUE (fundo claro, 😱 gigante, etiqueta)
b = Image.new('RGBA', (W, H), (250, 251, 247, 255)); d = ImageDraw.Draw(b)
for a in range(0, 360, 15):
    a0, a1 = math.radians(a), math.radians(a + 6); cx, cy = W / 2, 760
    d.polygon([(cx, cy), (cx + 1800 * math.cos(a0), cy + 1800 * math.sin(a0)), (cx + 1800 * math.cos(a1), cy + 1800 * math.sin(a1))], fill=(236, 246, 239))
pil(d, W / 2, 310, 'LEILÃO DE ONTEM', F('Black', 44), VERM, BR)
cola(b, emoji('😱', 440), W / 2, 700, -6, alfa=60)
cola(b, gta(170), 230, 960, -14); cola(b, gta(150), 860, 520, 12)
cola(b, ouro('ONDE JÁ SE VIU', F('Black', 104)), W / 2, 1090); cola(b, ouro('UM PREÇO DESSE?', F('Black', 104)), W / 2, 1215)
e = Image.new('RGBA', (620, 230), (0, 0, 0, 0)); de = ImageDraw.Draw(e); de.polygon([(90, 0), (620, 0), (620, 230), (90, 230), (0, 115)], fill=VE); de.ellipse((40, 100, 70, 130), fill=(250, 251, 247))
de.text((350, 70), 'GTA VI SAIU POR', font=F('Black', 40), fill=NEON, anchor='mm'); de.text((350, 155), 'R$ 86,47', font=F('Black', 104), fill=BR, anchor='mm')
cola(b, e, W / 2 + 20, 1450, 5)
d = ImageDraw.Draw(b); d.text((W / 2, 1610), 'na loja, perto de R$ 338', font=F('Bold', 40), fill=VM, anchor='mm')
b.convert('RGB').save(f'{OUT}/CAPA-B-choque.jpg', quality=94)

# ===== C · PLANTÃO DO LEILÃO (manchete)
b = Image.new('RGBA', (W, H), (246, 241, 228, 255)); d = ImageDraw.Draw(b)
rng = np.random.default_rng(4); a = np.array(b).astype(float); a[..., :3] += rng.normal(0, 4, a[..., :3].shape); b = Image.fromarray(np.clip(a, 0, 255).astype('uint8')); d = ImageDraw.Draw(b)
d.rectangle((0, 250, W, 360), fill=VERM); d.text((60, 305), '● PLANTÃO DO LEILÃO', font=F('Black', 52), fill=BR, anchor='lm'); d.text((W - 60, 305), 'URGENTE', font=F('Black', 44), fill=(255, 225, 225), anchor='rm')
d.text((60, 420), 'LEILÃO NO ZAP · EDIÇÃO DE QUINTA · 26/11', font=F('Bold', 30), fill=(90, 90, 80), anchor='lm'); d.line((60, 455, W - 60, 455), fill=(30, 30, 30), width=4)
for i, t in enumerate(['GTA VI SAI POR', 'R$ 86,47 E', 'NINGUÉM ACREDITA']):
    d.text((60, 560 + i * 125), t, font=F('Black', 100 if i != 1 else 128), fill=VE if i != 1 else VERM, anchor='lm')
d.line((60, 880, W - 60, 880), fill=(30, 30, 30), width=2)
g = gta(330); fo = Image.new('RGBA', (g.width + 30, g.height + 30), (255, 255, 255, 255)); fo.alpha_composite(g, (15, 15)); cola(b, fo, 270, 1180, -3, alfa=70)
d = ImageDraw.Draw(b); x0 = 500
for i, t in enumerate(['Começou em R$ 1,97.', '33 lances de 7 pessoas,', 'tudo ao vivo, até', 'o martelo bater às 20h.', '', 'Na loja, o jogo custa', 'perto de R$ 338.']):
    d.text((x0, 980 + i * 56), t, font=F('Bold' if i < 4 else 'Medium', 40), fill=(40, 40, 40), anchor='lm')
d.rounded_rectangle((60, 1470, W - 60, 1640), 30, fill=VE); d.text((W / 2, 1530), 'ONDE JÁ SE VIU UM PREÇO DESSE?', font=F('Black', 52), fill=NEON, anchor='mm'); d.text((W / 2, 1595), 'aperta o play e vê o fim do leilão', font=F('Bold', 36), fill=BR, anchor='mm')
b.convert('RGB').save(f'{OUT}/CAPA-C-plantao.jpg', quality=94)
# prévia como aparece na grade (recorte 3:4)
ims = [Image.open(f'{OUT}/CAPA-{k}.jpg') for k in ('A-cupom', 'B-choque', 'C-plantao')]
sheet = Image.new('RGB', (3 * 370 + 10, 2 * 0 + 500), 'white')
for i, im in enumerate(ims): sheet.paste(im.crop((0, 240, 1080, 1680)).resize((360, 480)), (10 + i * 370, 10))
sheet.save(f'{OUT}/00-tres-capas-na-grade.jpg', quality=92); print('ok')
