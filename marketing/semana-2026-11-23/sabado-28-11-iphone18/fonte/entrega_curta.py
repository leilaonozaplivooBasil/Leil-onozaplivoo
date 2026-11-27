# Corte CURTO da entrega do iPhone 18 (EP. 03): apresentação da Elisama → "é de verdade?" → "desconfiei um pouco… é super verdade"
# → "lacrado, com nota fiscal" → "indico!" → chamada do leilão de amanhã. Capa nova: "AMANHÃ, LEILÃO DO iPHONE 18 PRO MAX".
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = f'{os.path.dirname(AQ)}/entrega'; MK = '/home/user/Leil-onozaplivoo/marketing'
SRC = f'{MK}/videos/2026-11-20-ja-encontrou-o-dono-ep03/JA-ENCONTROU-O-DONO-ep03-iphone18.mp4'; T = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/ip18'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, VM, BR, NEON, VERM, OURO = (10, 61, 38), (27, 122, 72), (255, 255, 255), (63, 208, 126), (226, 52, 52), (245, 196, 81)
def sh(c): subprocess.run(c, shell=True, check=True)
# trechos no tempo do vídeo EP. 03 já montado
TR = [(0.0, 6.75), (6.84, 8.75), (15.02, 18.15), (21.0, 25.85), (39.05, 41.75)]
for i, (a, b) in enumerate(TR):
    d = b - a; sh(f'ffmpeg -nostdin -v error -y -ss {a} -i {SRC} -t {d:.3f} -vf "fps=30,format=yuv420p" -af "afade=t=in:d=0.04,afade=t=out:st={d - 0.06:.3f}:d=0.06" -c:v libx264 -crf 17 -c:a pcm_s16le -ar 48000 -ac 2 {T}/ec{i}.mov')
# cartão final (o mesmo do vídeo anterior, já gerado) com 3,5s de trilha
sh(f'ffmpeg -nostdin -v error -y -loop 1 -i {T}/cartao.png -ss 40 -i /home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3 -t 3.5 -vf "fps=30,format=yuv420p" -af "volume=0.5,afade=t=in:d=0.2,afade=t=out:st=2.9:d=0.6" -c:v libx264 -crf 17 -c:a pcm_s16le -ar 48000 -ac 2 {T}/ecF.mov')
open(f'{T}/ec.txt', 'w').write(''.join(f"file '{T}/ec{i}.mov'\n" for i in range(len(TR))) + f"file '{T}/ecF.mov'\n")
sh(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i {T}/ec.txt -c copy {T}/ec_base.mov')
dur = sum(b - a for a, b in TR)
sh(f'ffmpeg -nostdin -v error -y -i {T}/ec_base.mov -loop 1 -i {T}/faixa.png -filter_complex "[0:v][1:v]overlay=0:0:enable=\'lt(t,{dur:.2f})\':shortest=1[v]" -map "[v]" -map 0:a -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {OUT}/ENTREGA-CURTA-elisama-iphone18.mp4')
# capa nova
sh(f'ffmpeg -nostdin -v error -y -ss 3.25 -i {SRC} -frames:v 1 {T}/capa_base.png')
b = Image.open(f'{T}/capa_base.png').convert('RGBA'); g = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(g)
for y in range(900, H): d.line((0, y, W, y), fill=(6, 40, 24, int(min(250, (y - 900) * .9))))
g2 = Image.new('RGBA', (W, H)); ImageDraw.Draw(g2).rectangle((0, 0, W, 330), fill=(255, 255, 255, 255)); b.paste((255, 255, 255, 0), (0, 0, W, 0)); b.alpha_composite(g); d = ImageDraw.Draw(b)
def pil(cy, t, f, fu, co, px=34):
    w = d.textlength(t, font=f); d.rounded_rectangle((W / 2 - w / 2 - px, cy - f.size * .85, W / 2 + w / 2 + px, cy + f.size * .85), f.size, fill=fu); d.text((W / 2, cy), t, font=f, fill=co, anchor='mm')
pil(1220, '● AMANHÃ · SÁBADO · 20H', F('Black', 44), VERM, BR)
for i, (t, c, s) in enumerate([('LEILÃO DO', BR, 100), ('iPHONE 18', OURO, 140), ('PRO MAX', OURO, 140)]):
    y = 1340 + [0, 115, 245][i]; d.text((W / 2 + 6, y + 8), t, font=F('Black', s), fill=(4, 30, 18), anchor='mm'); d.text((W / 2, y), t, font=F('Black', s), fill=c, anchor='mm')
b.convert('RGB').save(f'{OUT}/CAPA-entrega-curta-amanha-iphone18.jpg', quality=94)
print('ok', round(dur + 3.5, 1))
