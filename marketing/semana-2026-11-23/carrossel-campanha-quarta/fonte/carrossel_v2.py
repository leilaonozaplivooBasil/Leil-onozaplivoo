# v2 "pare o dedo" (24/11): mesma campanha, linguagem nova. Etiqueta de preço gigante + carimbo + ingresso.
# Princípios: quebra de padrão e curiosidade (Made to Stick, "Inesperado"); contraste loja × lance (Influence/Cialdini);
# 1 ideia por tela e título lido em 1 segundo (Ca$hvertising); o leitor já quer GTA → fala do desejo dele (Breakthrough Advertising).
import os, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
FOT = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/arrem'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1350; VE, MENTA, BR, NEON, VM = (10, 61, 38), (214, 236, 221), (255, 255, 255), (63, 208, 126), (27, 122, 72)
N = 5
def fundo(cy=650):
    y, x = np.mgrid[0:H, 0:W]; dd = np.clip(np.hypot(x - W / 2, (y - cy) * .85) / 1000, 0, 1) ** 1.2
    a = np.array((30, 108, 66))[None, None] * (1 - dd[..., None]) + np.array((12, 62, 38))[None, None] * dd[..., None]; a += np.random.default_rng(3).normal(0, 1.6, a.shape)
    b = Image.fromarray(np.clip(a, 0, 255).astype('uint8')).convert('RGBA'); r = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(r)
    for i in range(26): yy = 120 + i * 52; d.line((0, yy, W, yy + 40), fill=(255, 255, 255, 12), width=2)
    b.alpha_composite(r); return b
def cola(b, el, cx, cy, ang=0, sh=True):
    el = el.rotate(ang, Image.BICUBIC, expand=True); x, y = int(cx - el.width / 2), int(cy - el.height / 2)
    if sh:
        s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 110), (x + 10, y + 18), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(16)))
    b.alpha_composite(el, (x, y))
def pag(d, n): d.text((W - 50, 52), f'{n}/{N}', font=F('Bold', 28), fill=MENTA, anchor='rm')
def pil(d, cx, cy, t, f, fu, co, px=34):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .85, cx + w / 2 + px, cy + f.size * .85), f.size, fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
def gta(w):
    im = Image.open(f'{FOT}/gta0.jpg').convert('RGBA'); g = np.array(im.convert('L')); ys, xs = np.where(g < 245)
    im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
def etiqueta(w, h, linhas):
    """Etiqueta de preço de loja: corpo menta com bico e furo, cordão. linhas = [(texto, fonte, cor), ...]"""
    e = Image.new('RGBA', (w + 120, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(e); bx = 110
    d.polygon([(bx, 10), (bx + w, 10), (bx + w, h + 10), (bx, h + 10), (bx - 90, h / 2 + 10)], fill=BR)
    d.rounded_rectangle((bx, 10, bx + w, h + 10), 30, fill=BR); d.ellipse((bx - 52, h / 2 - 12, bx - 22, h / 2 + 18), fill=(30, 108, 66))
    d.rectangle((bx + 18, 28, bx + w - 18, h - 8), outline=NEON, width=4)
    tot = sum(f.size * 1.05 for _, f, _ in linhas); y = 10 + h / 2 - tot / 2
    for t, f, c in linhas: d.text((bx + w / 2, y + f.size * .52), t, font=f, fill=c, anchor='mm'); y += f.size * 1.05
    return e
def carimbo(t1, t2, w=460):
    h = 170; e = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(e)
    d.rounded_rectangle((4, 4, w - 4, h - 4), 22, outline=NEON, width=8); d.rounded_rectangle((18, 18, w - 18, h - 18), 14, outline=NEON, width=3)
    d.text((w / 2, h / 2 - 28), t1, font=F('Black', 44), fill=NEON, anchor='mm'); d.text((w / 2, h / 2 + 30), t2, font=F('Black', 44), fill=NEON, anchor='mm')
    a = np.array(e); rng = np.random.default_rng(7); m = rng.random(a.shape[:2]) < .10; a[..., 3][m] = (a[..., 3][m] * .25).astype('uint8')   # textura de carimbo
    return Image.fromarray(a)
def ingresso(w, h, topo, valor, sub, canhoto):
    e = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(e); r = 34
    d.rounded_rectangle((0, 0, w, h), 34, fill=BR); cx = int(w * .72)
    for y in range(18, h - 10, 34): d.ellipse((cx - 6, y, cx + 6, y + 12), fill=MENTA)          # picote
    for x0 in (cx - r, ): d.ellipse((x0, -r, x0 + 2 * r, r), fill=(0, 0, 0, 0)); d.ellipse((x0, h - r, x0 + 2 * r, h + r), fill=(0, 0, 0, 0))
    m = Image.new('L', (w, h), 255); dm = ImageDraw.Draw(m); dm.ellipse((cx - r, -r, cx + r, r), fill=0); dm.ellipse((cx - r, h - r, cx + r, h + r), fill=0); e.putalpha(Image.fromarray(np.minimum(np.array(e.split()[3]), np.array(m))))
    d = ImageDraw.Draw(e); d.rectangle((0, 0, cx - r - 2, 70), fill=VE); d.rounded_rectangle((0, 0, 60, 70), 0, fill=VE)
    m2 = Image.new('L', (w, h), 0); ImageDraw.Draw(m2).rounded_rectangle((0, 0, w, h), 34, fill=255); e.putalpha(Image.fromarray(np.minimum(np.array(e.split()[3]), np.array(m2))))
    d.text(((cx - r) / 2, 36), topo, font=F('Black', 34), fill=NEON, anchor='mm')
    d.text(((cx) / 2, h * .5 + 10), valor, font=F('Black', 150), fill=VE, anchor='mm')
    d.text(((cx) / 2, h - 52), sub, font=F('Bold', 34), fill=VM, anchor='mm')
    t = Image.new('RGBA', (h, w - cx), (0, 0, 0, 0)); dt = ImageDraw.Draw(t); dt.text((h / 2, (w - cx) / 2), canhoto, font=F('Black', 40), fill=VE, anchor='mm')
    e.alpha_composite(t.rotate(90, expand=True), (cx + 4, 0)); return e
def balao(t1, t2):   # comentário no estilo do Instagram
    w, h = 900, 200; e = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(e)
    d.rounded_rectangle((0, 0, w, h), 40, fill=BR); d.ellipse((34, 50, 134, 150), fill=MENTA); d.text((84, 100), '?', font=F('Black', 60), fill=VM, anchor='mm')
    d.text((165, 70), t1, font=F('Bold', 34), fill=(110, 130, 118), anchor='lm'); d.text((165, 130), t2, font=F('Black', 76), fill=VE, anchor='lm')
    d.text((w - 50, 100), '♥', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 50), fill=NEON, anchor='mm'); return e

# 1 · CAPA — "GTA VI por R$ 1,97?" + carimbo "não é erro de digitação"
b = fundo(700); d = ImageDraw.Draw(b); pag(d, 1)
pil(d, W / 2, 70, 'QUARTA · 25/11 · 20H · AO VIVO', F('Black', 32), NEON, VE, 30)
d.text((W / 2, 205), 'GTA VI', font=F('Black', 190), fill=BR, anchor='mm')
d.text((W / 2, 345), 'POR R$ 1,97?', font=F('Black', 108), fill=NEON, anchor='mm')
cola(b, gta(400), 330, 800, 6)
cola(b, etiqueta(470, 330, [('LANCE INICIAL', F('Black', 40), VM), ('R$ 1,97', F('Black', 116), VE), ('quem leva decide no lance', F('Bold', 28), VM)]), 740, 930, -9)
cola(b, carimbo('NÃO É ERRO', 'DE DIGITAÇÃO'), 760, 560, 12, sh=False)
d = ImageDraw.Draw(b)
d.text((W / 2, 1200), 'na loja, esse jogo custa perto de R$ 338', font=F('Bold', 38), fill=MENTA, anchor='mm')
pil(d, W / 2, 1272, 'arrasta que tem bônus  →', F('Black', 32), BR, VE, 36)
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-v2-1.jpg', quality=94)

# 2 · O INGRESSO de R$ 10
b = fundo(); d = ImageDraw.Draw(b); pag(d, 2)
d.text((W / 2, 150), 'É NOVO AQUI?', font=F('Black', 96), fill=BR, anchor='mm')
d.text((W / 2, 260), 'SEU PRIMEIRO LANCE', font=F('Black', 70), fill=NEON, anchor='mm'); d.text((W / 2, 335), 'É POR NOSSA CONTA', font=F('Black', 70), fill=NEON, anchor='mm')
cola(b, ingresso(900, 400, 'INGRESSO · NOVO CADASTRO', 'R$ 10', 'em bônus pra dar lance', 'LEILÃO DO GTA VI'), W / 2, 700, -4)
d = ImageDraw.Draw(b)
d.text((W / 2, 1010), 'vale só no leilão do GTA VI,', font=F('Bold', 40), fill=BR, anchor='mm')
d.text((W / 2, 1065), 'quarta às 20h', font=F('Bold', 40), fill=BR, anchor='mm')
pil(d, W / 2, 1272, 'como pegar o seu  →', F('Black', 32), BR, VE, 36)
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-v2-2.jpg', quality=94)

# 3 · 3 PASSOS (o ingresso vai sendo carimbado)
b = fundo(); d = ImageDraw.Draw(b); pag(d, 3)
d.text((W / 2, 140), 'PEGA EM 3 PASSOS', font=F('Black', 84), fill=BR, anchor='mm')
d.text((W / 2, 225), 'leva menos de 2 minutos', font=F('Bold', 40), fill=NEON, anchor='mm')
passos = [('FAZ O CADASTRO', 'no site do Leilão no Zap'), ('SEGUE E MANDA O PRINT', '@leilaonozapoficial, no direct'), ('A EQUIPE LIBERA', 'seus R$ 10 pra dar lance')]
for i, (t, s) in enumerate(passos):
    y = 300 + i * 270; c = Image.new('RGBA', (940, 230), (0, 0, 0, 0)); dc = ImageDraw.Draw(c); dc.rounded_rectangle((0, 0, 939, 229), 40, fill=BR)
    dc.text((60, 115), str(i + 1), font=F('Black', 170), fill=NEON, anchor='lm'); dc.text((230, 90), t, font=F('Black', 52), fill=VE, anchor='lm'); dc.text((230, 155), s, font=F('Medium', 38), fill=VM, anchor='lm')
    cola(b, c, W / 2, y + 115, (-1.5, 1.2, -1)[i])
cola(b, carimbo('LIBERADO', 'R$ 10', 330), W / 2, 1110, -6, sh=False)
d = ImageDraw.Draw(b); pil(d, W / 2, 1272, 'e tem mais  →', F('Black', 32), BR, VE, 36)
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-v2-3.jpg', quality=94)

# 4 · DOIS INGRESSOS: você + amigo
b = fundo(); d = ImageDraw.Draw(b); pag(d, 4)
d.text((W / 2, 140), 'CHAMA UM AMIGO', font=F('Black', 92), fill=BR, anchor='mm')
d.text((W / 2, 240), 'E GANHA MAIS R$ 10', font=F('Black', 72), fill=NEON, anchor='mm')
cola(b, ingresso(760, 340, 'INGRESSO · AMIGO', 'R$ 10', 'pra cada amigo que entrar', 'INDICAÇÃO'), 460, 470, 4)
cola(b, ingresso(760, 340, 'INGRESSO · VOCÊ', 'R$ 10', 'no seu cadastro', 'NOVO CADASTRO'), 610, 770, -4)
d = ImageDraw.Draw(b)
d.text((W / 2, 1030), 'vale quando o seu amigo faz o cadastro,', font=F('Bold', 38), fill=BR, anchor='mm')
d.text((W / 2, 1085), 'manda o print e participa do leilão', font=F('Bold', 38), fill=BR, anchor='mm')
pil(d, W / 2, 1272, 'quer o link?  →', F('Black', 32), BR, VE, 36)
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-v2-4.jpg', quality=94)

# 5 · COMENTA GTA (o próprio comentário desenhado)
b = fundo(); d = ImageDraw.Draw(b); pag(d, 5)
d.text((W / 2, 150), 'QUER ENTRAR?', font=F('Black', 100), fill=BR, anchor='mm')
d.text((W / 2, 255), 'faz só isso aqui:', font=F('Bold', 46), fill=NEON, anchor='mm')
cola(b, balao('você · agora', 'GTA'), W / 2, 470, -2)
d = ImageDraw.Draw(b)
d.text((W / 2, 640), 'eu te mando o link no direct', font=F('Black', 50), fill=BR, anchor='mm')
cola(b, gta(250), 300, 900, -6)
cola(b, etiqueta(330, 230, [('QUARTA · 20H', F('Black', 34), VM), ('R$ 1,97', F('Black', 92), VE)]), 700, 900, 7)
d = ImageDraw.Draw(b)
d.text((W / 2, 1150), 'bônus só para o leilão do GTA VI, liberado depois da', font=F('Medium', 28), fill=MENTA, anchor='mm')
d.text((W / 2, 1190), 'conferência da equipe · regras completas no direct', font=F('Medium', 28), fill=MENTA, anchor='mm')
lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((170, 170)); b.alpha_composite(lg, ((W - lg.width) // 2, 1225))
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-v2-5.jpg', quality=94)
print('ok')
