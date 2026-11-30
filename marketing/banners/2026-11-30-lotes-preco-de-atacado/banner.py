# Banner "ARREMATE LOTES COM PREÇO DE ATACADO" (Painel do Arrematante / lotes de saldo), 1920x1080, 2 modelos: Leila e Leiloeiro.
# Regras: sem nome/logo/cor de loja fornecedora (contrato), sem promessa de lucro, sem "carteira", sem "leilão oficial".
# "a partir de R$ 108" = menor lance dos 528 lotes ativos em 30/11 15h — conferir antes de publicar.
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
MK = '/home/user/Leil-onozaplivoo/marketing'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1920, 1080; VE, VM, MENTA, BR, NEON, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (226, 52, 52)
OURO = [(122, 84, 18), (201, 150, 46), (247, 216, 128), (255, 240, 190), (214, 166, 60), (140, 98, 24)]
PRECO = sys.argv[1] if len(sys.argv) > 1 else '108'
def ouro(t, f):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 40, y1 - y0 + 40
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((20 - x0, 20 - y0), t, font=f, fill=255); a = np.zeros((h, w, 3))
    for c in range(3): a[..., c] = np.interp(np.linspace(0, 1, h), np.linspace(0, 1, len(OURO)), [k[c] for k in OURO])[:, None]
    o = Image.new('RGBA', (w + 12, h + 14), (0, 0, 0, 0))
    for i in range(10, 0, -2): o.paste(Image.new('RGBA', (w, h), (4, 30, 18, 255)), (i, i + 2), m)
    o.paste(Image.fromarray(a.astype('uint8')).convert('RGBA'), (0, 0), m); return o
def fundo():
    y, x = np.mgrid[0:H, 0:W]; d = np.clip(np.hypot(x - 1350, y - 520) / 1500, 0, 1)[..., None]
    b = Image.fromarray((np.array((44, 150, 92)) * (1 - d) + np.array((6, 40, 24)) * d).astype('uint8')).convert('RGBA')
    r = Image.new('RGBA', (W, H)); dr = ImageDraw.Draw(r)
    for k in range(-20, 60): dr.line([(k * 60, 0), (k * 60 - 700, H)], fill=(255, 255, 255, 10), width=2)
    b.alpha_composite(r); return b
def sombra(b, el, x, y, a=120, bl=20, dx=14, dy=22):
    s = Image.new('RGBA', b.size); s.paste((0, 0, 0, a), (x + dx, y + dy), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(bl)))
def caixa(w, h, n, fita=True):
    e = Image.new('RGBA', (w, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(e)
    d.polygon([(0, 40), (40, 0), (w, 0), (w - 40, 40)], fill=(214, 170, 112)); d.polygon([(w - 40, 40), (w, 0), (w, h), (w - 40, h + 40)], fill=(168, 124, 72))
    d.rectangle((0, 40, w - 40, h + 40), fill=(196, 150, 94))
    if fita: d.rectangle(((w - 40) / 2 - 18, 40, (w - 40) / 2 + 18, h + 40), fill=(225, 196, 150)); d.polygon([((w - 40) / 2 - 18 + 20, 0), ((w - 40) / 2 + 18 + 20, 0), ((w - 40) / 2 + 18, 40), ((w - 40) / 2 - 18, 40)], fill=(236, 212, 172))
    ew, eh = min(230, w - 90), 92; ex, ey = 28, 40 + h - eh - 26
    d.rounded_rectangle((ex, ey, ex + ew, ey + eh), 10, fill=BR); d.rectangle((ex, ey, ex + ew, ey + 30), fill=VM)
    d.text((ex + ew / 2, ey + 15), 'LOTE', font=F('Black', 22), fill=BR, anchor='mm'); d.text((ex + ew / 2, ey + 62), f'Nº {n}', font=F('Black', 38), fill=VE, anchor='mm')
    return e
def pilha(b, cx, base, k=0.82):
    for w, h, n, dx, dy in [(300, 210, '0412', -170, 0), (300, 210, '0388', 150, 0), (280, 190, '1027', -10, -215), (240, 170, '0756', 0, -405)]:
        w, h, dx, dy = int(w * k), int(h * k), dx * k, dy * k
        c = caixa(w, h, n); x, y = int(cx + dx - w / 2), int(base + dy - c.height); sombra(b, c, x, y, 90, 14, 8, 10); b.alpha_composite(c, (x, y))
def texto(b, x0):
    d = ImageDraw.Draw(b)
    t = 'LOTES DE SALDO · NO PAINEL DO ARREMATANTE'; f = F('Black', 30); w = d.textlength(t, font=f)
    d.rounded_rectangle((x0, 150, x0 + w + 60, 206), 28, fill=VERM); d.text((x0 + 30, 178), t, font=f, fill=BR, anchor='lm')
    d.text((x0, 300), 'ARREMATE', font=F('Black', 108), fill=BR, anchor='lm'); d.text((x0, 415), 'LOTES INTEIROS', font=F('Black', 108), fill=BR, anchor='lm')
    b.alpha_composite(ouro('COM PREÇO DE ATACADO', F('Black', 74)), (x0 - 20, 470)); d = ImageDraw.Draw(b)
    d.text((x0, 640), 'Móveis, eletro, tecnologia e muito mais,', font=F('Bold', 40), fill=MENTA, anchor='lm')
    d.text((x0, 692), 'com o preço de mercado de cada item à vista.', font=F('Bold', 40), fill=MENTA, anchor='lm')
    et = Image.new('RGBA', (560, 150), (0, 0, 0, 0)); de = ImageDraw.Draw(et)
    de.rounded_rectangle((0, 0, 559, 149), 26, fill=BR); de.text((34, 44), 'lances a partir de', font=F('Bold', 34), fill=VM, anchor='lm'); de.text((34, 104), f'R$ {PRECO}', font=F('Black', 76), fill=VE, anchor='lm')
    et = et.rotate(2, Image.BICUBIC, expand=True); sombra(b, et, x0, 760, 110, 16); b.alpha_composite(et, (x0, 760)); d = ImageDraw.Draw(b)
    d.rounded_rectangle((x0 + 600, 790, x0 + 900, 890), 50, fill=NEON); d.text((x0 + 750, 840), 'Ver lotes  →', font=F('Black', 40), fill=VE, anchor='mm')
    lg = Image.open(f'{MK}/marca/kit-logos/1-logo-horizontal-letra-branca-sem-fundo.png').convert('RGBA'); lg.thumbnail((230, 90)); b.alpha_composite(lg, (x0, 960))
def persona(b, arq, alt, x_centro, yb=H):
    p = Image.open(arq).convert('RGBA'); a = np.array(p).astype(float)
    borda = np.array(p.getchannel('A').filter(ImageFilter.MinFilter(41))) < 128   # faixa de 20 px perto da borda
    claro = (a[..., :3].min(2) > 150) & ((a[..., :3].max(2) - a[..., :3].min(2)) < 45)
    a[..., 3][borda & claro] = 0; p = Image.fromarray(a.astype('uint8'))
    p.putalpha(p.getchannel('A').filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.2))); p = p.crop(p.getbbox()); p = p.resize((int(p.width * alt / p.height), alt), Image.LANCZOS)
    x = int(x_centro - p.width / 2); y = yb - p.height; sombra(b, p, x, y, 110, 24, -18, 10); b.alpha_composite(p, (x, y))
# A · LEILA (apontando para os lotes)
b = fundo(); pilha(b, 1270, 1010); persona(b, f'{MK}/semana-2026-11-09/quarta-11-11-iphone18/fonte/fotos/leila-apontando-4x.png', 900, 1700, 1100); texto(b, 110)
b.convert('RGB').save('BANNER-lotes-preco-de-atacado-LEILA-1920x1080.jpg', quality=93)
# B · LEILOEIRO (martelo sobre os lotes)
b = fundo(); pilha(b, 1270, 1010); persona(b, f'{MK}/marca/leiloeiro-martelo-sem-fundo.png', 800, 1700, 1090); texto(b, 110)
b.convert('RGB').save('BANNER-lotes-preco-de-atacado-LEILOEIRO-1920x1080.jpg', quality=93)
print('ok')
