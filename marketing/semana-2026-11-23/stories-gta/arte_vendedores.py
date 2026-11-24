# Arte para os vendedores mandarem nos grupos e no status (1080x1350), leilão do GTA VI de quarta 25/11 20h.
import os
from PIL import Image, ImageDraw
AQ = os.path.dirname(os.path.abspath(__file__)); V3 = f'{AQ}/../carrossel-campanha-quarta/fonte/carrossel_v3.py'
src = open(V3).read().split('\n# 1 · CAPA\n')[0]
g = {'__file__': os.path.abspath(V3), '__name__': 's'}; exec(compile(src, 'v3', 'exec'), g)
F, VE, BR, NEON, MENTA, W, H = g['F'], g['VE'], g['BR'], g['NEON'], g['MENTA'], g['W'], g['H']
b = g['fundo']((780, 420)); g['neon'](b, g['ticket_neon'](-40, 40, 330, 200, 'R$', F('Black', 110))); d = ImageDraw.Draw(b)
g['cola'](b, g['celular'](), 290, 740, 8)
d = ImageDraw.Draw(b)
g['pil'](d, 800, 110, '● QUARTA · 25/11 · 20H', F('Black', 30), BR, VE, 26)
d.text((800, 260), 'GTA VI', font=F('Black', 150), fill=VE, anchor='mm')
d.text((800, 385), 'POR', font=F('Black', 86), fill=BR, anchor='mm'); d.text((800, 490), 'R$ 1,97?', font=F('Black', 108), fill=BR, anchor='mm')
g['fita'](b, 800, 650, 500, 150, 'NÃO É ERRO', 'DE DIGITAÇÃO')
d = ImageDraw.Draw(b)
d.rounded_rectangle((570, 770, 1035, 1060), 36, fill=BR)
d.text((802, 820), 'É NOVO AQUI?', font=F('Black', 40), fill=(27, 122, 72), anchor='mm')
d.text((802, 900), 'R$ 10', font=F('Black', 100), fill=VE, anchor='mm')
d.text((802, 975), 'de crédito pra dar lance', font=F('Bold', 30), fill=(27, 122, 72), anchor='mm')
d.text((802, 1020), '+ R$ 10 por amigo (até 5)', font=F('Bold', 30), fill=(27, 122, 72), anchor='mm')
g['brilhos'](b, [(1000, 160, 30), (560, 230, 20), (90, 520, 22)])
d = ImageDraw.Draw(b); g['pil'](d, W / 2, 1220, 'o link pra participar está na mensagem ↓', F('Black', 36), VE, NEON, 36)
d.text((W / 2, 1295), 'crédito só para o leilão do GTA VI, liberado após conferência da equipe', font=F('Medium', 24), fill=MENTA, anchor='mm')
b.convert('RGB').save(f'{AQ}/ARTE-vendedores-gta-quarta.jpg', quality=94); print('ok')
