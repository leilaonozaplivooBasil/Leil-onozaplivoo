# Story 8h30 de terça 24/11: "Amanhã, 20h: GTA VI com lance inicial de R$ 1,97". Mesmo visual da v3 do carrossel.
import os
from PIL import Image, ImageDraw
AQ = os.path.dirname(os.path.abspath(__file__)); V3 = f'{AQ}/../carrossel-campanha-quarta/fonte/carrossel_v3.py'
src = open(V3).read().split('\n# 1 · CAPA\n')[0]
g = {'__file__': os.path.abspath(V3), '__name__': 's'}; exec(compile(src, 'v3', 'exec'), g)
W, H = 1080, 1920; g['W'], g['H'] = W, H
for k in ('W', 'H'):
    for fn in ('fundo', 'cola', 'brilhos', 'neon'): g[fn].__globals__[k] = (W, H)[k == 'H']
F, VE, BR, NEON, MENTA = g['F'], g['VE'], g['BR'], g['NEON'], g['MENTA']
b = g['fundo']((780, 600)); g['neon'](b, g['ticket_neon'](-40, 230, 330, 200, 'R$', F('Black', 110)))
d = ImageDraw.Draw(b)
g['pil'](d, W / 2, 470, '● AMANHÃ · 20H · AO VIVO', F('Black', 40), BR, VE, 34)
d.text((W / 2, 620), 'GTA VI', font=F('Black', 200), fill=VE, anchor='mm')
d.text((W / 2, 770), 'POR R$ 1,97?', font=F('Black', 120), fill=BR, anchor='mm')
g['cola'](b, g['celular'](430, 820), 330, 1250, 7)
g['fita'](b, 795, 1020, 460, 150, 'NÃO É ERRO', 'DE DIGITAÇÃO')
d = ImageDraw.Draw(b)
d.text((790, 1180), 'é novo aqui?', font=F('Black', 48), fill=BR, anchor='mm')
d.text((790, 1250), 'ganha R$ 10', font=F('Black', 64), fill=VE, anchor='mm')
d.text((790, 1315), 'de crédito pra', font=F('Black', 48), fill=BR, anchor='mm'); d.text((790, 1370), 'dar lance', font=F('Black', 48), fill=BR, anchor='mm')
g['brilhos'](b, [(980, 330, 34), (600, 900, 22), (1000, 1450, 28), (110, 820, 24)])
d = ImageDraw.Draw(b); g['pil'](d, W / 2, 1640, 'responde GTA que eu te mando o link', F('Black', 40), BR, VE, 36)
b.convert('RGB').save(f'{AQ}/STORY-8h30-amanha-gta.jpg', quality=94); print('ok')
