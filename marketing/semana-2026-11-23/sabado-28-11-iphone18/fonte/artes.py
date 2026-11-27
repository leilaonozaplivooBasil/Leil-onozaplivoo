# iPhone 18 Pro Max — leilão sábado 28/11, 20h, lance inicial R$ 197 (a PCX foi para 05/12).
# Conceito "ATÉ ONDE VAI O PONTEIRO?" (velocímetro = preço subindo). Carrossel 4 telas + arte dos vendedores. Pronto p/ impulsionar.
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ)
BASE = '/home/user/Leil-onozaplivoo/marketing/semana-2026-11-23/sabado-28-11-pcx/carrossel_v2.py'
g = {'__file__': BASE, '__name__': 'x'}; exec(compile(open(BASE).read().split('\nROT = ')[0], 'v2', 'exec'), g); globals().update({k: v for k, v in g.items() if not k.startswith('__') and k != 'OUT'})
S = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/ip18'
def iphone(larg):
    im = Image.open(f'{S}/ip_preto.webp').convert('RGBA'); a = np.array(im).astype(float); lum = a[..., :3].mean(2)
    alfa = np.clip((246 - lum) / 14, 0, 1) * 255; a[..., 3] = alfa; im = Image.fromarray(a.astype('uint8')); im = im.crop(im.getbbox())
    im = im.resize((larg, int(im.height * larg / im.width)), Image.LANCZOS)
    P = 200; halo = Image.new('RGBA', (im.width + 2 * P, im.height + 2 * P), (0, 0, 0, 0)); ImageDraw.Draw(halo).ellipse((P - 40, P - 20, P + im.width + 40, P + im.height + 20), fill=(214, 236, 221, 140))
    out = halo.filter(ImageFilter.GaussianBlur(60)); out.alpha_composite(im, (P, P)); return out
def salva2(b, n): b.convert('RGB').save(f'{OUT}/{n}.jpg', quality=94); print('ok', n)
ROT = [(0, 'R$ 197'), (.5, '?'), (1, 'R$ ???')]
# 1 · gancho
b = fundo(760); d = ImageDraw.Draw(b); pag(d, 1)
pil(d, W / 2, 100, '● LEILÃO DE iPHONE · SÁBADO, 20H', F('Black', 32), VERM, BR)
cola(b, ouro('ATÉ ONDE VAI', F('Black', 116)), W / 2, 230, sh=False); cola(b, ouro('O PONTEIRO?', F('Black', 116)), W / 2, 355, sh=False)
gauge(b, W / 2, 760, 360, .82, ROT); cola(b, iphone(250), W / 2, 1090, -6, sh=False)
d = ImageDraw.Draw(b); pil(d, W / 2, 1275, 'arrasta e descobre  →', F('Black', 32), BR, VE, 40)
salva2(b, 'iP-1-ate-onde-vai-o-ponteiro')
# 2 · âncora
b = fundo(760); d = ImageDraw.Draw(b); pag(d, 2)
d.text((W / 2, 150), 'O ÚLTIMO iPHONE 18', font=F('Black', 84), fill=BR, anchor='mm'); d.text((W / 2, 250), 'FOI PARAR AQUI ↓', font=F('Black', 92), fill=NEON, anchor='mm')
gauge(b, W / 2, 740, 360, .9, [(0, 'R$ 197'), (.9, '')])
d = ImageDraw.Draw(b); fr, fn = F('Black', 60), F('Black', 150); wr, wn = d.textlength('R$', font=fr), d.textlength('7.750', font=fn); x = (W - wr - 12 - wn) / 2
d.text((x, 1010), 'R$', font=fr, fill=NEON, anchor='lm'); d.text((x + wr + 12, 1030), '7.750', font=fn, fill=BR, anchor='lm')
for i, t in enumerate(['62 lances', '6 pessoas', 'ao vivo']): pil(d, 210 + i * 330, 1170, t, F('Black', 36), BR, VE, 28)
d.text((W / 2, 1270), 'leilão de 11/11 · valores reais do sistema', font=F('Medium', 30), fill=MENTA, anchor='mm')
salva2(b, 'iP-2-o-ultimo-foi-parar-aqui')
# 3 · recomeço (etiqueta de lance inicial)
b = fundo(700); d = ImageDraw.Draw(b); pag(d, 3)
d.text((W / 2, 150), 'AMANHÃ, O PONTEIRO', font=F('Black', 84), fill=BR, anchor='mm'); d.text((W / 2, 245), 'VOLTA PRO COMEÇO', font=F('Black', 84), fill=NEON, anchor='mm')
cola(b, iphone(380), W / 2, 640, 4, sh=False)
e = Image.new('RGBA', (720, 280), (0, 0, 0, 0)); de = ImageDraw.Draw(e); de.polygon([(110, 0), (720, 0), (720, 280), (110, 280), (0, 140)], fill=BR); de.ellipse((40, 125, 70, 155), fill=(28, 102, 62))
de.text((415, 75), 'LANCE INICIAL', font=F('Black', 44), fill=VM, anchor='mm'); de.text((415, 180), 'R$ 197', font=F('Black', 130), fill=VE, anchor='mm')
cola(b, e, W / 2 + 30, 1040, -4)
d = ImageDraw.Draw(b); d.text((W / 2, 1240), 'sábado, 28/11, às 20h · ao vivo no site', font=F('Black', 40), fill=BR, anchor='mm')
salva2(b, 'iP-3-volta-pro-comeco')
# 4 · desafio
b = fundo(800); d = ImageDraw.Draw(b); pag(d, 4)
d.text((W / 2, 190), 'E AÍ?', font=F('Black', 110), fill=NEON, anchor='mm')
for i, t in enumerate(['VOCÊ SEGURA', 'O PONTEIRO', 'OU DEIXA SUBIR?']): d.text((W / 2, 330 + i * 110), t, font=F('Black', 100), fill=BR, anchor='mm')
gauge(b, W / 2, 900, 230, .2, [])
d = ImageDraw.Draw(b); d.rounded_rectangle((90, 1010, W - 90, 1200), 40, fill=BR)
d.text((W / 2, 1065), 'quem decide o preço é quem dá o lance', font=F('Bold', 38), fill=VM, anchor='mm'); d.text((W / 2, 1140), 'SÁBADO · 20H · AO VIVO', font=F('Black', 60), fill=VE, anchor='mm')
lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((190, 190)); b.alpha_composite(lg, ((W - lg.width) // 2, 1225))
salva2(b, 'iP-4-voce-segura-o-ponteiro')
# arte dos vendedores (1080x1350)
b = fundo(760); d = ImageDraw.Draw(b)
pil(d, W / 2, 90, '● AMANHÃ, SÁBADO 28/11 · 20H', F('Black', 34), VERM, BR)
cola(b, ouro('iPHONE 18', F('Black', 130)), W / 2, 220, sh=False); cola(b, ouro('PRO MAX', F('Black', 130)), W / 2, 350, sh=False)
gauge(b, W / 2, 790, 330, .15, []); cola(b, iphone(250), W / 2, 760, -6, sh=False)
d = ImageDraw.Draw(b); d.rounded_rectangle((110, 1000, W - 110, 1180), 40, fill=BR)
d.text((W / 2, 1050), 'LANCE INICIAL', font=F('Black', 40), fill=VM, anchor='mm'); d.text((W / 2, 1125), 'R$ 197', font=F('Black', 100), fill=VE, anchor='mm')
pil(d, W / 2, 1270, 'o link pra participar está na mensagem ↓', F('Black', 34), VE, NEON, 34)
salva2(b, 'VENDEDORES-iphone18-sabado')
# versão para STATUS / stories dos vendedores (1080x1920)
H = 1920
for fn in ('fundo', 'cola', 'gauge'): g[fn].__globals__['H'] = 1920
b = fundo(900); d = ImageDraw.Draw(b)
pil(d, W / 2, 300, '● AMANHÃ, SÁBADO 28/11 · 20H', F('Black', 40), VERM, BR)
cola(b, ouro('iPHONE 18', F('Black', 150)), W / 2, 450, sh=False); cola(b, ouro('PRO MAX', F('Black', 150)), W / 2, 600, sh=False)
gauge(b, W / 2, 1060, 360, .15, []); cola(b, iphone(280), W / 2, 1020, -6, sh=False)
d = ImageDraw.Draw(b); d.rounded_rectangle((110, 1290, W - 110, 1490), 40, fill=BR)
d.text((W / 2, 1345), 'LANCE INICIAL', font=F('Black', 44), fill=VM, anchor='mm'); d.text((W / 2, 1430), 'R$ 197', font=F('Black', 110), fill=VE, anchor='mm')
pil(d, W / 2, 1600, 'me chama que eu te mando o link', F('Black', 40), VE, NEON, 36)
salva2(b, 'VENDEDORES-iphone18-status')
