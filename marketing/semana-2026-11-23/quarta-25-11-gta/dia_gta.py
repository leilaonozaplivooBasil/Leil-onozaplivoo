# Artes do dia do leilão do GTA VI (quarta 25/11, termina 20h): story + arte dos vendedores (feed) por horário.
# Uso: python3 dia_gta.py <slot> <lance> <pessoas>   slots: hoje 12h 16h 18h30 19h30 19h50
import os, sys
from PIL import Image, ImageDraw
AQ = os.path.dirname(os.path.abspath(__file__)); V3 = f'{AQ}/../carrossel-campanha-quarta/fonte/carrossel_v3.py'
SLOTS = {'hoje': ('● HOJE · 20H · AO VIVO', 'É HOJE!'), '12h': ('● FALTAM 8 HORAS', 'AINDA DÁ TEMPO'), '16h': ('● FALTAM 4 HORAS', 'TÁ ESQUENTANDO'),
         '18h30': ('● FALTA 1H30', 'RETA FINAL'), '19h30': ('● FALTAM 30 MINUTOS', 'ÚLTIMA CHAMADA'), '19h50': ('● ÚLTIMOS 10 MINUTOS', 'É AGORA!')}
slot, lance, pessoas = sys.argv[1], sys.argv[2], int(sys.argv[3]); pilt, tit = SLOTS[slot]; preco = f'R$ {lance}'
def monta(W, H):
    g = {'__file__': V3, '__name__': 's'}; exec(compile(open(V3).read().split('\n# 1 · CAPA\n')[0], 'v3', 'exec'), g)
    for fn in ('fundo', 'cola', 'brilhos', 'neon'): g[fn].__globals__['W'] = W; g[fn].__globals__['H'] = H
    return g
def arte(W, H, story):
    g = monta(W, H); F, VE, BR, NEON, MENTA, pil = g['F'], g['VE'], g['BR'], g['NEON'], g['MENTA'], g['pil']
    y0 = 250 if story else 40; b = g['fundo']((780, y0 + 380)); g['neon'](b, g['ticket_neon'](-40, y0 - 10, 330, 200, 'R$', F('Black', 110))); d = ImageDraw.Draw(b)
    pil(d, 800, y0 + 70, pilt, F('Black', 32), BR, VE, 28)
    d.text((800, y0 + 190), tit, font=F('Black', 78 if len(tit) < 12 else 62), fill=BR, anchor='mm')
    d.text((800, y0 + 320), 'GTA VI', font=F('Black', 150), fill=VE, anchor='mm')
    g['cola'](b, g['celular'](*((470, 900) if story else (420, 800)), preco=preco, vendo=f'{pessoas} na disputa'), 290 if story else 275, y0 + (720 if story else 640), 8)
    d = ImageDraw.Draw(b)
    d.rounded_rectangle((570, y0 + 450, 1035, y0 + 760), 36, fill=BR)
    d.text((802, y0 + 500), 'LANCE AGORA', font=F('Black', 38), fill=(27, 122, 72), anchor='mm')
    fv = F('Black', 100)
    while d.textlength(preco, font=fv) > 420: fv = F('Black', fv.size - 4)
    d.text((802, y0 + 590), preco, font=fv, fill=VE, anchor='mm')
    d.text((802, y0 + 672), 'quem der o maior lance', font=F('Bold', 30), fill=(27, 122, 72), anchor='mm')
    d.text((802, y0 + 712), 'até as 20h leva', font=F('Bold', 30), fill=(27, 122, 72), anchor='mm')
    if slot in ('hoje', '12h', '16h', '18h30'): pil(d, 802, y0 + 830, 'novo ganha R$ 10 de crédito', F('Black', 30), VE, NEON, 26)
    g['brilhos'](b, [(1000, y0 + 120, 30), (560, y0 + 200, 18), (90, y0 + 500, 22)])
    d = ImageDraw.Draw(b)
    if story: pil(d, W / 2, 1640, 'responde GTA que eu te mando o link', F('Black', 40), BR, VE, 36)
    else:
        pil(d, W / 2, 1220, 'o link pra participar está na mensagem ↓', F('Black', 36), VE, NEON, 36)
        d.text((W / 2, 1295), 'valor do lance no momento da arte · acompanhe ao vivo no site', font=F('Medium', 24), fill=MENTA, anchor='mm')
    return b.convert('RGB')
arte(1080, 1920, True).save(f'{AQ}/STORY-{slot}-gta.jpg', quality=94)
arte(1080, 1350, False).save(f'{AQ}/VENDEDORES-{slot}-gta.jpg', quality=94); print('ok', slot, preco)
