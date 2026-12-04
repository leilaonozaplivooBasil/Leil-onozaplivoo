# Capas dos 2 posts separados (04/12). Texto dentro da área da grade do perfil (largura de texto até 880 px, y 240..1680).
import os
CAR = '/home/user/Leil-onozaplivoo/marketing/semana-2026-11-30/carrossel-lotes/fonte/carrossel.py'
_meu = os.path.abspath(__file__); __file__ = CAR; exec(open(CAR).read().split('\n# 1 · CAPA')[0]); __file__ = _meu
C = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad'; H = 1920
V = '/home/user/Leil-onozaplivoo/marketing/videos'
# POST 1 — carga de R$ 97 mil (foto de modelo do lote no quarto, marcada como ilustrativa)
q = Image.open(f'{C}/kw/q1.jpg').convert('RGB'); b = fundo(H); k = W / q.width; f = q.resize((W, int(q.height * k)), Image.LANCZOS)
m = Image.new('L', f.size, 255); md = ImageDraw.Draw(m)
for y in range(240): md.line([(0, y), (W, y)], fill=int(255 * y / 240)); md.line([(0, f.height - 1 - y), (W, f.height - 1 - y)], fill=int(255 * y / 240))
b.paste(f, (0, 700), m); d = ImageDraw.Draw(b)
pil(d, W / 2, 300, 'COMPRE AGORA · CARGA FECHADA', F('Black', 36), VERM, BR, 32)
cola(b, ouro('93 GUARDA-ROUPAS', caber('93 GUARDA-ROUPAS', AN, 140, 880)), W / 2, 450); cola(b, branco('NUMA CARGA SÓ', caber('NUMA CARGA SÓ', AN, 120, 880)), W / 2, 590)
d = ImageDraw.Draw(b); s = Image.new('RGBA', (860, 230)); sd = ImageDraw.Draw(s); sd.rounded_rectangle((0, 0, 859, 229), 44, fill=OURO, outline=BR, width=6)
sd.text((430, 70), '373 PEÇAS POR', font=AN(56), fill=VE, anchor='mm'); sd.text((430, 160), 'R$ 97 MIL', font=AN(120), fill=VE, anchor='mm'); cola(b, s, W / 2, 1450, -2)
d = ImageDraw.Draw(b); d.text((W / 2, 1640), 'foto ilustrativa de modelo do lote', font=F('Medium', 26), fill=MENTA, anchor='mm')
b.convert('RGB').save(f'{V}/2026-12-04-post1-carga-97mil/CAPA-post1-carga-97mil.jpg', quality=93)
# POST 2 — leilão de amanhã às 15h (Leila no galpão)
L = Image.open(f'{C}/cnpj/leila-galpao.png').convert('RGB'); b = fundo(H); Lr = recorte(L, W, H, fy=.35).convert('RGBA'); m = Image.new('L', Lr.size, 255); md = ImageDraw.Draw(m)
for y in range(300): md.line([(0, y), (W, y)], fill=int(255 * y / 300))
b.paste(Lr, (0, 420), m); g = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(g)
for y in range(H): gd.line([(0, y), (W, y)], fill=(5, 34, 21, int(225 * min(1, max(0, (y - 1250) / 350)))))
b.alpha_composite(g); d = ImageDraw.Draw(b)
pil(d, W / 2, 300, 'LEILÃO DE LOTES', AN(64), VERM, BR, 40)
cola(b, ouro('AMANHÃ · 15H', caber('AMANHÃ · 15H', AN, 150, 880)), W / 2, 450); cola(b, branco('15 LOTES', AN(120)), W / 2, 590)
s = Image.new('RGBA', (860, 210)); sd = ImageDraw.Draw(s); sd.rounded_rectangle((0, 0, 859, 209), 44, fill=NEON, outline=BR, width=6)
sd.text((430, 62), 'LANCES A PARTIR DE', font=AN(52), fill=VE, anchor='mm'); sd.text((430, 145), 'R$ 2.241', font=AN(100), fill=VE, anchor='mm'); cola(b, s, W / 2, 1430, -2)
d = ImageDraw.Draw(b); pil(d, W / 2, 1600, 'eletrônicos · eletro · utilidades · móveis', F('Black', 34), BR, VE, 30)
b.convert('RGB').save(f'{V}/2026-12-04-post2-leilao-sabado/CAPA-post2-leilao-sabado.jpg', quality=93)
print('ok')
