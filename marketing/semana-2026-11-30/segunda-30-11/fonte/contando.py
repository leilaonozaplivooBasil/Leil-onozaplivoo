# 4 stories em sequência "VAMOS CONTAR?": quem já recebeu o que arrematou (sem moto/PCX). Rostos só de quem já saiu no Instagram
# (Murilo, Elisama e o cliente do "presente da filha"); sem nomes. O 4º aponta pro feed (A LIGAÇÃO EP.01) com espaço pra figurinha.
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__))
exec(open(f'{D}/../../domingo-29-11/fonte/stories.py').read().split('# 1 · CARGA NOVA')[0])
OUT = os.path.dirname(D); SP = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad'
def quadro(src, t, nome):
    p = f'{SP}/ipc/{nome}.jpg'; subprocess.run(f'ffmpeg -v error -y -ss {t} -i {src} -frames:v 1 -vf scale=1080:1920 {p}', shell=True, check=True); return Image.open(p).convert('RGBA')
def pontos(d, n):
    for i in range(4): d.rounded_rectangle((300 + i * 125, 190, 410 + i * 125, 200), 5, fill=BR if i < n else (40, 110, 72))
def foto(im, box, w, h):
    f = im.crop(box).resize((w, h)); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=255)
    o = Image.new('RGBA', (w + 16, h + 16), (0, 0, 0, 0)); ImageDraw.Draw(o).rounded_rectangle((0, 0, w + 15, h + 15), 40, fill=BR); o.paste(f, (8, 8), m); return o
MUR = quadro(f'{MK}/videos/2026-11-03-encontrou-dono/cortes-limpos/5-iphone-murilo.mp4', 3.4, 'r_mur')
ELI = quadro(f'{SP}/ep03/proxy.mp4', 34.2, 'r_eli')
PAI = quadro(f'{SP}/iphone3630/sdr.mp4', 3.6, 'r_pai')

# 1/4 · VAMOS CONTAR?
b = fundo(); d = ImageDraw.Draw(b); pontos(d, 1)
d.text((W / 2, 400), 'Deixa eu te contar', font=F('Bold', 56), fill=MENTA, anchor='mm')
d.text((W / 2, 500), 'uma coisa…', font=F('Bold', 56), fill=MENTA, anchor='mm')
cola(b, ouro('VAMOS', F('Black', 170)), W / 2, 700, sh=False); cola(b, ouro('CONTAR?', F('Black', 170)), W / 2, 880, sh=False)
d = ImageDraw.Draw(b)
d.text((W / 2, 1060), 'quantas pessoas já receberam', font=F('Black', 54), fill=BR, anchor='mm')
d.text((W / 2, 1135), 'o que arremataram aqui', font=F('Black', 54), fill=NEON, anchor='mm')
for i, n in enumerate(['1', '2', '3', '…']):
    x = 270 + i * 180
    if i < 3: d.ellipse((x - 70, 1270, x + 70, 1410), fill=BR)
    else: d.ellipse((x - 70, 1270, x + 70, 1410), outline=BR, width=6)
    d.text((x, 1342), n, font=F('Black', 80), fill=VE if i < 3 else BR, anchor='mm')
d.text((W / 2, 1560), 'toca pra continuar →', font=F('Black', 44), fill=BR, anchor='mm')
logo(b, 1680); salva(b, 'STORY-contando-1-vamos-contar')

# 2/4 · 1, 2, 3 (fotos reais de entregas)
b = fundo(); d = ImageDraw.Draw(b); pontos(d, 2)
cola(b, ouro('1, 2, 3…', F('Black', 150)), W / 2, 340, sh=False)
d = ImageDraw.Draw(b); d.text((W / 2, 470), 'cada um recebeu o seu', font=F('Black', 56), fill=BR, anchor='mm')
for i, (im, box, rot, leg) in enumerate([(MUR, (0, 200, 1080, 1400), -4, 'iPHONE 17 PRO MAX'), (ELI, (0, 300, 1080, 1500), 3, 'iPHONE 18 PRO MAX'), (PAI, (0, 250, 1080, 1450), -2, 'iPHONE · PRESENTE DA FILHA')]):
    x = (250, 540, 830)[i]; y = (900, 1010, 900)[i]
    cola(b, foto(im, box, 300, 333), x, y, rot); d = ImageDraw.Draw(b)
    d.ellipse((x - 48, y - 250, x + 48, y - 154), fill=VERM); d.text((x, y - 202), str(i + 1), font=F('Black', 56), fill=BR, anchor='mm')
    pil(d, x, y + 225, leg if i != 2 else 'PRESENTE DA FILHA', F('Black', 26), BR, VE, 20)
d.text((W / 2, 1450), 'lacrado, com nota fiscal,', font=F('Bold', 46), fill=MENTA, anchor='mm'); d.text((W / 2, 1515), 'entregue na mão', font=F('Bold', 46), fill=MENTA, anchor='mm')
logo(b, 1680); salva(b, 'STORY-contando-2-um-dois-tres')

# 3/4 · A CONTA CONTINUA (números reais: 49 produtos com dono de 24/10 a 28/11)
b = fundo(); d = ImageDraw.Draw(b); pontos(d, 3)
d.text((W / 2, 360), 'e a conta não para…', font=F('Black', 60), fill=BR, anchor='mm')
cola(b, ouro('49', F('Black', 380)), W / 2, 640, sh=False)
d = ImageDraw.Draw(b); d.text((W / 2, 860), 'produtos arrematados', font=F('Black', 62), fill=BR, anchor='mm'); d.text((W / 2, 940), 'em 35 dias', font=F('Black', 62), fill=NEON, anchor='mm')
itens = ['iPhones', 'PlayStation 5', 'MacBook', 'GTA VI', 'notebook', 'máquina de lavar']
for i, t in enumerate(itens):
    x = 280 + (i % 2) * 520; y = 1090 + (i // 2) * 110; pil(d, x, y, '✓ ' + t if False else t, F('Black', 40), BR, VE, 34)
d.text((W / 2, 1480), 'de 24/10 a 28/11 no Leilão no Zap', font=F('Bold', 38), fill=MENTA, anchor='mm')
logo(b, 1680); salva(b, 'STORY-contando-3-a-conta-continua')

# 4/4 · O PRÓXIMO A RECEBER (aponta pro feed)
b = fundo(); d = ImageDraw.Draw(b); pontos(d, 4)
d.text((W / 2, 360), 'e o número 50…', font=F('Black', 64), fill=BR, anchor='mm')
cola(b, ouro('PODE SER', F('Black', 150)), W / 2, 540, sh=False); cola(b, ouro('VOCÊ', F('Black', 190)), W / 2, 720, sh=False)
d = ImageDraw.Draw(b)
pil(d, W / 2, 945, '● A LIGAÇÃO · EP. 01', F('Black', 44), VERM, BR)
d.text((W / 2, 1045), 'ligamos pra quem arrematou o MacBook', font=F('Bold', 44), fill=MENTA, anchor='mm')
d.text((W / 2, 1110), 'a reação dele tá no feed', font=F('Black', 50), fill=BR, anchor='mm')
d.polygon([(W / 2 - 30, 1175), (W / 2 + 30, 1175), (W / 2, 1215)], fill=NEON)
logo(b, 1700); salva(b, 'STORY-contando-4-pode-ser-voce')
