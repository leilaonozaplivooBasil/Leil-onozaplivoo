# Stories de interação (23/11): caixinha de perguntas e enquete do próximo leilão. Verde da placa.
# Deixa espaço livre para a Natália colar a figurinha do Instagram (caixinha / enquete). Sem link, sem %.
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
FOT = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/arrem'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, MENTA, BR, NEON = (10, 61, 38), (214, 236, 221), (255, 255, 255), (63, 208, 126)
def fundo():
    y, x = np.mgrid[0:H, 0:W]; dd = np.clip(np.hypot(x - W / 2, (y - 900) * .85) / 1150, 0, 1) ** 1.2
    a = np.array((30, 108, 66))[None, None] * (1 - dd[..., None]) + np.array((12, 62, 38))[None, None] * dd[..., None]; a += np.random.default_rng(3).normal(0, 1.6, a.shape)
    b = Image.fromarray(np.clip(a, 0, 255).astype('uint8')).convert('RGBA'); r = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(r)
    for i in range(36): yy = 150 + i * 52; d.line((0, yy, W, yy + 40), fill=(255, 255, 255, 12), width=2)
    b.alpha_composite(r); return b
def logo(b, y):
    lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((240, 240)); b.alpha_composite(lg, ((W - lg.width) // 2, y))
def sombra(b, x, y, c):
    s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 90), (x + 8, y + 14, x + c.width + 8, y + c.height + 14), c.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(14))); b.alpha_composite(c, (x, y))
def pil(d, cx, cy, t, f, fu, co, px=30):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .9, cx + w / 2 + px, cy + f.size * .9), f.size, fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
def seta(d, cx, y, cor=NEON):
    d.line((cx, y, cx, y + 60), fill=cor, width=8); d.polygon([(cx - 26, y + 50), (cx + 26, y + 50), (cx, y + 86)], fill=cor)

# 1 · CAIXINHA DE PERGUNTAS
b = fundo(); d = ImageDraw.Draw(b); logo(b, 250); d = ImageDraw.Draw(b)
d.text((W / 2, 430), 'TEM ALGUMA DÚVIDA', font=F('Black', 76), fill=BR, anchor='mm')
d.text((W / 2, 520), 'SOBRE O LEILÃO?', font=F('Black', 76), fill=NEON, anchor='mm')
d.text((W / 2, 610), 'pergunta aqui embaixo que eu respondo', font=F('Medium', 38), fill=MENTA, anchor='mm')
seta(d, W / 2, 660)
# (espaço livre de 800 a 1250 para a figurinha "Perguntas")
d.text((W / 2, 1330), 'as perguntas que mais chegam:', font=F('Bold', 32), fill=MENTA, anchor='mm')
for i, t in enumerate(['Como eu dou um lance?', 'É seguro?', 'Como recebo o produto?']):
    pil(d, W / 2, 1410 + i * 84, t, F('Bold', 34), BR, VE, 34)
mas = Image.open(f'{MK}/marca/leiloeiro-martelo-sem-fundo.png').convert('RGBA'); mas = mas.crop(mas.getbbox()); mas.thumbnail((230, 300))
b.alpha_composite(mas, (W - mas.width - 30, 1660 - mas.height))
b.convert('RGB').save(f'{OUT}/STORY-caixinha-duvidas.jpg', quality=94)

# 2 · ENQUETE
def foto(p):
    im = Image.open(p).convert('RGBA'); g = np.array(im.convert('L')); ys, xs = np.where(g < 245)
    return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
def cardp(path, letra, nome, w=300, h=430):
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=255)
    base = Image.new('RGBA', (w, h), BR + (255,)); d = ImageDraw.Draw(base)
    im = foto(path); aw, ah = w - 40, h - 150; k = min(aw / im.width, ah / im.height); im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    base.alpha_composite(im, ((w - im.width) // 2, 30 + (ah - im.height) // 2)); d = ImageDraw.Draw(base)
    d.rectangle((0, h - 100, w, h), fill=VE); d.text((w / 2, h - 50), nome, font=F('Black', 40), fill=BR, anchor='mm')
    d.ellipse((14, 14, 74, 74), fill=NEON); d.text((44, 44), letra, font=F('Black', 38), fill=VE, anchor='mm')
    c.paste(base, (0, 0), m); return c
b = fundo(); d = ImageDraw.Draw(b); logo(b, 250); d = ImageDraw.Draw(b)
d.text((W / 2, 430), 'QUAL VOCÊ QUER', font=F('Black', 80), fill=BR, anchor='mm')
d.text((W / 2, 520), 'NO PRÓXIMO LEILÃO?', font=F('Black', 72), fill=NEON, anchor='mm')
ps = [(f'{MK}/semana-2026-11-16/sabado-21-11-pcx/fonte/fotos/pcx-plataforma-lado.webp', 'A', 'MOTO'), (f'{FOT}/gta0.jpg', 'B', 'GTA VI'), (f'{FOT}/iphone18.src', 'C', 'iPHONE')]
for i, (p, l, n) in enumerate(ps): sombra(b, 45 + i * 335, 610, cardp(p, l, n))
d = ImageDraw.Draw(b)
d.text((W / 2, 1110), 'vota aqui embaixo', font=F('Bold', 40), fill=MENTA, anchor='mm'); seta(d, W / 2, 1150)
# (espaço livre de 1260 a 1640 para a figurinha "Enquete")
b.convert('RGB').save(f'{OUT}/STORY-enquete-proximo-leilao.jpg', quality=94)
print('ok')
