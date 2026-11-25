# v3 "com vida" (24/11): mesma ideia da v2 (etiqueta, carimbo, ingresso), com fundo vivo no estilo das peças do Mercado Livre:
# verde mais aceso e com luz, raios, brilhos, neon que brilha e celular "AO VIVO" na capa. Sem amarelo e sem preto.
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ)
src = open(f'{AQ}/carrossel_v2.py').read().split('# 1 · CAPA')[0]
g = {'__file__': f'{AQ}/carrossel_v2.py', '__name__': 'v2'}; exec(compile(src, 'v2', 'exec'), g); globals().update({k: v for k, v in g.items() if not k.startswith('__')})
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def emoji(e, s):
    im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((70, 70), e, font=EMO, embedded_color=True, anchor='mm'); im = im.crop(im.getbbox()); return im.resize((s, int(s * im.height / im.width)), Image.LANCZOS)
def fundo(luz=(820, 380), seed=3):
    y, x = np.mgrid[0:H, 0:W]
    d1 = np.clip(np.hypot(x - luz[0], y - luz[1]) / 1150, 0, 1)
    c0, c1, c2 = np.array((86, 214, 132)), np.array((24, 138, 78)), np.array((8, 74, 44))
    t = d1[..., None]; a = np.where(t < .45, c0 + (c1 - c0) * (t / .45), c1 + (c2 - c1) * ((t - .45) / .55))
    a += np.random.default_rng(seed).normal(0, 1.4, a.shape); b = Image.fromarray(np.clip(a, 0, 255).astype('uint8')).convert('RGBA')
    r = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(r)                     # raios de luz saindo do ponto de luz
    for i, ang in enumerate(range(-170, 190, 24)):
        a0, a1 = np.radians(ang), np.radians(ang + 9); L = 1900
        d.polygon([luz, (luz[0] + L * np.cos(a0), luz[1] + L * np.sin(a0)), (luz[0] + L * np.cos(a1), luz[1] + L * np.sin(a1))], fill=(255, 255, 255, 20))
    b.alpha_composite(r.filter(ImageFilter.GaussianBlur(6)))
    bo = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(bo); rng = np.random.default_rng(seed + 10)   # bolinhas de luz (bokeh)
    for _ in range(26):
        cx, cy, rr = rng.integers(0, W), rng.integers(0, H), rng.integers(8, 46); d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(200, 255, 220, int(rng.integers(18, 55))))
    b.alpha_composite(bo.filter(ImageFilter.GaussianBlur(5)))
    return b
def brilhos(b, pts):
    l = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(l)
    for x, y, s in pts:
        d.polygon([(x, y - s), (x + s * .22, y - s * .22), (x + s, y), (x + s * .22, y + s * .22), (x, y + s), (x - s * .22, y + s * .22), (x - s, y), (x - s * .22, y - s * .22)], fill=(255, 255, 255, 235))
    b.alpha_composite(l.filter(ImageFilter.GaussianBlur(9))); b.alpha_composite(l)
def neon(b, desenha, cor=NEON):
    """desenha(d, cor, largura) em camada; aplica brilho largo + traço."""
    l = Image.new('RGBA', (W, H)); desenha(ImageDraw.Draw(l), cor + (255,), 14)
    b.alpha_composite(l.filter(ImageFilter.GaussianBlur(26))); b.alpha_composite(l.filter(ImageFilter.GaussianBlur(10)))
    l2 = Image.new('RGBA', (W, H)); desenha(ImageDraw.Draw(l2), (225, 255, 235, 255), 6); b.alpha_composite(l2)
def ticket_neon(x, y, w, h, txt, f):
    def dd(d, c, lw):
        r = h * .18; d.rounded_rectangle((x, y, x + w, y + h), 34, outline=c, width=lw)
        d.arc((x - r, y + h / 2 - r, x + r, y + h / 2 + r), -90, 90, fill=c, width=lw); d.arc((x + w - r, y + h / 2 - r, x + w + r, y + h / 2 + r), 90, 270, fill=c, width=lw)
        d.text((x + w / 2, y + h / 2), txt, font=f, fill=c, anchor='mm')
    return dd
def fita(b, cx, cy, w, h, t1, t2):   # faixa escura com pontas recortadas (como o "NA NOSSA BLACK..."), em verde-escuro da marca
    e = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(e); n = 26
    d.polygon([(0, 0), (w, 0), (w - n, h / 2), (w, h), (0, h), (n, h / 2)], fill=VE); d.line([(n + 10, 10), (w - n - 10, 10)], fill=NEON, width=3); d.line([(n + 10, h - 10), (w - n - 10, h - 10)], fill=NEON, width=3)
    d.text((w / 2, h * .34), t1, font=F('Black', 46), fill=BR, anchor='mm'); d.text((w / 2, h * .7), t2, font=F('Black', 52), fill=NEON, anchor='mm'); cola(b, e, cx, cy, -3)
def celular(w=470, h=900, preco='R$ 1,97', vendo='248 vendo'):
    e = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(e)
    d.rounded_rectangle((0, 0, w, h), 70, fill=(196, 214, 204)); d.rounded_rectangle((8, 8, w - 8, h - 8), 64, fill=(22, 40, 30))
    sx0, sy0, sx1, sy1 = 24, 24, w - 24, h - 24; scr = Image.new('RGBA', (sx1 - sx0, sy1 - sy0)); ds = ImageDraw.Draw(scr); sw, sh = scr.size
    for yy in range(sh): ds.line([(0, yy), (sw, yy)], fill=(int(236 - yy * .03), int(248 - yy * .02), int(240 - yy * .03)))
    ds.rounded_rectangle((sw / 2 - 70, 14, sw / 2 + 70, 52), 19, fill=(22, 40, 30)); ds.text((40, 34), '20:00', font=F('Bold', 24), fill=VE, anchor='lm')
    ds.rounded_rectangle((24, 78, 176, 124), 23, fill=(226, 52, 52)); ds.ellipse((40, 94, 54, 108), fill=BR); ds.text((110, 101), 'AO VIVO', font=F('Black', 24), fill=BR, anchor='mm')
    ds.rounded_rectangle((188, 78, 330, 124), 23, fill=(205, 228, 214)); ds.text((259, 101), vendo, font=F('Bold', 24), fill=VE, anchor='mm')
    gi = gta(250); scr.alpha_composite(gi, ((sw - gi.width) // 2, 150)); y0 = 150 + gi.height + 24
    ds.text((sw / 2, y0 + 10), 'LANCE ATUAL', font=F('Bold', 24), fill=VM, anchor='mm'); ds.text((sw / 2, y0 + 62), preco, font=F('Black', 72), fill=VE, anchor='mm')
    ds.rounded_rectangle((30, y0 + 112, sw - 30, y0 + 176), 32, fill=(30, 160, 90)); ds.text((sw / 2, y0 + 144), 'DAR LANCE', font=F('Black', 32), fill=BR, anchor='mm')
    m = Image.new('L', scr.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, sw - 1, sh - 1), 50, fill=255); e.paste(scr, (sx0, sy0), m); return e
def bolha_coment(emos):
    e = Image.new('RGBA', (300, 76), (0, 0, 0, 0)); d = ImageDraw.Draw(e); d.rounded_rectangle((0, 0, 299, 75), 38, fill=(255, 255, 255, 235))
    d.ellipse((12, 12, 64, 64), fill=MENTA)
    for i, em in enumerate(emos): e.alpha_composite(emoji(em, 46), (82 + i * 54, 15))
    return e

# 1 · CAPA
b = fundo((780, 420)); neon(b, ticket_neon(-40, 40, 330, 200, 'R$', F('Black', 110))); d = ImageDraw.Draw(b); pag(d, 1)
cola(b, celular(), 290, 760, 8)
cola(b, bolha_coment(['😍', '🔥', '🎮']), 210, 1170, 0); cola(b, bolha_coment(['😱', '😂']), 150, 1265, 0)
d = ImageDraw.Draw(b)
d.text((800, 330), 'GTA VI', font=F('Black', 150), fill=VE, anchor='mm')
d.text((800, 455), 'POR', font=F('Black', 86), fill=BR, anchor='mm'); d.text((800, 560), 'R$ 1,97?', font=F('Black', 108), fill=BR, anchor='mm')
fita(b, 800, 720, 500, 150, 'NÃO É ERRO', 'DE DIGITAÇÃO')
d = ImageDraw.Draw(b); pil(d, 800, 880, '● QUARTA · 20H · AO VIVO', F('Black', 30), BR, VE, 28)
d.text((800, 975), 'na loja, perto de R$ 338', font=F('Bold', 34), fill=BR, anchor='mm')
d.text((800, 1020), 'aqui, quem decide é o lance', font=F('Bold', 34), fill=MENTA, anchor='mm')
brilhos(b, [(1000, 150, 34), (560, 250, 20), (980, 1100, 26), (90, 520, 22)])
d = ImageDraw.Draw(b); pil(d, 800, 1250, 'arrasta que tem bônus  →', F('Black', 30), BR, VE, 30)
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-v3-1.jpg', quality=94)

# 2 · INGRESSO
b = fundo((540, 640), 4); d = ImageDraw.Draw(b); pag(d, 2)
d.text((W / 2, 150), 'É NOVO AQUI?', font=F('Black', 96), fill=BR, anchor='mm')
d.text((W / 2, 260), 'SEU PRIMEIRO LANCE', font=F('Black', 70), fill=VE, anchor='mm'); d.text((W / 2, 335), 'É POR NOSSA CONTA', font=F('Black', 70), fill=VE, anchor='mm')
neon(b, lambda dd, c, lw: dd.rounded_rectangle((80, 470, W - 80, 930), 50, outline=c, width=lw))
cola(b, ingresso(900, 400, 'INGRESSO · NOVO CADASTRO', 'R$ 10', 'em bônus pra dar lance', 'LEILÃO DO GTA VI'), W / 2, 700, -4)
brilhos(b, [(950, 450, 34), (120, 900, 26), (990, 960, 18)])
d = ImageDraw.Draw(b); d.text((W / 2, 1040), 'vale só no leilão do GTA VI, quarta às 20h', font=F('Bold', 40), fill=BR, anchor='mm')
pil(d, W / 2, 1250, 'como pegar o seu  →', F('Black', 32), BR, VE, 36)
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-v3-2.jpg', quality=94)

# 3 · 3 PASSOS
b = fundo((900, 300), 5); d = ImageDraw.Draw(b); pag(d, 3)
d.text((W / 2, 140), 'PEGA EM 3 PASSOS', font=F('Black', 84), fill=BR, anchor='mm')
pil(d, W / 2, 228, 'leva menos de 2 minutos', F('Black', 36), VE, NEON, 30)
passos = [('FAZ O CADASTRO', 'no site do Leilão no Zap', '📝'), ('SEGUE E MANDA O PRINT', '@leilaonozapoficial, no direct', '📸'), ('A EQUIPE LIBERA', 'seus R$ 10 pra dar lance', '🎟️')]
for i, (t, s, em) in enumerate(passos):
    y = 300 + i * 255; c = Image.new('RGBA', (940, 220), (0, 0, 0, 0)); dc = ImageDraw.Draw(c); dc.rounded_rectangle((0, 0, 939, 219), 40, fill=BR)
    dc.ellipse((30, 30, 190, 190), fill=(30, 160, 90)); dc.text((110, 110), str(i + 1), font=F('Black', 110), fill=BR, anchor='mm')
    dc.text((230, 85), t, font=F('Black', 50), fill=VE, anchor='lm'); dc.text((230, 148), s, font=F('Medium', 36), fill=VM, anchor='lm'); c.alpha_composite(emoji(em, 62), (856, 128))
    cola(b, c, W / 2, y + 110, (-1.5, 1.2, -1)[i])
cola(b, carimbo('LIBERADO', 'R$ 10', 330), W / 2, 1110, -6, sh=False)
brilhos(b, [(1010, 290, 28), (70, 1060, 24)])
d = ImageDraw.Draw(b); pil(d, W / 2, 1262, 'e tem mais  →', F('Black', 32), BR, VE, 36)
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-v3-3.jpg', quality=94)

# 4 · AMIGO
b = fundo((300, 500), 6); d = ImageDraw.Draw(b); pag(d, 4)
d.text((W / 2, 140), 'CHAMA ATÉ 5 AMIGOS', font=F('Black', 84), fill=BR, anchor='mm')
d.text((W / 2, 235), 'R$ 10 DE CRÉDITO POR CADA', font=F('Black', 62), fill=VE, anchor='mm')
cola(b, ingresso(760, 340, 'INGRESSO · AMIGO', 'R$ 10', 'de crédito por amigo', 'ATÉ 5 AMIGOS'), 460, 470, 4)
cola(b, ingresso(760, 340, 'INGRESSO · VOCÊ', 'R$ 10', 'no seu cadastro', 'NOVO CADASTRO'), 610, 770, -4)
pil(ImageDraw.Draw(b), W / 2, 975, 'até R$ 50 em crédito pra dar lance', F('Black', 40), VE, NEON, 34)
cola(b, emoji('🤝', 150), 930, 330, -10)
brilhos(b, [(90, 330, 26), (1000, 960, 30)])
d = ImageDraw.Draw(b)
d.text((W / 2, 1075), 'vale quando o seu amigo faz o cadastro,', font=F('Bold', 36), fill=BR, anchor='mm')
d.text((W / 2, 1125), 'manda o print e participa do leilão', font=F('Bold', 36), fill=BR, anchor='mm')
pil(d, W / 2, 1250, 'quer o link?  →', F('Black', 32), BR, VE, 36)
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-v3-4.jpg', quality=94)

# 5 · COMENTA GTA
b = fundo((540, 470), 7); d = ImageDraw.Draw(b); pag(d, 5)
d.text((W / 2, 150), 'QUER ENTRAR?', font=F('Black', 100), fill=BR, anchor='mm')
d.text((W / 2, 255), 'faz só isso aqui:', font=F('Black', 46), fill=VE, anchor='mm')
neon(b, lambda dd, c, lw: dd.rounded_rectangle((70, 360, W - 70, 580), 48, outline=c, width=lw))
cola(b, balao('você · agora', 'GTA'), W / 2, 470, -2)
d = ImageDraw.Draw(b); d.text((W / 2, 660), 'eu te mando o link no direct', font=F('Black', 50), fill=BR, anchor='mm')
cola(b, gta(250), 300, 910, -6)
cola(b, etiqueta(330, 230, [('QUARTA · 20H', F('Black', 34), VM), ('R$ 1,97', F('Black', 92), VE)]), 700, 910, 7)
brilhos(b, [(980, 760, 30), (120, 700, 22)])
d = ImageDraw.Draw(b)
d.text((W / 2, 1150), 'bônus só para o leilão do GTA VI, liberado depois da', font=F('Medium', 28), fill=BR, anchor='mm')
d.text((W / 2, 1190), 'conferência da equipe · regras completas no direct', font=F('Medium', 28), fill=BR, anchor='mm')
lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((170, 170)); b.alpha_composite(lg, ((W - lg.width) // 2, 1225))
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-v3-5.jpg', quality=94)
print('ok')
