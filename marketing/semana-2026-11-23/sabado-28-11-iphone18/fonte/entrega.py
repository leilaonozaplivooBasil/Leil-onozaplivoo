# Reaproveita a ENTREGA do iPhone 18 Pro Max (Já encontrou o dono · EP. 03, 20/11) para aquecer o leilão de sábado 28/11:
# troca o cartão final (que chamava para a PCX) por "o próximo dono pode ser você · amanhã 20h · iPhone 18 · R$ 197"
# e põe uma faixa no começo. Sem "comenta" (pode impulsionar).
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = f'{os.path.dirname(AQ)}/entrega'; MK = '/home/user/Leil-onozaplivoo/marketing'
SRC = f'{MK}/videos/2026-11-20-ja-encontrou-o-dono-ep03/JA-ENCONTROU-O-DONO-ep03-iphone18.mp4'; T = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/ip18'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (226, 52, 52); OURO = (245, 196, 81)
src = open(f'{AQ}/artes.py').read().split('\n# 1 · gancho')[0]; g = {'__file__': f'{AQ}/artes.py', '__name__': 'z'}; exec(compile(src, 'artes', 'exec'), g)
for fn in ('fundo', 'cola', 'gauge'): g[fn].__globals__['H'] = 1920
def pil(d, cx, cy, t, f, fu, co, px=34):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .85, cx + w / 2 + px, cy + f.size * .85), f.size, fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
# faixa do começo
f = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(f); pil(d, W / 2, 490, '● E AMANHÃ, 20H, TEM OUTRO!', F('Black', 40), VERM, BR); f.save(f'{T}/faixa.png')
# cartão final novo
b = g['fundo'](900); d = ImageDraw.Draw(b)
lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((260, 260)); b.alpha_composite(lg, ((W - lg.width) // 2, 230))
pil(d, W / 2, 470, 'JÁ ENCONTROU O DONO · EP. 03', F('Black', 36), VE, NEON)
d.text((W / 2, 590), 'O PRÓXIMO DONO', font=F('Black', 96), fill=BR, anchor='mm'); d.text((W / 2, 700), 'PODE SER VOCÊ', font=F('Black', 96), fill=OURO, anchor='mm')
g['cola'](b, g['iphone'](260), W / 2, 1010, -6, sh=False); d = ImageDraw.Draw(b)
d.rounded_rectangle((110, 1220, W - 110, 1500), 40, fill=BR)
d.text((W / 2, 1275), 'AMANHÃ, SÁBADO, 20H', font=F('Black', 46), fill=VM, anchor='mm'); d.text((W / 2, 1360), 'iPHONE 18 PRO MAX', font=F('Black', 72), fill=VE, anchor='mm')
d.text((W / 2, 1445), 'lance inicial de R$ 197 · ao vivo no site', font=F('Bold', 36), fill=VM, anchor='mm')
pil(d, W / 2, 1610, 'segue o @leilaonozapoficial e ativa o lembrete', F('Black', 36), VE, NEON, 32)
b.convert('RGB').save(f'{T}/cartao.png')
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', SRC], capture_output=True, text=True).stdout); c0 = dur - 4.0
subprocess.run(f'ffmpeg -nostdin -v error -y -i {SRC} -loop 1 -i {T}/faixa.png -loop 1 -i {T}/cartao.png -filter_complex "[0:v][1:v]overlay=0:0:enable=\'between(t,0.3,5)\'[a];[a][2:v]overlay=0:0:enable=\'gte(t,{c0:.2f})\':shortest=1[v]" -map "[v]" -map 0:a -t {dur:.2f} -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a copy -movflags +faststart {OUT}/ENTREGA-iphone18-amanha-tem-outro.mp4', shell=True, check=True)
subprocess.run(f'ffmpeg -nostdin -v error -y -i {MK}/videos/2026-11-20-ja-encontrou-o-dono-ep03/CAPA-ja-encontrou-o-dono-ep03.jpg {OUT}/CAPA-entrega-iphone18.jpg', shell=True, check=True)
print('ok', dur)
