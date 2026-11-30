# Stories "quem já arrematou" (dia do feed A LIGAÇÃO EP.01): (1) mural de etiquetas ARREMATADO com os 6 últimos arremates reais,
# (2) tela de chamada "Leilão no Zap ligando…" (sem rosto, sem nome) chamando pro feed, (3) "o próximo pode ser você" com a PCX.
import os
D = os.path.dirname(os.path.abspath(__file__))
exec(open(f'{D}/../../domingo-29-11/fonte/stories.py').read().split('# 1 · CARGA NOVA')[0])
OUT = os.path.dirname(D)
ARR = [('iPHONE 18 PRO MAX', '28/11', 'R$ 7.237', 84), ('GTA VI', '25/11', 'R$ 86,47', 33), ('HONDA PCX 160', '21/11', 'R$ 10.667', 116),
       ('MACBOOK NEO 13"', '18/11', 'R$ 5.597', 47), ('PLAYSTATION 5', '14/11', 'R$ 3.570', 59), ('iPHONE 18 PRO MAX', '11/11', 'R$ 7.750', 62)]
# 1 · MURAL DE ARREMATADOS
b = fundo(); d = ImageDraw.Draw(b)
cola(b, ouro('ELES JÁ', F('Black', 130)), W / 2, 300, sh=False); cola(b, ouro('ARREMATARAM', F('Black', 112)), W / 2, 440, sh=False)
d = ImageDraw.Draw(b); d.text((W / 2, 545), 'os últimos arremates no Leilão no Zap', font=F('Bold', 40), fill=MENTA, anchor='mm')
for i, (p, dt, v, n) in enumerate(ARR):
    col, lin = i % 2, i // 2; cx = 290 + col * 500; cy = 760 + lin * 300
    t = Image.new('RGBA', (440, 250), (0, 0, 0, 0)); dt_ = ImageDraw.Draw(t)
    dt_.rounded_rectangle((0, 0, 439, 249), 30, fill=BR); dt_.rounded_rectangle((0, 0, 439, 62), 30, fill=VM); dt_.rectangle((0, 32, 439, 62), fill=VM)
    dt_.text((220, 32), f'ARREMATADO · {dt}', font=F('Black', 30), fill=BR, anchor='mm')
    dt_.text((220, 112), p, font=F('Black', 38 if len(p) < 16 else 33), fill=VE, anchor='mm'); dt_.text((220, 172), v, font=F('Black', 60), fill=VE, anchor='mm')
    dt_.text((220, 222), f'{n} lances ao vivo', font=F('Bold', 28), fill=VM, anchor='mm')
    cola(b, t, cx, cy, (-3, 2, 3, -2, -2, 3)[i])
d = ImageDraw.Draw(b); pil(d, W / 2, 1640, 'o próximo pode ser você', F('Black', 46), NEON, VE, 40)
logo(b, 1720); salva(b, 'STORY-eles-ja-arremataram')

# 2 · TELA DE CHAMADA (chama pro feed)
b = fundo((30, 110, 70), (5, 35, 22), 500); d = ImageDraw.Draw(b)
d.text((W / 2, 300), 'chamada de vídeo', font=F('Bold', 40), fill=MENTA, anchor='mm')
d.text((W / 2, 400), 'Leilão no Zap', font=F('Black', 96), fill=BR, anchor='mm')
d.text((W / 2, 490), 'ligando pra quem arrematou…', font=F('Bold', 44), fill=MENTA, anchor='mm')
av = Image.open(f'{MK}/marca/kit-logos/3-icone-sem-fundo.png').convert('RGBA'); av.thumbnail((260, 260))
for r, a in ((260, 40), (210, 70)): d.ellipse((W / 2 - r, 780 - r, W / 2 + r, 780 + r), fill=(255, 255, 255, a))
b.alpha_composite(av, (int(W / 2 - av.width / 2), int(780 - av.height / 2))); d = ImageDraw.Draw(b)
cart = Image.new('RGBA', (760, 230), (0, 0, 0, 0)); dc = ImageDraw.Draw(cart); dc.rounded_rectangle((0, 0, 759, 229), 36, fill=BR)
dc.text((380, 55), 'ARREMATOU', font=F('Black', 36), fill=VM, anchor='mm'); dc.text((380, 120), 'MacBook Neo 13"', font=F('Black', 56), fill=VE, anchor='mm'); dc.text((380, 185), 'por R$ 5.597 · 47 lances', font=F('Bold', 36), fill=VM, anchor='mm')
cola(b, cart, W / 2, 1160, -2); d = ImageDraw.Draw(b)
pil(d, W / 2, 1360, '● A LIGAÇÃO · EP. 01', F('Black', 44), VERM, BR)
d.text((W / 2, 1460), 'a reação dele tá no feed', font=F('Black', 52), fill=BR, anchor='mm')
for x, c in ((W / 2 - 200, VERM), (W / 2 + 200, NEON)): d.ellipse((x - 70, 1560, x + 70, 1700), fill=c)
x = W / 2 - 200; d.line([(x - 28, 1602), (x + 28, 1658)], fill=BR, width=12); d.line([(x - 28, 1658), (x + 28, 1602)], fill=BR, width=12)
x = W / 2 + 200; d.line([(x - 32, 1632), (x - 8, 1656), (x + 34, 1604)], fill=BR, width=12, joint='curve')
salva(b, 'STORY-a-ligacao-tocando')
