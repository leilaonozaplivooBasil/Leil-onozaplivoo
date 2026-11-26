# Stories de quinta 26/11: 12h05 enquete "Adivinha o que chegou?" (sobre a imagem do galpão) e 18h caixinha com o Ribeiro.
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); S = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad'; MK = '/home/user/Leil-onozaplivoo/marketing'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (226, 52, 52)
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def emoji(e, s_):
    im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((70, 70), e, font=EMO, embedded_color=True, anchor='mm'); im = im.crop(im.getbbox()); return im.resize((s_, int(s_ * im.height / im.width)), Image.LANCZOS)
def pil(d, cx, cy, t, f, fu, co, px=34):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .85, cx + w / 2 + px, cy + f.size * .85), f.size, fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
def escurece(b, y0, y1, a=170):
    g = Image.new('RGBA', b.size); d = ImageDraw.Draw(g)
    for y in range(y0, y1): d.line((0, y, W, y), fill=(6, 40, 24, int(a * min(1, (y - y0) / 220) * min(1, (y1 - y) / 220))))
    b.alpha_composite(g)
def logo(b, y):
    lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((200, 200)); b.alpha_composite(lg, (int(W / 2 - lg.width / 2), y))
# 12h05 · enquete
b = Image.open(f'{S}/carga_f.png').convert('RGBA').resize((W, H)).filter(ImageFilter.GaussianBlur(3)); escurece(b, 150, 1750, 200); d = ImageDraw.Draw(b)
pil(d, W / 2, 330, '● DIRETO DO GALPÃO', F('Black', 42), VERM, BR)
d.text((W / 2, 520), 'ADIVINHA', font=F('Black', 130), fill=BR, anchor='mm'); d.text((W / 2, 660), 'O QUE CHEGOU?', font=F('Black', 112), fill=NEON, anchor='mm')
b.alpha_composite(emoji('👀', 150), (W // 2 - 75, 760)); d = ImageDraw.Draw(b)
d.text((W / 2, 1000), 'chegou carga nova hoje…', font=F('Bold', 46), fill=MENTA, anchor='mm'); d.text((W / 2, 1060), 'quer que eu conte?', font=F('Bold', 46), fill=MENTA, anchor='mm')
d.text((W / 2, 1180), '↓  vota aqui  ↓', font=F('Black', 44), fill=BR, anchor='mm')
# espaço livre ~1250–1550 para a figurinha de enquete
logo(b, 1640); b.convert('RGB').save(f'{AQ}/STORY-12h05-adivinha-o-que-chegou.jpg', quality=94)
# 18h · caixinha com o Ribeiro
b = Image.open(f'{S}/rib_foto.png').convert('RGBA'); escurece(b, 0, 700, 190); escurece(b, 1150, 1920, 220); d = ImageDraw.Draw(b)
pil(d, W / 2, 300, 'PERGUNTA PRO RIBEIRO', F('Black', 46), NEON, VE)
d.text((W / 2, 430), 'COMO O SEU', font=F('Black', 96), fill=BR, anchor='mm'); d.text((W / 2, 535), 'PEDIDO CHEGA?', font=F('Black', 96), fill=NEON, anchor='mm')
d.text((W / 2, 1270), 'embalagem, entrega, prazo…', font=F('Bold', 44), fill=MENTA, anchor='mm'); d.text((W / 2, 1330), 'o responsável pela logística responde!', font=F('Bold', 44), fill=MENTA, anchor='mm')
d.text((W / 2, 1420), '↓  manda aqui  ↓', font=F('Black', 44), fill=BR, anchor='mm')
# espaço livre ~1470–1700 para a figurinha de perguntas
b.convert('RGB').save(f'{AQ}/STORY-18h-caixinha-pergunta-pro-ribeiro.jpg', quality=94)
print('ok')
