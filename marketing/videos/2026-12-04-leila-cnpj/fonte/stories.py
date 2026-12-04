# 4 stories (04/12) ligados ao Reels da Leila "Lojista: 2 jeitos de comprar estoque".
# Os que levam figurinha (1, 3 e 4) têm a arte mais alta e o espaço livre longe da lixeira (regra da Natália, 03/12).
import os
CAR = '/home/user/Leil-onozaplivoo/marketing/semana-2026-11-30/carrossel-lotes/fonte/carrossel.py'
_meu = os.path.abspath(__file__); __file__ = CAR; exec(open(CAR).read().split('\n# 1 · CAPA')[0]); __file__ = _meu
OUT = os.path.dirname(os.path.dirname(_meu)); C = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/cnpj'
H = 1920
GALPAO = Image.open(f'{C}/leila-galpao.png').convert('RGB'); RECORTE = Image.open(f'{C}/leila-recorte.png').convert('RGBA'); RECORTE = RECORTE.crop(RECORTE.getbbox())
def seta(d, y): d.polygon([(W / 2 - 40, y), (W / 2 + 40, y), (W / 2, y + 46)], fill=NEON)
def cartao(t1, t2, cor, w=440, h=250):
    s = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(s); d.rounded_rectangle((0, 0, w - 1, h - 1), 40, fill=cor, outline=BR, width=6)
    d.text((w / 2, 95), t1, font=caber(t1, AN, 76, w - 40), fill=VE, anchor='mm'); d.text((w / 2, 180), t2, font=F('Black', 34), fill=VE, anchor='mm'); return s

# 1 · gancho + enquete (texto em cima, rosto da Leila livre embaixo)
b = fundo(H); L = recorte(GALPAO, W, 1150, fy=.15).convert('RGBA'); m = Image.new('L', L.size, 255); md = ImageDraw.Draw(m)
for y in range(220): md.line([(0, y), (W, y)], fill=int(255 * y / 220)); md.line([(0, L.height - 1 - y), (W, L.height - 1 - y)], fill=int(255 * y / 220))
b.paste(L, (0, 560), m); logo(b, 50, 190); d = ImageDraw.Draw(b)
pil(d, W / 2, 270, 'LOJISTA,', AN(70), VERM, BR, 40)
cola(b, branco('PARA DE PAGAR CARO', caber('PARA DE PAGAR CARO', AN, 110, 900)), W / 2, 400); cola(b, ouro('NO SEU ESTOQUE!', AN(130)), W / 2, 535)
d = ImageDraw.Draw(b); pil(d, W / 2, 1150, '● VÍDEO NOVO NO FEED', F('Black', 38), VERM, BR, 34)
pil(d, W / 2, 1250, 'responde: onde você compra seu estoque?', F('Black', 34), OURO, VE, 32); seta(d, 1305)
salva(b, 'STORY-1-lojista-para-de-pagar-caro')

# 2 · os 2 jeitos
b = fundo(H); logo(b, 70, 220)
cola(b, branco('2 JEITOS DE', AN(130)), W / 2, 330); cola(b, ouro('COMPRAR ESTOQUE', caber('COMPRAR ESTOQUE', AN, 140, 940)), W / 2, 480)
cola(b, cartao('LEILÃO', 'dá lance · paga menos', OURO, 900, 230), W / 2, 760, -2)
d = ImageDraw.Draw(b); d.text((W / 2, 930), 'lote fechado, com hora pra fechar', font=F('Black', 40), fill=BR, anchor='mm')
cola(b, cartao('COMPRE AGORA', 'preço fixo · leva já', NEON, 900, 230), W / 2, 1140, 2)
d = ImageDraw.Draw(b); d.text((W / 2, 1310), 'cargas que nem vão pra leilão', font=F('Black', 40), fill=BR, anchor='mm')
r = RECORTE.copy(); r.thumbnail((380, 520)); b.alpha_composite(r, (W - r.width + 20, H - r.height - 140))
pil(d, 430, 1640, 'qual é o da sua loja?  →', F('Black', 38), NEON, VE, 36)
salva(b, 'STORY-2-dois-jeitos')

# 3 · amanhã 15h + contagem regressiva
b = fundo(H); logo(b, 50, 190)
pil(ImageDraw.Draw(b), W / 2, 300, 'LEILÃO DE LOTES', F('Black', 40), VERM, BR, 34)
cola(b, ouro('AMANHÃ', AN(220)), W / 2, 500); cola(b, branco('ÀS 15H', AN(200)), W / 2, 720)
d = ImageDraw.Draw(b)
for i, (v, t) in enumerate([('15', 'LOTES'), ('R$ 2.241', 'LANCE A PARTIR DE')]):
    x = 300 + i * 480; d.rounded_rectangle((x - 210, 880, x + 210, 1080), 36, fill=OURO if i == 0 else NEON)
    d.text((x, 945), t, font=AN(36 if i else 44), fill=VE, anchor='mm'); d.text((x, 1025), v, font=AN(76), fill=VE, anchor='mm')
pil(d, W / 2, 1180, 'eletrônicos · eletro · utilidades · móveis', F('Black', 36), BR, VE, 32)
pil(d, W / 2, 1270, 'ativa o lembrete pra não perder', F('Black', 34), OURO, VE, 32); seta(d, 1320)
salva(b, 'STORY-3-amanha-15h-contagem')

# 4 · chamada + link
b = fundo(H); logo(b, 50, 190)
r = RECORTE.copy(); r = r.crop((0, 0, r.width, int(r.height * .5))); r.thumbnail((760, 700)); mk = r.getchannel('A').copy(); md = ImageDraw.Draw(mk)
fade = Image.new('L', r.size, 255); fd = ImageDraw.Draw(fade)
for y in range(160): fd.line([(0, r.height - 1 - y), (r.width, r.height - 1 - y)], fill=int(255 * y / 160))
from PIL import ImageChops
r.putalpha(ImageChops.multiply(mk, fade)); b.alpha_composite(r, ((W - r.width) // 2, 230))
cola(b, branco('LIGA PRO SEU', AN(110)), W / 2, 960); cola(b, ouro('GERENTE DE CONTA', caber('GERENTE DE CONTA', AN, 120, 940)), W / 2, 1085)
d = ImageDraw.Draw(b); d.text((W / 2, 1185), 'e garante o lote da sua empresa', font=F('Black', 40), fill=BR, anchor='mm')
pil(d, W / 2, 1260, 'toque no link e fale com a gente', F('Black', 34), NEON, VE, 32); seta(d, 1310)
salva(b, 'STORY-4-liga-pro-gerente')
