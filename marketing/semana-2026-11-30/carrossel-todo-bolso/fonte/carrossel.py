# Carrossel "TEM LOTE PRA TODO BOLSO" (02/12), para o feed e para impulsionar. Mesma campanha do vídeo da balança.
# Carga fechada: análise /resultado/9ovukvu3an6s (373 un., 115 produtos, R$ 199.862 nas lojas, R$ 97.000 a carga, é Saldo C).
# Lote em leilão: LZ-M57Q5V (22 itens, ~R$ 9.864 nas lojas pela soma do site, lance a partir de R$ 5.477, fecha sáb 05/12 15h07).
import os
CAR = '/home/user/Leil-onozaplivoo/marketing/semana-2026-11-30/carrossel-lotes/fonte/carrossel.py'
_meu = os.path.abspath(__file__); __file__ = CAR; exec(open(CAR).read().split('\n# 1 · CAPA')[0]); __file__ = _meu
OUT = os.path.dirname(os.path.dirname(_meu)); V = '/home/user/Leil-onozaplivoo/marketing/videos/2026-12-02-dois-lotes/fonte'
FT = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/dois/foto/m57.jpg'
BAL = Image.open(f'{V}/balanca.png').convert('RGB')
MOV = Image.open(f'{V}/moveis.png').convert('RGBA'); MOV = MOV.crop(MOV.getbbox())
PRO = Image.open(f'{V}/produtos.png').convert('RGBA'); PRO = PRO.crop(PRO.getbbox())
FOTO = Image.open(FT).convert('RGB'); FOTO.paste(FOTO.crop((560, 380, 600, 460)).filter(ImageFilter.GaussianBlur(12)), (590, 405))  # borra o "39" da caixa
LEIL2 = LEIL.copy(); LEIL2.thumbnail((230, 260))
def n(d, k, H=1350): d.text((W - 50, 60), f'{k}/6', font=F('Bold', 30), fill=MENTA, anchor='rm')
def etq(nome, preco, mult=None):
    f1, f2 = F('Bold', 28), AN(58); d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    w = int(max(d0.textlength(nome, font=f1), d0.textlength(preco, font=f2) + (100 if mult else 0)) + 56)
    s = Image.new('RGBA', (w + 6, 140)); d = ImageDraw.Draw(s); d.rounded_rectangle((0, 0, w, 130), 28, fill=BR, outline=VM, width=4)
    d.text((28, 36), nome, font=f1, fill=VM, anchor='lm'); d.text((28, 90), preco, font=f2, fill=VE, anchor='lm')
    if mult: x = 28 + d.textlength(preco, font=f2) + 18; d.rounded_rectangle((x, 68, x + 86, 112), 22, fill=OURO); d.text((x + 43, 90), mult, font=AN(36), fill=VE, anchor='mm')
    return s
def caixa_preco(b, y, loja, rot, valor, cor=OURO):
    d = ImageDraw.Draw(b)
    d.rounded_rectangle((60, y, 470, y + 190), 34, fill=BR); d.text((265, y + 48), 'NAS LOJAS', font=AN(40), fill=VM, anchor='mm')
    d.text((265, y + 128), loja, font=caber(loja, AN, 92, 370), fill=VE, anchor='mm'); d.line([(100, y + 140), (430, y + 112)], fill=VERM, width=8)
    d.rounded_rectangle((500, y - 14, 1020, y + 204), 40, fill=cor, outline=BR, width=5); d.text((760, y + 42), rot, font=AN(42), fill=VE, anchor='mm')
    d.text((760, y + 135), valor, font=caber(valor, AN, 112, 480), fill=VE, anchor='mm')

# 1 · CAPA: a balança
b = recorte(BAL, W, 1350, fy=.62).convert('RGBA'); g = Image.new('RGBA', (W, 1350)); gd = ImageDraw.Draw(g)
for y in range(460): gd.line([(0, y), (W, y)], fill=(5, 34, 21, int(200 * (1 - y / 460))))
b.alpha_composite(g); lg = LOGO.copy(); lg.thumbnail((200, 200)); b.alpha_composite(lg, (W - lg.width - 44, 36))
pil(ImageDraw.Draw(b), 250, 80, '● LOTES DA SEMANA', F('Black', 30), VERM, BR, 26)
cola(b, branco('TEM LOTE PRA', AN(130)), W / 2, 230); cola(b, ouro('TODO BOLSO!', AN(170)), W / 2, 390)
cola(b, pil_img := None or Image.new('RGBA', (1, 1)), 0, 0, sh=False)
d = ImageDraw.Draw(b); pil(d, 250, 760, 'PRA QUEM PENSA GRANDE', F('Black', 30), VERM, BR, 24); pil(d, 830, 800, 'PRA QUEM TÁ COMEÇANDO', F('Black', 30), NEON, VE, 24)
pil(d, W / 2, 1290, 'arrasta pro lado  →', F('Black', 34), NEON, VE, 36)
salva(b, '1-capa')

# 2 · CARGA FECHADA
b = fundo(1350); d = ImageDraw.Draw(b); n(d, 2)
pil(d, W / 2, 110, 'PRA QUEM PENSA GRANDE', F('Black', 32), VERM, BR, 28)
cola(b, branco('CARGA FECHADA', AN(120)), W / 2, 235); cola(b, ouro('373 PEÇAS', AN(150)), W / 2, 385)
m = MOV.copy(); m.thumbnail((640, 520)); cola(b, m, W / 2, 740)
for e, x, y, a in [(etq('Guarda-roupa casal', 'R$ 1.159', '×17'), 215, 560, -5), (etq('Cozinha compacta', 'R$ 1.614', '×5'), 870, 600, 5), (etq('Mesa + 4 cadeiras', 'R$ 2.381'), 215, 920, 4), (etq('DVD com karaokê', 'R$ 289', '×8'), 870, 940, -4)]: cola(b, e, x, y, a)
caixa_preco(b, 1080, 'R$ 199 MIL', 'ARREMATE AGORA', 'R$ 97 MIL')
salva(b, '2-carga-fechada')

# 3 · O QUE VEM NA CARGA
b = fundo(1350); d = ImageDraw.Draw(b); n(d, 3)
cola(b, branco('O QUE VEM', AN(120)), W / 2, 190); cola(b, ouro('NA CARGA', AN(150)), W / 2, 335); d = ImageDraw.Draw(b)
itens = [('🚪', 'Guarda-roupas de casal', 'vários modelos, com espelho'), ('🍳', 'Cozinhas compactas', 'armários de 5 a 8 portas'), ('🪑', 'Mesas com cadeiras', 'conjuntos de sala de jantar'),
         ('📀', 'DVD players', 'com USB e karaokê'), ('📦', 'E muito mais', '115 produtos diferentes · 373 unidades')]
for i, (e, t, s) in enumerate(itens):
    y = 500 + i * 150; d.rounded_rectangle((70, y - 60, W - 70, y + 60), 30, fill=(255, 255, 255, 240)); b.alpha_composite(emoji(e, 76), (100, int(y - 38))); d = ImageDraw.Draw(b)
    d.text((205, y - 18), t, font=F('Black', 40), fill=VE, anchor='lm'); d.text((205, y + 26), s, font=F('Bold', 28), fill=VM, anchor='lm')
pil(d, W / 2, 1240, 'R$ 97 MIL A CARGA INTEIRA', F('Black', 40), OURO, VE, 36)
d.text((W / 2, 1310), 'itens de devolução e com avaria, vendidos no estado · ideal para revenda e reparo', font=F('Medium', 24), fill=(190, 215, 200), anchor='mm')
salva(b, '3-o-que-vem-na-carga')

# 4 · LOTE EM LEILÃO
b = fundo(1350); d = ImageDraw.Draw(b); n(d, 4)
pil(d, W / 2, 110, 'PRA QUEM TÁ COMEÇANDO', F('Black', 32), NEON, VE, 28)
cola(b, branco('LEILÃO DE LOTE', AN(120)), W / 2, 235); cola(b, ouro('22 PRODUTOS', AN(150)), W / 2, 385)
p = PRO.copy(); p.thumbnail((620, 500)); cola(b, p, W / 2, 740)
for e, x, y, a in [(etq('Lavadora WAP 2500W', 'R$ 2.691'), 220, 560, -5), (etq('Lavadora Kärcher K5', 'R$ 997'), 860, 590, 5), (etq('Fechadura digital', 'R$ 504'), 200, 920, 4), (etq('Jogo de jantar 42 pç', 'R$ 877'), 870, 940, -4)]: cola(b, e, x, y, a)
caixa_preco(b, 1060, '~R$ 9.800', 'LANCE A PARTIR DE', 'R$ 5.477')
pil(ImageDraw.Draw(b), W / 2, 1305, 'O LEILÃO FECHA SÁBADO, 05/12, ÀS 15H', F('Black', 32), VERM, BR, 28)
salva(b, '4-lote-em-leilao')

# 5 · FOTO REAL DO LOTE
b = fundo(1350); d = ImageDraw.Draw(b); n(d, 5)
cola(b, branco('FOTO REAL', AN(120)), W / 2, 190); cola(b, ouro('DO LOTE', AN(150)), W / 2, 335)
cola(b, cartao_foto(FOTO, 940, 530, 12, 34), W / 2, 700, -1.5); d = ImageDraw.Draw(b)
lista = ['3 lavadoras de alta pressão', 'Fechadura digital e câmera de segurança', 'Furadeira e parafusadeira', '5 aparelhos de jantar', 'Secador, garrafa térmica e mais']
for i, t in enumerate(lista):
    y = 1030 + i * 58; d.ellipse((140, y - 14, 168, y + 14), fill=NEON); d.text((190, y), t, font=F('Black', 36), fill=BR, anchor='lm')
d.text((W / 2, 1320), 'devoluções de loja · pode vir com pequenas avarias', font=F('Medium', 24), fill=(190, 215, 200), anchor='mm')
salva(b, '5-foto-real-do-lote')

# 6 · CTA
b = fundo(1350, 760); d = ImageDraw.Draw(b); n(d, 6)
cola(b, branco('QUAL É', AN(140)), W / 2, 210); cola(b, ouro('O SEU?', AN(180)), W / 2, 380); d = ImageDraw.Draw(b)
for x, t1, t2, cor, ct in [(290, 'CARGA FECHADA', 'R$ 97 mil', OURO, VE), (790, 'LEILÃO DE LOTE', 'a partir de R$ 5.477', NEON, VE)]:
    d.rounded_rectangle((x - 230, 520, x + 230, 700), 36, fill=cor); d.text((x, 575), t1, font=AN(52), fill=ct, anchor='mm'); d.text((x, 645), t2, font=F('Black', 34), fill=ct, anchor='mm')
d.rounded_rectangle((110, 800, W - 110, 960), 80, fill=NEON, outline=BR, width=5); d.text((W / 2, 880), 'CHAMA NO WHATSAPP', font=AN(84), fill=VE, anchor='mm')
d.text((W / 2, 1035), '(21) 97190-4261', font=F('Black', 60), fill=BR, anchor='mm'); d.text((W / 2, 1100), 'ou toque no link da bio', font=F('Bold', 34), fill=MENTA, anchor='mm')
b.alpha_composite(LEIL2, (40, 1350 - LEIL2.height - 20)); lg = LOGO.copy(); lg.thumbnail((210, 210)); b.alpha_composite(lg, (W - lg.width - 50, 1350 - lg.height - 50))
salva(b, '6-chama-no-whatsapp')
