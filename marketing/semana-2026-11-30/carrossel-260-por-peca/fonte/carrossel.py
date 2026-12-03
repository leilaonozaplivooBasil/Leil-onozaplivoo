# Carrossel 2 "R$ 260 POR PEÇA" (03/12) — funil dono de loja, carga fechada (análise /resultado/9ovukvu3an6s).
# Números: 373 unidades, 115 produtos, R$ 199.862 nas lojas, R$ 97.000 a carga -> R$ 260 por peça NA MÉDIA (97.000 / 373).
# Honestidade: a média inclui 186 potes de suplemento; aparecem na lista. Sem foto real da carga (galpões não abrem): ilustração marcada.
# Stories: os que levam figurinha (1 e 6) saem com a arte mais alta e espaço livre longe da lixeira (regra da Natália, 03/12).
import os
CAR = '/home/user/Leil-onozaplivoo/marketing/semana-2026-11-30/carrossel-lotes/fonte/carrossel.py'
_meu = os.path.abspath(__file__); __file__ = CAR; exec(open(CAR).read().split('\n# 1 · CAPA')[0]); __file__ = _meu
OUT = os.path.dirname(os.path.dirname(_meu)); V = '/home/user/Leil-onozaplivoo/marketing/videos/2026-12-02-dois-lotes/fonte'
MOV = Image.open(f'{V}/moveis.png').convert('RGBA'); MOV = MOV.crop(MOV.getbbox())
N = 6
def pg(d, k): d.text((W - 50, 60), f'{k}/{N}', font=F('Bold', 30), fill=MENTA, anchor='rm')
def nota(d, t, y=1312): d.text((W / 2, y), t, font=F('Medium', 24), fill=(190, 215, 200), anchor='mm')

# 1 · CAPA
b = fundo(1350, 620); m = MOV.copy(); m.thumbnail((900, 700)); m.putalpha(m.getchannel('A').point(lambda v: int(v * .35))); cola(b, m, W / 2, 900, sh=False)
d = ImageDraw.Draw(b); pil(d, W / 2, 90, 'VOCÊ TEM LOJA DE MÓVEIS?', F('Black', 36), VERM, BR, 32)
cola(b, ouro('R$ 260', AN(300)), W / 2, 360); cola(b, branco('POR PEÇA', AN(150)), W / 2, 590); d = ImageDraw.Draw(b)
d.text((W / 2, 720), 'na média, numa carga fechada com 373 peças', font=F('Black', 40), fill=BR, anchor='mm')
d.text((W / 2, 780), 'guarda-roupas, cozinhas, mesas e mais', font=F('Bold', 36), fill=MENTA, anchor='mm')
d.rounded_rectangle((150, 900, W - 150, 1080), 40, fill=BR); d.text((W / 2, 960), 'guarda-roupa que custa', font=F('Black', 38), fill=VM, anchor='mm'); d.text((W / 2, 1030), 'R$ 1.159 NA LOJA', font=AN(70), fill=VE, anchor='mm')
d.text((W / 2, 1160), 'como assim?', font=F('Black', 50), fill=OURO, anchor='mm')
pil(d, W / 2, 1265, 'arrasta pro lado  →', F('Black', 34), NEON, VE, 36)
salva(b, '1-capa-260-por-peca')

# 2 · UMA CARGA FECHADA
b = fundo(1350); d = ImageDraw.Draw(b); pg(d, 2)
cola(b, branco('UMA CARGA', AN(120)), W / 2, 180); cola(b, ouro('FECHADA', AN(160)), W / 2, 330)
m = MOV.copy(); m.thumbnail((720, 560)); cola(b, m, W / 2, 720); d = ImageDraw.Draw(b)
for i, (v, t) in enumerate([('373', 'PEÇAS'), ('115', 'PRODUTOS')]):
    x = 300 + i * 480; d.rounded_rectangle((x - 200, 1040, x + 200, 1220), 36, fill=OURO if i == 0 else NEON)
    d.text((x, 1110), v, font=AN(110), fill=VE, anchor='mm'); d.text((x, 1190), t, font=AN(40), fill=VE, anchor='mm')
nota(d, 'imagem ilustrativa · a carga sai direto do galpão, sem visita')
salva(b, '2-uma-carga-fechada')

# 3 · PRODUTO A PRODUTO
b = fundo(1350); d = ImageDraw.Draw(b); pg(d, 3)
cola(b, branco('O QUE VEM', AN(120)), W / 2, 170); cola(b, ouro('NA CARGA', AN(150)), W / 2, 310); d = ImageDraw.Draw(b)
itens = [('Guarda-roupa casal 6 portas', '×17', 'R$ 1.159'), ('Cozinha compacta 7 portas', '×5', 'R$ 1.614'), ('Guarda-roupa 3 portas de correr', '×5', 'R$ 1.597'),
         ('Guarda-roupa casal 4 portas', '×5', 'R$ 1.234'), ('Mesa com 4 cadeiras', '×1', 'R$ 2.381'), ('DVD player com karaokê', '×8', 'R$ 289'), ('Suplemento vitamínico (pote)', '×186', 'R$ 52')]
d.text((110, 430), 'PRODUTO', font=AN(32), fill=MENTA, anchor='lm'); d.text((760, 430), 'QTD', font=AN(32), fill=MENTA, anchor='mm'); d.text((W - 110, 430), 'NA LOJA', font=AN(32), fill=MENTA, anchor='rm')
for i, (t, q, p) in enumerate(itens):
    y = 510 + i * 100; d.rounded_rectangle((80, y - 42, W - 80, y + 42), 30, fill=(255, 255, 255, 240))
    d.text((110, y), t, font=F('Black', 34), fill=VE, anchor='lm'); d.rounded_rectangle((710, y - 26, 810, y + 26), 26, fill=OURO); d.text((760, y), q, font=AN(36), fill=VE, anchor='mm')
    d.text((W - 110, y), p, font=AN(46), fill=VM, anchor='rm')
pil(d, W / 2, 1240, 'e mais 108 produtos · lista completa com o gerente', F('Black', 32), BR, VE, 30)
nota(d, 'preço de 1 unidade nova nas lojas, lido na análise do lote')
salva(b, '3-produto-a-produto')

# 4 · A CONTA
b = fundo(1350); d = ImageDraw.Draw(b); pg(d, 4)
cola(b, branco('A CONTA', AN(130)), W / 2, 170); cola(b, ouro('DO REVENDEDOR', AN(130)), W / 2, 310); d = ImageDraw.Draw(b)
d.rounded_rectangle((110, 440, W - 110, 600), 36, fill=BR); d.text((160, 520), 'Nas lojas', font=F('Black', 44), fill=VM, anchor='lm'); d.text((W - 160, 520), 'R$ 199.862', font=AN(80), fill=VE, anchor='rm'); d.line([(600, 535), (W - 150, 505)], fill=VERM, width=8)
d.rounded_rectangle((110, 640, W - 110, 800), 36, fill=OURO); d.text((160, 720), 'A carga', font=F('Black', 44), fill=VE, anchor='lm'); d.text((W - 160, 720), 'R$ 97.000', font=AN(90), fill=VE, anchor='rm')
d.text((W / 2, 870), '÷ 373 peças', font=AN(80), fill=BR, anchor='mm')
d.rounded_rectangle((110, 940, W - 110, 1160), 50, fill=NEON, outline=BR, width=5); d.text((W / 2, 1010), 'DÁ UNS', font=AN(54), fill=VE, anchor='mm'); d.text((W / 2, 1100), 'R$ 260 POR PEÇA', font=AN(110), fill=VE, anchor='mm')
d.text((W / 2, 1230), 'na média · a carga inteira, num arremate só', font=F('Black', 36), fill=BR, anchor='mm')
nota(d, 'média de todas as peças, incluindo os itens mais baratos')
salva(b, '4-a-conta')

# 5 · PRA QUEM É
b = fundo(1350); d = ImageDraw.Draw(b); pg(d, 5)
cola(b, branco('PRA QUEM', AN(130)), W / 2, 190); cola(b, ouro('É ESSA CARGA?', AN(140)), W / 2, 340); d = ImageDraw.Draw(b)
for i, (e, t, s) in enumerate([('🛋️', 'LOJA DE MÓVEIS', 'abastece o estoque de uma vez'), ('🔧', 'MONTADOR E REFORMADOR', 'conserta, monta e revende'), ('🛒', 'REVENDA NO MARKETPLACE', 'peça por peça, na sua cidade'), ('📦', 'LOJA DE USADOS', 'mercadoria pra girar no fim de ano')]):
    y = 520 + i * 185; d.rounded_rectangle((90, y - 78, W - 90, y + 78), 40, fill=(255, 255, 255, 240)); b.alpha_composite(emoji(e, 100), (125, int(y - 50))); d = ImageDraw.Draw(b)
    d.text((260, y - 20), t, font=AN(56), fill=VE, anchor='lm'); d.text((262, y + 40), s, font=F('Bold', 32), fill=VM, anchor='lm')
nota(d, 'itens de devolução e com avaria, vendidos no estado · ideal para revenda e reparo')
salva(b, '5-pra-quem-e')

# 6 · CTA
b = fundo(1350, 700); d = ImageDraw.Draw(b); pg(d, 6)
pil(d, W / 2, 130, 'UMA CARGA SÓ · QUEM CHEGAR PRIMEIRO LEVA', F('Black', 36), VERM, BR, 32)
cola(b, branco('ARREMATE AGORA', AN(130)), W / 2, 300); cola(b, ouro('POR R$ 97 MIL', AN(150)), W / 2, 460); d = ImageDraw.Draw(b)
d.text((W / 2, 600), '373 peças · R$ 199 mil nas lojas', font=F('Black', 44), fill=BR, anchor='mm')
d.rounded_rectangle((110, 700, W - 110, 860), 80, fill=NEON, outline=BR, width=5); d.text((W / 2, 780), 'LIGUE PRO SEU GERENTE', font=AN(76), fill=VE, anchor='mm')
d.text((W / 2, 940), 'ou chama no WhatsApp', font=F('Bold', 36), fill=MENTA, anchor='mm'); d.text((W / 2, 1010), '(21) 97190-4261', font=F('Black', 62), fill=BR, anchor='mm')
l = LEIL.copy(); l.thumbnail((220, 250)); b.alpha_composite(l, (40, 1350 - l.height - 20)); lg = LOGO.copy(); lg.thumbnail((200, 200)); b.alpha_composite(lg, (W - lg.width - 50, 1350 - lg.height - 50))
salva(b, '6-arremate-agora')

# ---- STORIES ----
TELAS = [('1-capa-260-por-peca', 'responde: quanto você pagaria por peça?', 1), ('2-uma-carga-fechada', 'olha o que vem  →', 0), ('3-produto-a-produto', 'agora a conta  →', 0),
         ('4-a-conta', 'pra quem é essa carga?  →', 0), ('5-pra-quem-e', 'é uma carga só!', 0), ('6-arremate-agora', 'toque no link e fale com a gente', 2)]
for i, (nome, chamada, extra) in enumerate(TELAS, 1):
    s = Image.open(f'{OUT}/{nome}.jpg').convert('RGBA')
    if i > 1: s.paste(s.crop((926, 25, 930, 95)).resize((150, 70)).filter(ImageFilter.GaussianBlur(3)), (930, 25))
    larg = 980 if extra == 0 else 800; s = s.resize((larg, int(1350 * larg / W)), Image.LANCZOS)
    mk = Image.new('L', s.size); ImageDraw.Draw(mk).rounded_rectangle((0, 0, s.width - 1, s.height - 1), 44, fill=255); c = Image.new('RGBA', s.size); c.paste(s, (0, 0), mk)
    st = fundo(1920); logo(st, 50 if extra else 70, 190 if extra else 220); cola(st, c, W / 2, 960 if extra == 0 else 700, a=160); d = ImageDraw.Draw(st)
    if extra == 0: pil(d, W / 2, 1640, chamada, F('Black', 36), NEON, VE, 38)
    else: pil(d, W / 2, 1250, chamada, F('Black', 34), OURO if extra == 1 else NEON, VE, 32); d.polygon([(W / 2 - 40, 1305), (W / 2 + 40, 1305), (W / 2, 1350)], fill=NEON)
    salva(st, f'STORY-{i}-{nome[2:]}')
