# Carrossel 2 v2 "93 GUARDA-ROUPAS NUMA CARGA SÓ" (03/12) — pedido da Natália: mais chamativo, com as fotos do site (lote LZ-KWNCJ8).
# Números da lista oficial do lote (fornecedor_lotes.itens): 373 un., R$ 199.862 nas lojas; guarda-roupas 93 un. = R$ 134.230;
# cozinhas 17 = R$ 20.625; mesas/jantar 11 = R$ 8.923; outros móveis 26 = R$ 13.295; outros itens 40 = R$ 12.991; suplementos 186 = R$ 9.798.
# Preço: R$ 97.000 (compre agora, sem data). Sem "lucro estimado". Aviso Saldo C em letra pequena. Stories com figurinha: arte alta.
import os
CAR = '/home/user/Leil-onozaplivoo/marketing/semana-2026-11-30/carrossel-lotes/fonte/carrossel.py'
_meu = os.path.abspath(__file__); __file__ = CAR; exec(open(CAR).read().split('\n# 1 · CAPA')[0]); __file__ = _meu
OUT = os.path.dirname(os.path.dirname(_meu)); KW = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/kw'
P = {n: Image.open(f'{KW}/{n}.webp').convert('RGB') for n in range(5501, 5507)}
N = 6
def pg(d, k): d.text((W - 50, 60), f'{k}/{N}', font=F('Bold', 30), fill=MENTA, anchor='rm')
def nota(d, t, y=1312): d.text((W / 2, y), t, font=F('Medium', 24), fill=(190, 215, 200), anchor='mm')
def card(n, w, h, pad=.06):  # foto de fundo branco dentro de um cartão branco, sem cortar o móvel
    im = P[n].copy(); im.thumbnail((int(w * (1 - 2 * pad)), int(h * (1 - 2 * pad))), Image.LANCZOS)
    c = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(c); d.rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=BR); c.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return c
def selo_qtd(b, txt, cx, cy, cor=OURO): s = Image.new('RGBA', (1, 1)); pil(ImageDraw.Draw(b), cx, cy, txt, AN(44), cor, VE, 26)

# 1 · CAPA
b = fundo(1350, 900); d = ImageDraw.Draw(b)
pil(d, W / 2, 80, 'VOCÊ TEM LOJA DE MÓVEIS?', F('Black', 34), VERM, BR, 30)
cola(b, ouro('93', AN(330)), W / 2, 300); cola(b, branco('GUARDA-ROUPAS', AN(128)), W / 2, 520); d = ImageDraw.Draw(b)
pil(d, W / 2, 640, 'NUMA CARGA SÓ', F('Black', 46), NEON, VE, 40)
for n, x, y, a in [(5501, 200, 920, -6), (5502, 450, 960, 3), (5504, 680, 950, -2), (5505, 900, 920, 6)]: cola(b, card(n, 300, 340), x, y, a)
d = ImageDraw.Draw(b); d.text((W / 2, 1170), 'e quanto custa tudo isso?', font=F('Black', 48), fill=OURO, anchor='mm')
pil(d, W / 2, 1265, 'arrasta pro lado  →', F('Black', 34), NEON, VE, 36)
salva(b, '1-capa-93-guarda-roupas')

# 2 · SÓ OS GUARDA-ROUPAS
b = fundo(1350); d = ImageDraw.Draw(b); pg(d, 2)
cola(b, branco('SÓ OS', AN(110)), W / 2, 150); cola(b, ouro('GUARDA-ROUPAS', AN(130)), W / 2, 280)
for i, n in enumerate([5501, 5502, 5505, 5504]):
    x = 300 + (i % 2) * 480; y = 530 + (i // 2) * 300; cola(b, card(n, 420, 280), x, y)
d = ImageDraw.Draw(b); d.rounded_rectangle((110, 1000, W - 110, 1220), 46, fill=(14, 30, 22), outline=OURO, width=8)
d.text((W / 2, 1045), 'NAS LOJAS, NOVOS', font=AN(48), fill=OURO, anchor='mm'); d.rounded_rectangle((160, 1080, W - 160, 1195), 26, fill=(160, 205, 150))
d.text((W / 2, 1138), 'R$ 134.230', font=AN(120), fill=(16, 40, 24), anchor='mm')
nota(d, 'fotos de modelos do lote · 93 unidades de vários modelos, de 3 a 8 portas', 1280)
salva(b, '2-so-os-guarda-roupas')

# 3 · E AINDA VEM
b = fundo(1350); d = ImageDraw.Draw(b); pg(d, 3)
cola(b, branco('E AINDA', AN(120)), W / 2, 170); cola(b, ouro('VEM MAIS!', AN(150)), W / 2, 310); d = ImageDraw.Draw(b)
linhas = [('🍳', '17 cozinhas compactas', 'R$ 20.625'), ('🪑', '11 mesas e conjuntos de jantar', 'R$ 8.923'), ('🛋️', '26 cômodas, sapateiras, racks…', 'R$ 13.295'),
          ('🍟', '40 itens de casa (air fryer e mais)', 'R$ 12.991'), ('💊', '186 potes de suplemento', 'R$ 9.798')]
for i, (e, t, v) in enumerate(linhas):
    y = 470 + i * 140; d.rounded_rectangle((70, y - 58, W - 70, y + 58), 30, fill=(255, 255, 255, 240)); b.alpha_composite(emoji(e, 70), (100, int(y - 36))); d = ImageDraw.Draw(b)
    d.text((195, y), t, font=F('Black', 36), fill=VE, anchor='lm'); d.text((W - 100, y), v, font=AN(48), fill=VM, anchor='rm')
pil(d, W / 2, 1200, '373 PEÇAS · R$ 199.862 NAS LOJAS', F('Black', 40), OURO, VE, 36)
nota(d, 'valor de cada grupo somando o preço de 1 unidade nova nas lojas')
salva(b, '3-e-ainda-vem-mais')

# 4 · GALERIA
b = fundo(1350); d = ImageDraw.Draw(b); pg(d, 4)
cola(b, branco('MODELOS', AN(120)), W / 2, 160); cola(b, ouro('QUE VENDEM', AN(140)), W / 2, 295)
cola(b, card(5506, 620, 560), 380, 700, -2); cola(b, card(5503, 400, 260), 820, 520, 4); cola(b, card(5502, 380, 360), 830, 880, -3)
d = ImageDraw.Draw(b)
for i, t in enumerate(['com espelho', 'portas de correr', 'de 3 a 8 portas', 'aéreos e cômodas']):
    x = 200 + (i % 2) * 420; y = 1110 + (i // 2) * 80; d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=NEON); d.text((x + 34, y), t, font=F('Black', 38), fill=BR, anchor='lm')
nota(d, 'fotos de modelos do lote, do site · itens de devolução e com avaria, vendidos no estado')
salva(b, '4-modelos-que-vendem')

# 5 · A CONTA
b = fundo(1350); d = ImageDraw.Draw(b); pg(d, 5)
cola(b, branco('A CARGA', AN(120)), W / 2, 170); cola(b, ouro('INTEIRA SAI POR', AN(120)), W / 2, 300)
cola(b, ouro('R$ 97 MIL', AN(230)), W / 2, 500); d = ImageDraw.Draw(b)
d.rounded_rectangle((110, 680, W - 110, 820), 36, fill=BR); d.text((160, 750), 'Nas lojas', font=F('Black', 44), fill=VM, anchor='lm'); d.text((W - 160, 750), 'R$ 199.862', font=AN(80), fill=VE, anchor='rm'); d.line([(600, 765), (W - 150, 735)], fill=VERM, width=8)
d.rounded_rectangle((110, 860, W - 110, 1060), 50, fill=NEON, outline=BR, width=5); d.text((W / 2, 925), 'MENOS DA METADE', font=AN(80), fill=VE, anchor='mm'); d.text((W / 2, 1010), 'do preço das lojas', font=F('Black', 44), fill=VE, anchor='mm')
d.text((W / 2, 1140), 'só os guarda-roupas já valem R$ 134 mil', font=F('Black', 42), fill=BR, anchor='mm')
nota(d, 'Saldo C: itens de devolução e com avaria, vendidos no estado · ideal para revenda e reparo')
salva(b, '5-a-conta')

# 6 · CTA
b = fundo(1350, 700); d = ImageDraw.Draw(b); pg(d, 6)
pil(d, W / 2, 120, 'UMA CARGA SÓ · QUEM CHEGAR PRIMEIRO LEVA', F('Black', 36), VERM, BR, 32)
cola(b, branco('ARREMATE AGORA', AN(130)), W / 2, 290); cola(b, ouro('POR R$ 97 MIL', AN(150)), W / 2, 450); d = ImageDraw.Draw(b)
for i, t in enumerate(['Loja de móveis e de usados', 'Montador e reformador', 'Revenda no Marketplace']):
    y = 600 + i * 66; d.ellipse((190, y - 15, 220, y + 15), fill=OURO); d.text((245, y), t, font=F('Black', 40), fill=BR, anchor='lm')
d.rounded_rectangle((110, 830, W - 110, 980), 75, fill=NEON, outline=BR, width=5); d.text((W / 2, 905), 'LIGUE PRO SEU GERENTE', font=AN(76), fill=VE, anchor='mm')
d.text((W / 2, 1050), 'ou chama no WhatsApp', font=F('Bold', 36), fill=MENTA, anchor='mm'); d.text((W / 2, 1115), '(21) 97190-4261', font=F('Black', 62), fill=BR, anchor='mm')
l = LEIL.copy(); l.thumbnail((210, 240)); b.alpha_composite(l, (40, 1350 - l.height - 20)); lg = LOGO.copy(); lg.thumbnail((200, 200)); b.alpha_composite(lg, (W - lg.width - 50, 1350 - lg.height - 50))
d = ImageDraw.Draw(b); d.text((W / 2, 1200), 'no site: Lote LZ-KWNCJ8', font=F('Bold', 32), fill=MENTA, anchor='mm')
salva(b, '6-arremate-agora')

# ---- STORIES ----
TELAS = [('1-capa-93-guarda-roupas', 'responde: quanto vale essa carga?', 1), ('2-so-os-guarda-roupas', 'e ainda vem mais  →', 0), ('3-e-ainda-vem-mais', 'olha os modelos  →', 0),
         ('4-modelos-que-vendem', 'agora o preço  →', 0), ('5-a-conta', 'é uma carga só!', 0), ('6-arremate-agora', 'toque no link e fale com a gente', 2)]
for i, (nome, chamada, extra) in enumerate(TELAS, 1):
    s = Image.open(f'{OUT}/{nome}.jpg').convert('RGBA')
    if i > 1: s.paste(s.crop((926, 25, 930, 95)).resize((150, 70)).filter(ImageFilter.GaussianBlur(3)), (930, 25))
    larg = 980 if extra == 0 else 800; s = s.resize((larg, int(1350 * larg / W)), Image.LANCZOS)
    mk = Image.new('L', s.size); ImageDraw.Draw(mk).rounded_rectangle((0, 0, s.width - 1, s.height - 1), 44, fill=255); c = Image.new('RGBA', s.size); c.paste(s, (0, 0), mk)
    st = fundo(1920); logo(st, 50 if extra else 70, 190 if extra else 220); cola(st, c, W / 2, 960 if extra == 0 else 700, a=160); d = ImageDraw.Draw(st)
    if extra == 0: pil(d, W / 2, 1640, chamada, F('Black', 36), NEON, VE, 38)
    else: pil(d, W / 2, 1250, chamada, F('Black', 34), OURO if extra == 1 else NEON, VE, 32); d.polygon([(W / 2 - 40, 1305), (W / 2 + 40, 1305), (W / 2, 1350)], fill=NEON)
    salva(st, f'STORY-{i}-{nome[2:]}')
