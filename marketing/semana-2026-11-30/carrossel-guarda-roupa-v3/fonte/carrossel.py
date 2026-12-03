# Carrossel v3 (03/12) "Como um guarda-roupa de loja sai por menos da metade?" — feito para PARAR O DEDO e GANHAR SEGUIDOR.
# Fotos: modelos do lote LZ-KWNCJ8 (site) colocados num quarto (troca de fundo no Magnific) = foto ilustrativa, marcada.
# Narrativa: pergunta (curiosidade) -> resposta honesta (devolução) -> escala (93) -> conta -> quem compra -> SEGUE A GENTE.
import os
CAR = '/home/user/Leil-onozaplivoo/marketing/semana-2026-11-30/carrossel-lotes/fonte/carrossel.py'
_meu = os.path.abspath(__file__); __file__ = CAR; exec(open(CAR).read().split('\n# 1 · CAPA')[0]); __file__ = _meu
OUT = os.path.dirname(os.path.dirname(_meu)); KW = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/kw'
Q = {i: Image.open(f'{KW}/q{i}.jpg').convert('RGB') for i in (1, 2, 3)}
P = {n: Image.open(f'{KW}/{n}.webp').convert('RGB') for n in range(5501, 5507)}
N, H = 7, 1350
def pg(d, k): d.text((W - 50, 60), f'{k}/{N}', font=F('Bold', 30), fill=BR, anchor='rm')
def nota(d, t, y=1318, cor=(220, 235, 225)): d.text((W / 2, y), t, font=F('Medium', 24), fill=cor, anchor='mm')
def foto_cheia(im, fy=.5, topo=0.0, base=0.0, cor=(5, 30, 18), onde='baixo'):
    # a foto inteira (o móvel todo aparece), na largura da tela, colada embaixo ou em cima, com degradê para o verde
    b = fundo(H); k = W / im.width; f = im.resize((W, int(im.height * k)), Image.LANCZOS).convert('RGBA')
    y0 = H - f.height if onde == 'baixo' else 0
    m = Image.new('L', f.size, 255); md = ImageDraw.Draw(m); fade = 260
    for y in range(fade):
        v = int(255 * y / fade)
        if onde == 'baixo': md.line([(0, y), (W, y)], fill=v)
        else: md.line([(0, f.height - 1 - y), (W, f.height - 1 - y)], fill=v)
    b.paste(f, (0, y0), m); return b
def faixa(d, y, t, f, fu, co, px=34): pil(d, W / 2, y, t, f, fu, co, px)

# 1 · CAPA — a pergunta
b = foto_cheia(Q[1]); d = ImageDraw.Draw(b)
# capa dentro da área que aparece na grade do perfil (3:4, corta ~70px de cada lado): títulos até 880px
cola(b, branco('COMO UM', AN(110)), W / 2, 130); cola(b, branco('GUARDA-ROUPA DE LOJA', caber('GUARDA-ROUPA DE LOJA', AN, 100, 880)), W / 2, 245)
cola(b, ouro('SAI POR MENOS', caber('SAI POR MENOS', AN, 130, 880)), W / 2, 380); cola(b, ouro('DA METADE?', AN(150)), W / 2, 530); d = ImageDraw.Draw(b)
faixa(d, 1180, 'e não é 1… são 93 😳'.replace(' 😳', ''), F('Black', 44), VERM, BR)
faixa(d, 1270, 'arrasta que eu te explico  →', F('Black', 34), NEON, VE)
nota(d, 'foto ilustrativa de modelo do lote', 1325)
salva(b, '1-capa-como-sai-por-menos')

# 2 · A RESPOSTA — devolução
b = foto_cheia(Q[2], onde='cima'); d = ImageDraw.Draw(b); pg(d, 2)
faixa(d, 640, 'A RESPOSTA', AN(54), OURO, VE, 30)
cola(b, branco('DEVOLUÇÃO.', AN(170)), W / 2, 780); d = ImageDraw.Draw(b)
for i, t in enumerate(['O cliente devolveu, a caixa amassou ou tem marca de uso.', 'A loja não pode vender como novo…', '…então vende a carga inteira de uma vez, bem abaixo.']):
    d.text((W / 2, 930 + i * 70), t, font=F('Black', 38) if i < 2 else F('Black', 40), fill=BR if i < 2 else OURO, anchor='mm')
nota(d, 'itens de devolução e com avaria, vendidos no estado · foto ilustrativa')
salva(b, '2-a-resposta-devolucao')

# 3 · ESCALA — são 93
b = fundo(H);
tiles = [5501, 5502, 5505, 5504, 5506, 5503]
for i, n in enumerate(tiles):
    x0 = 20 + (i % 3) * 350; y0 = 330 + (i // 3) * 420; t = Image.new('RGB', (340, 410), BR); im = P[n].copy(); im.thumbnail((310, 380)); t.paste(im, ((340 - im.width) // 2, (410 - im.height) // 2))
    m = Image.new('L', t.size); ImageDraw.Draw(m).rounded_rectangle((0, 0, 339, 409), 26, fill=255); b.paste(t, (x0, y0), m)
d = ImageDraw.Draw(b); pg(d, 3)
cola(b, branco('E NÃO É UM.', AN(110)), W / 2, 130); cola(b, ouro('SÃO 93!', AN(160)), W / 2, 255); d = ImageDraw.Draw(b)
faixa(d, 1225, '93 GUARDA-ROUPAS · R$ 134 MIL NAS LOJAS', F('Black', 40), OURO, VE)
nota(d, 'modelos do lote, fotos do site · vários modelos, de 3 a 8 portas', 1300, MENTA)
salva(b, '3-sao-93')

# 4 · E AINDA VEM
b = fundo(H); d = ImageDraw.Draw(b); pg(d, 4)
cola(b, branco('E AINDA', AN(120)), W / 2, 160); cola(b, ouro('VEM MAIS', AN(150)), W / 2, 300); d = ImageDraw.Draw(b)
linhas = [('🍳', '17 cozinhas compactas'), ('🪑', '11 mesas e conjuntos de jantar'), ('🛋️', '26 cômodas, sapateiras e racks'), ('🍟', '40 itens de casa (air fryer e mais)'), ('💊', '186 potes de suplemento')]
for i, (e, t) in enumerate(linhas):
    y = 470 + i * 135; d.rounded_rectangle((70, y - 56, W - 70, y + 56), 30, fill=(255, 255, 255, 240)); b.alpha_composite(emoji(e, 70), (100, int(y - 36))); d = ImageDraw.Draw(b)
    d.text((195, y), t, font=F('Black', 40), fill=VE, anchor='lm')
faixa(d, 1180, '373 PEÇAS NUMA CARGA SÓ', AN(64), NEON, VE)
nota(d, 'lista oficial do lote', 1300, MENTA)
salva(b, '4-e-ainda-vem-mais')

# 5 · A CONTA
b = fundo(H, 700); d = ImageDraw.Draw(b); pg(d, 5)
cola(b, branco('NAS LOJAS:', AN(110)), W / 2, 180); d = ImageDraw.Draw(b)
d.text((W / 2, 340), 'R$ 199.862', font=AN(170), fill=(230, 230, 225), anchor='mm'); d.line([(150, 370), (W - 150, 310)], fill=VERM, width=14)
cola(b, branco('A CARGA INTEIRA:', AN(110)), W / 2, 540); cola(b, ouro('R$ 97 MIL', AN(250)), W / 2, 740); d = ImageDraw.Draw(b)
faixa(d, 960, 'MENOS DA METADE DO PREÇO', AN(70), NEON, VE, 40)
d.text((W / 2, 1090), 'só os guarda-roupas já valem R$ 134 mil', font=F('Black', 44), fill=BR, anchor='mm')
nota(d, 'Saldo C: itens de devolução e com avaria, vendidos no estado', 1300, MENTA)
salva(b, '5-a-conta')

# 6 · QUEM COMPRA (conteúdo que ensina = motivo para seguir)
b = foto_cheia(Q[3]); d = ImageDraw.Draw(b); pg(d, 6)
cola(b, branco('É ASSIM QUE', AN(110)), W / 2, 150); cola(b, ouro('LOJA DE MÓVEIS', AN(120)), W / 2, 275); cola(b, branco('COMPRA ESTOQUE', AN(110)), W / 2, 395); d = ImageDraw.Draw(b)
for i, t in enumerate(['Compra a carga fechada, de uma vez', 'Confere, monta e expõe na loja', 'Vende peça por peça, no preço dela']):
    y = 960 + i * 90; d.rounded_rectangle((110, y - 38, W - 110, y + 38), 38, fill=(255, 255, 255, 235)); d.ellipse((130, y - 26, 182, y + 26), fill=OURO)
    d.text((156, y), str(i + 1), font=AN(40), fill=VE, anchor='mm'); d.text((205, y), t, font=F('Black', 38), fill=VE, anchor='lm')
nota(d, 'foto ilustrativa de modelo do lote')
salva(b, '6-assim-loja-compra-estoque')

# 7 · SEGUE + CHAMADA
b = fundo(H, 650); d = ImageDraw.Draw(b); pg(d, 7)
cola(b, branco('TODA SEMANA', AN(120)), W / 2, 170); cola(b, branco('A GENTE MOSTRA', AN(120)), W / 2, 295); cola(b, ouro('UM LOTE ASSIM', AN(140)), W / 2, 435); d = ImageDraw.Draw(b)
d.rounded_rectangle((110, 560, W - 110, 720), 80, fill=NEON, outline=BR, width=5); d.text((W / 2, 640), 'SEGUE O PERFIL', font=AN(96), fill=VE, anchor='mm')
d.text((W / 2, 780), 'pra não perder o próximo 🔔'.replace(' 🔔', ''), font=F('Black', 44), fill=BR, anchor='mm')
d.line([(160, 870), (W - 160, 870)], fill=(255, 255, 255, 80), width=3)
d.text((W / 2, 940), 'Quer essa carga de R$ 97 mil?', font=F('Black', 42), fill=OURO, anchor='mm')
d.text((W / 2, 1005), 'Liga pro seu gerente ou chama no WhatsApp', font=F('Bold', 36), fill=MENTA, anchor='mm')
d.text((W / 2, 1075), '(21) 97190-4261', font=F('Black', 60), fill=BR, anchor='mm')
l = LEIL.copy(); l.thumbnail((210, 240)); b.alpha_composite(l, (40, H - l.height - 20)); lg = LOGO.copy(); lg.thumbnail((200, 200)); b.alpha_composite(lg, (W - lg.width - 50, H - lg.height - 50))
salva(b, '7-segue-o-perfil')

# ---- STORIES (figurinha: arte mais alta, espaço livre longe da lixeira) ----
TELAS = [('1-capa-como-sai-por-menos', 'responde: você sabe por quê?', 1), ('2-a-resposta-devolucao', 'e não é um só  →', 0), ('3-sao-93', 'e ainda vem mais  →', 0),
         ('4-e-ainda-vem-mais', 'agora a conta  →', 0), ('5-a-conta', 'é assim que loja compra  →', 0), ('6-assim-loja-compra-estoque', 'segue pra ver o próximo  →', 0),
         ('7-segue-o-perfil', 'toque no link e fale com a gente', 2)]
for i, (nome, chamada, extra) in enumerate(TELAS, 1):
    s = Image.open(f'{OUT}/{nome}.jpg').convert('RGBA')
    if i > 1: ImageDraw.Draw(s).rectangle((960, 30, 1060, 90), fill=s.getpixel((950, 60)))
    larg = 980 if extra == 0 else 800; s = s.resize((larg, int(1350 * larg / W)), Image.LANCZOS)
    mk = Image.new('L', s.size); ImageDraw.Draw(mk).rounded_rectangle((0, 0, s.width - 1, s.height - 1), 44, fill=255); c = Image.new('RGBA', s.size); c.paste(s, (0, 0), mk)
    st = fundo(1920); logo(st, 50 if extra else 70, 190 if extra else 220); cola(st, c, W / 2, 960 if extra == 0 else 700, a=160); d = ImageDraw.Draw(st)
    if extra == 0: pil(d, W / 2, 1640, chamada, F('Black', 36), NEON, VE, 38)
    else: pil(d, W / 2, 1250, chamada, F('Black', 34), OURO if extra == 1 else NEON, VE, 32); d.polygon([(W / 2 - 40, 1305), (W / 2 + 40, 1305), (W / 2, 1350)], fill=NEON)
    salva(st, f'STORY-{i}-{nome[2:]}')
