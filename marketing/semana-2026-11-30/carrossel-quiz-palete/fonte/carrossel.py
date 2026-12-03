# Carrossel QUIZ "Quanto você pagaria nesse palete?" (03/12) — funil novo para DONO DE LOJA. Lote LZ-M57Q5V (leilão, fecha sáb 05/12 15h07).
# Só o que temos: 1 foto real do palete + lista oficial com preço das lojas (soma ~R$ 9.864) + ilustração da campanha.
# Sem foto de catálogo de terceiros. Aviso de devolução/avaria nas telas de preço.
import os
CAR = '/home/user/Leil-onozaplivoo/marketing/semana-2026-11-30/carrossel-lotes/fonte/carrossel.py'
_meu = os.path.abspath(__file__); __file__ = CAR; exec(open(CAR).read().split('\n# 1 · CAPA')[0]); __file__ = _meu
OUT = os.path.dirname(os.path.dirname(_meu)); V = '/home/user/Leil-onozaplivoo/marketing/videos/2026-12-02-dois-lotes/fonte'
FOTO = Image.open('/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/dois/foto/m57.jpg').convert('RGB')
_bx = (625, 408, 690, 452); FOTO.paste(FOTO.crop(_bx).filter(ImageFilter.GaussianBlur(10)), _bx[:2])  # borra o "39" da caixa
PRO = Image.open(f'{V}/produtos.png').convert('RGBA'); PRO = PRO.crop(PRO.getbbox())
N = 6
def pg(d, k): d.text((W - 50, 60), f'{k}/{N}', font=F('Bold', 30), fill=MENTA, anchor='rm')
def aviso(d, y=1312): d.text((W / 2, y), 'devoluções de loja · podem vir com pequenas avarias · vendidos no estado', font=F('Medium', 24), fill=(190, 215, 200), anchor='mm')
def seta_curva(d, p0, p1, cor=OURO, w=10):
    (x0, y0), (x1, y1) = p0, p1; pts = [(x0 + (x1 - x0) * t + 60 * np.sin(np.pi * t), y0 + (y1 - y0) * t) for t in np.linspace(0, 1, 30)]
    d.line(pts, fill=cor, width=w, joint='curve'); ang = np.arctan2(y1 - pts[-3][1], x1 - pts[-3][0])
    d.polygon([(x1, y1), (x1 - 40 * np.cos(ang - .45), y1 - 40 * np.sin(ang - .45)), (x1 - 40 * np.cos(ang + .45), y1 - 40 * np.sin(ang + .45))], fill=cor)

# 1 · CAPA: a foto real, grande, e a pergunta
b = recorte(FOTO, W, 1350, fx=.42, fy=.5).convert('RGBA'); g = Image.new('RGBA', (W, 1350)); gd = ImageDraw.Draw(g)
for y in range(1350):
    a = max(0, 1 - y / 560) * 235 + max(0, (y - 930) / 420) * 235; gd.line([(0, y), (W, y)], fill=(5, 34, 21, int(min(235, a))))
b.alpha_composite(g); d = ImageDraw.Draw(b)
pil(d, W / 2, 90, '🏪 VOCÊ TEM LOJA?'.replace('🏪 ', ''), F('Black', 36), VERM, BR, 32)
cola(b, branco('QUANTO VOCÊ', AN(118)), W / 2, 220); cola(b, branco('PAGARIA NESSE', AN(118)), W / 2, 345); cola(b, ouro('PALETE?', AN(170)), W / 2, 495)
d = ImageDraw.Draw(b); pil(d, W / 2, 1080, '22 produtos de loja · foto real', F('Black', 38), BR, VE, 32)
d.text((W / 2, 1170), 'comenta o seu palpite 👇'.replace(' 👇', ''), font=F('Black', 46), fill=OURO, anchor='mm')
pil(d, W / 2, 1270, 'a resposta tá no final  →', F('Black', 34), NEON, VE, 36)
salva(b, '1-capa-quanto-voce-pagaria')

# 2 · O QUE TEM DENTRO
b = fundo(1350); d = ImageDraw.Draw(b); pg(d, 2)
cola(b, branco('O QUE TEM', AN(120)), W / 2, 170); cola(b, ouro('DENTRO?', AN(150)), W / 2, 310)
c = cartao_foto(FOTO, 900, 506, 12, 34); cola(b, c, W / 2, 680, -1.5); d = ImageDraw.Draw(b)
seta_curva(d, (720, 1005), (400, 850)); pil(d, 740, 1040, 'Kärcher K5 · R$ 997 nas lojas', F('Black', 32), OURO, VE, 26)
lista = [('3 lavadoras de alta pressão', 'até R$ 2.691'), ('Fechadura digital + câmera Wi-Fi', 'R$ 504 · R$ 596'), ('5 aparelhos de jantar', 'até R$ 877'), ('Furadeira, parafusadeira, secador…', 'e mais 12 itens')]
for i, (t, p) in enumerate(lista):
    y = 1110 + i * 50; d.ellipse((90, y - 12, 114, y + 12), fill=NEON); d.text((132, y), t, font=F('Black', 32), fill=BR, anchor='lm'); d.text((W - 80, y), p, font=F('Bold', 28), fill=OURO, anchor='rm')
aviso(d)
salva(b, '2-o-que-tem-dentro')

# 3 · SÓ OS 3 MAIS CAROS
b = fundo(1350); d = ImageDraw.Draw(b); pg(d, 3)
cola(b, branco('SÓ OS 3', AN(120)), W / 2, 170); cola(b, ouro('MAIS CAROS…', AN(150)), W / 2, 310)
p = PRO.copy(); p.thumbnail((560, 430)); cola(b, p, W / 2, 620)
for i, (t, v) in enumerate([('Lavadora WAP 2500W', 'R$ 2.691'), ('Lavadora Kärcher K5', 'R$ 997'), ('Jogo de jantar 42 peças', 'R$ 877')]):
    y = 900 + i * 105; d = ImageDraw.Draw(b); d.rounded_rectangle((90, y - 44, W - 90, y + 44), 44, fill=BR)
    d.text((140, y), t, font=F('Black', 38), fill=VE, anchor='lm'); d.text((W - 140, y), v, font=AN(56), fill=VM, anchor='rm')
pil(d, W / 2, 1230, 'JÁ DÁ R$ 4.565 NAS LOJAS', F('Black', 42), OURO, VE, 36)
d.text((W / 2, 1312), 'preços das lojas lidos no site · imagem ilustrativa', font=F('Medium', 24), fill=(190, 215, 200), anchor='mm')
salva(b, '3-so-os-3-mais-caros')

# 4 · A CONTA DAS LOJAS
b = fundo(1350); d = ImageDraw.Draw(b); pg(d, 4)
cola(b, branco('SOMANDO OS', AN(120)), W / 2, 200); cola(b, ouro('22 PRODUTOS', AN(150)), W / 2, 345)
d = ImageDraw.Draw(b); d.rounded_rectangle((110, 500, W - 110, 900), 50, fill=(14, 30, 22), outline=OURO, width=8)
d.text((W / 2, 570), 'NAS LOJAS, NOVOS', font=AN(56), fill=OURO, anchor='mm'); d.rounded_rectangle((160, 630, W - 160, 850), 30, fill=(160, 205, 150))
d.text((W / 2, 745), 'R$ 9.864', font=AN(190), fill=(16, 40, 24), anchor='mm')
d.text((W / 2, 1010), 'e quanto tá o lance?', font=F('Black', 56), fill=BR, anchor='mm')
pil(d, W / 2, 1120, 'passa pro lado  →', F('Black', 40), NEON, VE, 36)
aviso(d)
salva(b, '4-a-conta-das-lojas')

# 5 · A RESPOSTA
b = fundo(1350, 600); d = ImageDraw.Draw(b); pg(d, 5)
cola(b, branco('O LANCE TÁ EM', AN(120)), W / 2, 210)
cola(b, ouro('R$ 5.477', AN(250)), W / 2, 420); d = ImageDraw.Draw(b)
d.text((W / 2, 600), 'pelo palete inteiro', font=F('Black', 50), fill=BR, anchor='mm')
d.rounded_rectangle((120, 690, W - 120, 900), 50, fill=NEON); d.text((W / 2, 755), 'DÁ UNS', font=AN(56), fill=VE, anchor='mm'); d.text((W / 2, 840), 'R$ 249 POR PRODUTO', font=AN(92), fill=VE, anchor='mm')
d.text((W / 2, 990), 'e tem lavadora de R$ 2.691 aí dentro', font=F('Black', 44), fill=BR, anchor='mm')
d.text((W / 2, 1060), 'acertou o seu palpite? 😏'.replace(' 😏', ''), font=F('Bold', 40), fill=MENTA, anchor='mm')
aviso(d)
salva(b, '5-a-resposta')

# 6 · PRAZO + CHAMADA (para dono de loja)
b = fundo(1350, 700); d = ImageDraw.Draw(b); pg(d, 6)
pil(d, W / 2, 130, 'O LEILÃO FECHA SÁBADO · 15H', F('Black', 44), VERM, BR, 38)
cola(b, branco('ABASTEÇA SUA', AN(130)), W / 2, 300); cola(b, ouro('LOJA NO ATACADO', AN(118)), W / 2, 440); d = ImageDraw.Draw(b)
for i, t in enumerate(['Loja de utilidades e presentes', 'Ferragem e casa & construção', 'Revenda no Marketplace']):
    y = 590 + i * 80; d.ellipse((150, y - 16, 182, y + 16), fill=OURO); d.text((210, y), t, font=F('Black', 42), fill=BR, anchor='lm')
d.rounded_rectangle((110, 860, W - 110, 1020), 80, fill=NEON, outline=BR, width=5); d.text((W / 2, 940), 'CHAMA NO WHATSAPP', font=AN(84), fill=VE, anchor='mm')
d.text((W / 2, 1095), '(21) 97190-4261', font=F('Black', 60), fill=BR, anchor='mm'); d.text((W / 2, 1160), 'ou ligue pro seu gerente de conta', font=F('Bold', 34), fill=MENTA, anchor='mm')
l = LEIL.copy(); l.thumbnail((220, 250)); b.alpha_composite(l, (40, 1350 - l.height - 20)); lg = LOGO.copy(); lg.thumbnail((200, 200)); b.alpha_composite(lg, (W - lg.width - 50, 1350 - lg.height - 50))
salva(b, '6-abasteca-sua-loja')
