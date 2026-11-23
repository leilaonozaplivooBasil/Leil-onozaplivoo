# Carrossel de feed (1080x1350) da Campanha de Expansão do Emannuel (leilão de entrada do GTA VI, quarta 25/11 20h).
# Só o que é público: lance inicial R$ 1,97, bônus R$ 10 de cadastro e R$ 10 de indicação, seguir + print.
# Fora daqui (interno): Orthopride, metas de mensagens, orçamento, valor da PCX anterior. Sem link e sem %.
# Valores e regras do bônus PRECISAM do ok do Emannuel/dono antes de postar (é dinheiro).
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
FOT = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/arrem'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1350; VE, MENTA, BR, NEON, VM = (10, 61, 38), (214, 236, 221), (255, 255, 255), (63, 208, 126), (27, 122, 72)
N = 5
def fundo():
    y, x = np.mgrid[0:H, 0:W]; dd = np.clip(np.hypot(x - W / 2, (y - 650) * .85) / 1000, 0, 1) ** 1.2
    a = np.array((30, 108, 66))[None, None] * (1 - dd[..., None]) + np.array((12, 62, 38))[None, None] * dd[..., None]; a += np.random.default_rng(3).normal(0, 1.6, a.shape)
    b = Image.fromarray(np.clip(a, 0, 255).astype('uint8')).convert('RGBA'); r = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(r)
    for i in range(26): yy = 120 + i * 52; d.line((0, yy, W, yy + 40), fill=(255, 255, 255, 12), width=2)
    b.alpha_composite(r); return b
def pag(d, n): d.text((W - 50, 52), f'{n}/{N}', font=F('Bold', 28), fill=MENTA, anchor='rm')
def logo(b, x, y, t=170):
    lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((t, t)); b.alpha_composite(lg, (x, y))
def sombra(b, x, y, c):
    s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 90), (x + 8, y + 14, x + c.width + 8, y + c.height + 14), c.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(14))); b.alpha_composite(c, (x, y))
def pil(d, cx, cy, t, f, fu, co, px=34):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .85, cx + w / 2 + px, cy + f.size * .85), f.size, fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
def arrasta(d, y=1268): pil(d, W / 2, y, 'arrasta pro lado  →', F('Bold', 30), BR, VE, 34)
def caixa(w, h, r=36):
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=BR + (255,)); return c
def gta(w, h):
    c = caixa(w, h); im = Image.open(f'{FOT}/gta0.jpg').convert('RGBA'); g = np.array(im.convert('L')); ys, xs = np.where(g < 245)
    im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); k = min((w - 60) / im.width, (h - 60) / im.height)
    im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS); c.alpha_composite(im, ((w - im.width) // 2, (h - im.height) // 2)); return c
def moeda(d, cx, cy, r, t1, t2):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=NEON); d.ellipse((cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12), outline=VE, width=5)
    d.text((cx, cy - r * .18), t1, font=F('Black', int(r * .62)), fill=VE, anchor='mm'); d.text((cx, cy + r * .42), t2, font=F('Black', int(r * .2)), fill=VE, anchor='mm')

# 1 · capa
b = fundo(); d = ImageDraw.Draw(b); pag(d, 1); logo(b, 50, 30)
d = ImageDraw.Draw(b)
d.text((W / 2, 175), 'LEILÃO DE QUARTA', font=F('Black', 70), fill=BR, anchor='mm')
d.text((W / 2, 255), 'COMEÇA EM R$ 1,97', font=F('Black', 76), fill=NEON, anchor='mm')
sombra(b, 250, 330, gta(580, 640)); d = ImageDraw.Draw(b)
pil(d, W / 2, 1050, 'GTA VI · PS5', F('Black', 52), BR, VE, 44)
d.text((W / 2, 1150), 'quarta, 25/11 · 20h · ao vivo', font=F('Bold', 42), fill=MENTA, anchor='mm')
arrasta(d)
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-1.jpg', quality=94)

# 2 · bônus de cadastro
b = fundo(); d = ImageDraw.Draw(b); pag(d, 2)
d.text((W / 2, 130), 'É NOVO POR AQUI?', font=F('Black', 72), fill=BR, anchor='mm')
d.text((W / 2, 215), 'A GENTE TE DÁ', font=F('Black', 72), fill=NEON, anchor='mm')
moeda(d, W / 2, 530, 230, 'R$ 10', 'DE BÔNUS')
d.text((W / 2, 850), 'pra você dar lance no', font=F('Bold', 46), fill=BR, anchor='mm')
d.text((W / 2, 915), 'leilão do GTA VI', font=F('Black', 58), fill=NEON, anchor='mm')
d.text((W / 2, 1040), 'é só fazer o cadastro e cumprir', font=F('Medium', 38), fill=MENTA, anchor='mm')
d.text((W / 2, 1092), 'os passos da próxima tela', font=F('Medium', 38), fill=MENTA, anchor='mm')
arrasta(d)
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-2.jpg', quality=94)

# 3 · como liberar
b = fundo(); d = ImageDraw.Draw(b); pag(d, 3)
d.text((W / 2, 125), 'COMO LIBERAR', font=F('Black', 76), fill=BR, anchor='mm')
d.text((W / 2, 210), 'OS SEUS R$ 10', font=F('Black', 76), fill=NEON, anchor='mm')
passos = [('Faz o cadastro', 'no site do Leilão no Zap'), ('Segue o perfil', '@leilaonozapoficial'), ('Manda o print', 'mostrando que seguiu'), ('A equipe confere', 'e libera o seu bônus')]
for i, (t, s) in enumerate(passos):
    y = 300 + i * 225; b.alpha_composite(caixa(940, 195, 40), (70, y)); d = ImageDraw.Draw(b)
    d.ellipse((105, y + 40, 220, y + 155), fill=VE); d.text((162, y + 97), str(i + 1), font=F('Black', 64), fill=NEON, anchor='mm')
    d.text((260, y + 72), t, font=F('Black', 52), fill=VE, anchor='lm'); d.text((260, y + 135), s, font=F('Medium', 38), fill=VM, anchor='lm')
arrasta(d)
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-3.jpg', quality=94)

# 4 · indicação
b = fundo(); d = ImageDraw.Draw(b); pag(d, 4)
d.text((W / 2, 130), 'TRAZ UM AMIGO', font=F('Black', 80), fill=BR, anchor='mm')
d.text((W / 2, 215), 'E GANHA MAIS', font=F('Black', 80), fill=NEON, anchor='mm')
moeda(d, W / 2, 500, 200, 'R$ 10', 'POR AMIGO')
b.alpha_composite(caixa(940, 380, 40), (70, 760)); d = ImageDraw.Draw(b)
d.text((W / 2, 825), 'vale quando o seu amigo:', font=F('Bold', 40), fill=VM, anchor='mm')
for i, t in enumerate(['faz o cadastro', 'segue e manda o print', 'participa do leilão']):
    y = 905 + i * 78; d.ellipse((190, y - 20, 230, y + 20), fill=NEON); d.text((210, y), '✓', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30), fill=VE, anchor='mm')
    d.text((260, y), t, font=F('Black', 48), fill=VE, anchor='lm')
arrasta(d)
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-4.jpg', quality=94)

# 5 · chamada
b = fundo(); d = ImageDraw.Draw(b); pag(d, 5)
d.text((W / 2, 140), 'QUARTA, 20H', font=F('Black', 92), fill=NEON, anchor='mm')
d.text((W / 2, 235), 'GTA VI a partir de R$ 1,97', font=F('Black', 52), fill=BR, anchor='mm')
sombra(b, 340, 300, gta(400, 420)); d = ImageDraw.Draw(b)
d.rounded_rectangle((90, 770, W - 90, 1080), 40, fill=BR)
d.text((W / 2, 830), 'QUER O LINK PRA SE CADASTRAR?', font=F('Black', 40), fill=VM, anchor='mm')
d.text((W / 2, 935), 'Comenta GTA', font=F('Black', 100), fill=VE, anchor='mm')
d.text((W / 2, 1030), 'que eu te mando no direct', font=F('Medium', 38), fill=VM, anchor='mm')
d.text((W / 2, 1150), 'bônus só para o leilão do GTA VI, liberado depois', font=F('Medium', 28), fill=MENTA, anchor='mm')
d.text((W / 2, 1190), 'da conferência da equipe · regras completas no direct', font=F('Medium', 28), fill=MENTA, anchor='mm')
logo(b, (W - 170) // 2, 1225)
b.convert('RGB').save(f'{OUT}/CARROSSEL-campanha-5.jpg', quality=94)
print('ok')
