# Arte dos vendedores · HOJE 28/11 · conceito "LISTA DE DONOS": 4 iPhones já com dono (✓) e a 5ª linha vazia esperando o próximo.
# Números reais do banco (4 iPhones arrematados e pagos). Sem nome de cliente. Feed 1080x1350 e status 1080x1920.
import os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
g = {'__file__': f'{AQ}/artes.py', '__name__': 'x'}; exec(compile(open(f'{AQ}/artes.py').read().split('\nROT = ')[0], 'artes', 'exec'), g)
globals().update({k: v for k, v in g.items() if not k.startswith('__')})
from PIL import Image, ImageDraw
from selo_hoje import adesivo
LISTA = [('iPHONE 17', 'arrematado em 02/10'), ('iPHONE 17 PRO MAX', 'arrematado em 24/10'), ('iPHONE 17 PRO MAX', 'arrematado em 07/11'), ('iPHONE 18 PRO MAX', 'arrematado em 11/11')]
def arte(Hh, nome, rodape):
    b = fundo(Hh * 0.45); d = ImageDraw.Draw(b); dy = 0
    adesivo(b, W / 2 - 150, 150 + dy, 150, -5); d = ImageDraw.Draw(b)
    cola(b, iphone(190), W - 230, 230 + dy, 8, sh=False); d = ImageDraw.Draw(b)
    cola(b, ouro('LISTA DE DONOS', F('Black', 96)), W / 2, 395 + dy, sh=False); d = ImageDraw.Draw(b)
    d.text((W / 2, 470 + dy), 'iPhones arrematados no Leilão no Zap', font=F('Bold', 38), fill=MENTA, anchor='mm')
    x0, x1, lh, y = 90, W - 90, 120, 540 + dy
    d.rounded_rectangle((x0 - 20, y - 20, x1 + 20, y + 5 * lh + 10), 36, fill=(255, 255, 255, 255))
    for i, (m, v) in enumerate(LISTA):
        yy = y + i * lh + lh / 2 - 5
        d.rounded_rectangle((x0 + 10, yy - 32, x0 + 74, yy + 32), 14, fill=VM)
        d.line([(x0 + 24, yy), (x0 + 38, yy + 15), (x0 + 62, yy - 16)], fill=BR, width=9, joint='curve')
        d.text((x0 + 100, yy - 14), m, font=F('Black', 44), fill=VE, anchor='lm'); d.text((x0 + 100, yy + 24), v, font=F('Bold', 28), fill=VM, anchor='lm')
        d.text((x1 - 10, yy), 'JÁ TEM DONO', font=F('Black', 30), fill=VM, anchor='rm')
        d.line([(x0 + 10, y + (i + 1) * lh - 5), (x1 - 10, y + (i + 1) * lh - 5)], fill=(214, 236, 221), width=3)
    yy = y + 4 * lh + lh / 2 - 5
    d.rounded_rectangle((x0 - 20, yy - 55, x1 + 20, yy + 65), 30, fill=VERM)
    d.rounded_rectangle((x0 + 10, yy - 32, x0 + 74, yy + 32), 14, outline=BR, width=6)
    d.text((x0 + 100, yy - 14), 'iPHONE 18 PRO MAX', font=F('Black', 44), fill=BR, anchor='lm'); d.text((x0 + 100, yy + 24), 'hoje, 20h · ao vivo', font=F('Bold', 28), fill=BR, anchor='lm')
    d.text((x1 - 10, yy), 'VOCÊ?', font=F('Black', 52), fill=BR, anchor='rm')
    y2 = y + 5 * lh + 60
    pil(d, W / 2, y2 + 30, 'LANCE INICIAL R$ 197', F('Black', 46), VE, NEON, 36)
    d.text((W / 2, y2 + 115), rodape, font=F('Black', 34), fill=NEON, anchor='mm')
    if Hh == 1920:  # status: põe a arte num fundo alto, emendando com degradê
        alto = fundo(Hh * 0.45).resize((W, 1920)); m = Image.new('L', b.size, 255); md = ImageDraw.Draw(m)
        for i in range(60): md.line([(0, i), (W, i)], fill=int(255 * i / 60)); md.line([(0, b.height - 1 - i), (W, b.height - 1 - i)], fill=int(255 * i / 60))
        alto.paste(b, (0, 285), m); b = alto
    salva2(b, nome)
arte(1350, 'VENDEDORES-hoje-lista-de-donos', 'o link pra participar está na mensagem ↓')
arte(1920, 'VENDEDORES-hoje-lista-de-donos-status', 'me chama que eu te mando o link')
