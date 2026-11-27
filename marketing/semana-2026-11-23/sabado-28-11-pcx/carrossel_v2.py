# Carrossel PCX 28/11 v2 — conceito NOVO: "ATÉ ONDE VAI O PONTEIRO?" (velocímetro da moto = preço subindo no leilão).
# Persuasão: curiosidade (até onde vai?), ancoragem (a última foi a R$ 10.667), recomeço (amanhã volta pra R$ 497),
# identidade/desafio (você segura o ponteiro?). Pronto para impulsionar: sem "comenta", sem preço de loja/%, sem exagero.
import os, sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = os.path.dirname(os.path.abspath(__file__)); MK = '/home/user/Leil-onozaplivoo/marketing'; FT = f'{MK}/semana-2026-11-16/sabado-21-11-pcx/fonte/fotos'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1350; N = 4
VE, VM, MENTA, BR, NEON, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (232, 70, 60)
OURO = [(122, 84, 18), (201, 150, 46), (247, 216, 128), (255, 240, 190), (214, 166, 60), (140, 98, 24)]
LADO = Image.open(f'{FT}/pcx-plataforma-lado.webp').convert('RGBA'); LADO = LADO.crop(LADO.getbbox())
FRENTE = Image.open(f'{FT}/pcx-plataforma-frente.png').convert('RGBA'); FRENTE = FRENTE.crop(FRENTE.getbbox())
def fundo(cy=700):
    y, x = np.mgrid[0:H, 0:W]; d = np.clip(np.hypot(x - W / 2, y - cy) / 1000, 0, 1)[..., None] ** 1.1
    a = np.array((28, 102, 62)) * (1 - d) + np.array((5, 34, 20)) * d; a += np.random.default_rng(2).normal(0, 1.4, a.shape)
    b = Image.fromarray(np.clip(a, 0, 255).astype('uint8')).convert('RGBA'); r = Image.new('RGBA', (W, H)); dr = ImageDraw.Draw(r)
    for i in range(0, W + H, 46): dr.line((i, 0, i - H, H), fill=(255, 255, 255, 7), width=2)   # "velocidade" diagonal
    b.alpha_composite(r); return b
def ouro(t, f):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 40, y1 - y0 + 40
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((20 - x0, 20 - y0), t, font=f, fill=255); a = np.zeros((h, w, 3))
    for c in range(3): a[..., c] = np.interp(np.linspace(0, 1, h), np.linspace(0, 1, len(OURO)), [k[c] for k in OURO])[:, None]
    out = Image.new('RGBA', (w + 14, h + 16), (0, 0, 0, 0))
    for i in range(12, 0, -2): out.paste(Image.new('RGBA', (w, h), (4, 30, 18, 255)), (i, i + 2), m)
    out.paste(Image.fromarray(a.astype('uint8')).convert('RGBA'), (0, 0), m); return out
def cola(b, el, cx, cy, ang=0, sh=True):
    if ang: el = el.rotate(ang, Image.BICUBIC, expand=True)
    x, y = int(cx - el.width / 2), int(cy - el.height / 2)
    if sh: s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 120), (x + 10, y + 20), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(18)))
    b.alpha_composite(el, (x, y))
def pil(d, cx, cy, t, f, fu, co, px=32):
    w = d.textlength(t, font=f); h = f.size * 1.7; d.rounded_rectangle((cx - w / 2 - px, cy - h / 2, cx + w / 2 + px, cy + h / 2), h / 2, fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
def pag(d, n): d.text((W - 56, 56), f'{n}/{N}', font=F('Bold', 30), fill=MENTA, anchor='rm')
def gauge(b, cx, cy, r, frac, rotulos, cor_valor=NEON, mostra='?'):
    """velocímetro: arco de 210° a -30°; frac 0..1 = posição do ponteiro"""
    a0, a1 = 210, -30; ang = lambda f: math.radians(a0 + (a1 - a0) * f)
    g = Image.new('RGBA', (W, H)); dg = ImageDraw.Draw(g)
    dg.arc((cx - r, cy - r, cx + r, cy + r), -a0, -a1, fill=(255, 255, 255, 40), width=34)
    dg.arc((cx - r, cy - r, cx + r, cy + r), -a0, -(a0 + (a1 - a0) * frac), fill=cor_valor + (255,), width=34)
    b.alpha_composite(g.filter(ImageFilter.GaussianBlur(16))); b.alpha_composite(g); d = ImageDraw.Draw(b)
    for k in range(0, 41):   # marquinhas
        f = k / 40; a = ang(f); r1 = r - 46; r2 = r - (78 if k % 5 == 0 else 62)
        d.line((cx + r1 * math.cos(a), cy - r1 * math.sin(a), cx + r2 * math.cos(a), cy - r2 * math.sin(a)), fill=BR if f <= frac else (160, 200, 178), width=6 if k % 5 == 0 else 3)
    for f, t in rotulos:
        a = ang(f); rr = r - 130; d.text((cx + rr * math.cos(a), cy - rr * math.sin(a)), t, font=F('Black', 34), fill=MENTA, anchor='mm')
    a = ang(frac); L = r - 70
    n = Image.new('RGBA', (W, H)); dn = ImageDraw.Draw(n); tip = (cx + L * math.cos(a), cy - L * math.sin(a)); perp = (math.cos(a + math.pi / 2) * 16, -math.sin(a + math.pi / 2) * 16)
    dn.polygon([tip, (cx + perp[0], cy + perp[1]), (cx - perp[0], cy - perp[1])], fill=VERM); b.alpha_composite(n.filter(ImageFilter.GaussianBlur(10))); b.alpha_composite(n)
    d = ImageDraw.Draw(b); d.ellipse((cx - 44, cy - 44, cx + 44, cy + 44), fill=(20, 40, 30), outline=BR, width=6)
def placa(texto, sub='LEILÃO NO ZAP'):   # placa no padrão Mercosul, com a faixa no verde da marca
    w, h = 820, 270; e = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(e)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 26, fill=BR, outline=(40, 40, 40), width=8); d.rounded_rectangle((8, 8, w - 9, 78), 18, fill=VM)
    d.text((w / 2, 43), sub, font=F('Black', 40), fill=BR, anchor='mm'); d.text((60, 43), 'BR', font=F('Black', 30), fill=BR, anchor='mm')
    d.text((w / 2, 175), texto, font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 128), fill=(25, 25, 25), anchor='mm'); return e
def moto(img, larg): return img.resize((larg, int(img.height * larg / img.width)), Image.LANCZOS)
def salva(b, n): b.convert('RGB').save(f'{OUT}/{n}.jpg', quality=94); print('ok', n)
ROT = [(0, 'R$ 497'), (.5, '?'), (1, 'R$ ???')]
# 1 · GANCHO
b = fundo(760); d = ImageDraw.Draw(b); pag(d, 1)
pil(d, W / 2, 100, '● LEILÃO DE MOTO · SÁBADO, 20H', F('Black', 32), VERM, BR)
cola(b, ouro('ATÉ ONDE VAI', F('Black', 116)), W / 2, 230, sh=False); cola(b, ouro('O PONTEIRO?', F('Black', 116)), W / 2, 355, sh=False)
gauge(b, W / 2, 780, 360, .82, ROT)
cola(b, moto(LADO, 470), W / 2, 1110)
d = ImageDraw.Draw(b); pil(d, W / 2, 1270, 'arrasta e descobre  →', F('Black', 32), BR, VE, 40)
salva(b, 'V2-1-ate-onde-vai-o-ponteiro')
# 2 · ÂNCORA: a última foi parar aqui
b = fundo(760); d = ImageDraw.Draw(b); pag(d, 2)
d.text((W / 2, 150), 'A ÚLTIMA PCX', font=F('Black', 92), fill=BR, anchor='mm'); d.text((W / 2, 250), 'FOI PARAR AQUI ↓', font=F('Black', 92), fill=NEON, anchor='mm')
gauge(b, W / 2, 740, 360, .93, [(0, 'R$ 497'), (.93, '')])
d = ImageDraw.Draw(b); fr, fn = F('Black', 60), F('Black', 150); wr, wn = d.textlength('R$', font=fr), d.textlength('10.667', font=fn); x = (W - wr - 12 - wn) / 2
d.text((x, 1010), 'R$', font=fr, fill=NEON, anchor='lm'); d.text((x + wr + 12, 1030), '10.667', font=fn, fill=BR, anchor='lm')
for i, t in enumerate(['116 lances', '6 pessoas', 'ao vivo']): pil(d, 210 + i * 330, 1170, t, F('Black', 36), BR, VE, 28)
d.text((W / 2, 1270), 'sábado passado, 21/11 · valores reais do sistema', font=F('Medium', 30), fill=MENTA, anchor='mm')
salva(b, 'V2-2-a-ultima-foi-parar-aqui')
# 3 · RECOMEÇO: amanhã o ponteiro volta pro começo (placa)
b = fundo(700); d = ImageDraw.Draw(b); pag(d, 3)
d.text((W / 2, 150), 'AMANHÃ, O PONTEIRO', font=F('Black', 84), fill=BR, anchor='mm'); d.text((W / 2, 245), 'VOLTA PRO COMEÇO', font=F('Black', 84), fill=NEON, anchor='mm')
cola(b, moto(FRENTE, 470), W / 2, 590)
cola(b, placa('R$ 497', 'LANCE INICIAL'), W / 2, 1000, -3)
d = ImageDraw.Draw(b); d.text((W / 2, 1220), 'sábado, 28/11, às 20h · ao vivo no site', font=F('Black', 40), fill=BR, anchor='mm')
salva(b, 'V2-3-volta-pro-comeco')
# 4 · DESAFIO
b = fundo(800); d = ImageDraw.Draw(b); pag(d, 4)
d.text((W / 2, 190), 'E AÍ?', font=F('Black', 110), fill=NEON, anchor='mm')
d.text((W / 2, 330), 'VOCÊ SEGURA', font=F('Black', 100), fill=BR, anchor='mm'); d.text((W / 2, 440), 'O PONTEIRO', font=F('Black', 100), fill=BR, anchor='mm'); d.text((W / 2, 550), 'OU DEIXA SUBIR?', font=F('Black', 100), fill=BR, anchor='mm')
gauge(b, W / 2, 900, 230, .25, [])
d = ImageDraw.Draw(b); d.rounded_rectangle((90, 1010, W - 90, 1200), 40, fill=BR)
d.text((W / 2, 1065), 'quem decide o preço é quem dá o lance', font=F('Bold', 38), fill=VM, anchor='mm'); d.text((W / 2, 1140), 'SÁBADO · 20H · AO VIVO', font=F('Black', 60), fill=VE, anchor='mm')
lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((190, 190)); b.alpha_composite(lg, ((W - lg.width) // 2, 1225))
salva(b, 'V2-4-voce-segura-o-ponteiro')
