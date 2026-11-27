# Contagem do iPhone 18 v2 (27/11) — conceito NOVO: a TELA DE BLOQUEIO do iPhone. O relógio grande mostra a hora do story
# e as notificações do "Leilão no Zap" vão se acumulando ao longo do dia (efeito de urgência que todo mundo reconhece).
# Uso: contagem_v2.py <slot> <lance>   slots: amanha hoje 12h 16h 18h30 19h30 19h50
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); MK = '/home/user/Leil-onozaplivoo/marketing'
S = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/ip18'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
FT = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{p}.otf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126)
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def emoji(e, s_):
    im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((70, 70), e, font=EMO, embedded_color=True, anchor='mm'); im = im.crop(im.getbbox()); return im.resize((s_, int(s_ * im.height / im.width)), Image.LANCZOS)
slot = sys.argv[1]; lance = sys.argv[2] if len(sys.argv) > 2 else '197'; rotulo = 'lance inicial' if lance == '197' else 'lance agora'
# (hora no relógio, data, notificações do mais novo pro mais antigo: (emoji, título, texto, "quando"))
N = {
 'amanha': ('20:00', 'sexta-feira, 27 de novembro', [('⏰', 'Lembrete: é amanhã!', f'iPhone 18 Pro Max · sábado, 20h · {rotulo} R$ {lance}', 'agora')]),
 'hoje':   ('8:30', 'sábado, 28 de novembro', [('🔥', 'É HOJE!', f'iPhone 18 Pro Max às 20h, ao vivo · {rotulo} R$ {lance}', 'agora'), ('⏰', 'Lembrete: é amanhã!', 'iPhone 18 Pro Max · sábado, 20h', 'ontem')]),
 '12h':    ('12:00', 'sábado, 28 de novembro', [('⏳', 'Faltam 8 horas', f'iPhone 18 Pro Max · {rotulo} R$ {lance}', 'agora'), ('🔥', 'É HOJE!', 'iPhone 18 Pro Max às 20h, ao vivo', '8:30')]),
 '16h':    ('16:00', 'sábado, 28 de novembro', [('🔥', 'Faltam 4 horas', f'tá esquentando · {rotulo} R$ {lance}', 'agora'), ('⏳', 'Faltam 8 horas', 'iPhone 18 Pro Max às 20h', '12:00'), ('🔥', 'É HOJE!', 'iPhone 18 Pro Max às 20h, ao vivo', '8:30')]),
 '18h30':  ('18:30', 'sábado, 28 de novembro', [('🏁', 'Reta final: 1h30', f'iPhone 18 Pro Max · {rotulo} R$ {lance}', 'agora'), ('🔥', 'Faltam 4 horas', 'tá esquentando', '16:00'), ('⏳', 'Faltam 8 horas', 'iPhone 18 Pro Max às 20h', '12:00')]),
 '19h30':  ('19:30', 'sábado, 28 de novembro', [('📣', 'Última chamada: 30 min', f'iPhone 18 Pro Max · {rotulo} R$ {lance}', 'agora'), ('🏁', 'Reta final: 1h30', 'iPhone 18 Pro Max às 20h', '18:30'), ('🔥', 'Faltam 4 horas', 'tá esquentando', '16:00')]),
 '19h50':  ('19:50', 'sábado, 28 de novembro', [('🚨', 'FALTAM 10 MINUTOS!', f'iPhone 18 Pro Max · {rotulo} R$ {lance} · é agora!', 'agora'), ('📣', 'Última chamada: 30 min', 'iPhone 18 Pro Max às 20h', '19:30'), ('🏁', 'Reta final: 1h30', 'iPhone 18 Pro Max às 20h', '18:30')]),
}
hora, data, notifs = N[slot]
# papel de parede: verde da marca + o iPhone 18 grande
y, x = np.mgrid[0:H, 0:W]; d1 = np.clip(np.hypot(x - W * .5, y - 1450) / 1300, 0, 1)[..., None]
b = Image.fromarray((np.array((64, 196, 116)) * (1 - d1) + np.array((6, 48, 28)) * d1).astype('uint8')).convert('RGBA')
bl = Image.new('RGBA', (W, H)); db = ImageDraw.Draw(bl)
for cx, cy, r, c in [(150, 400, 360, (120, 230, 160, 70)), (950, 900, 420, (20, 120, 70, 90)), (540, 1700, 520, (180, 250, 200, 60))]: db.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c)
b.alpha_composite(bl.filter(ImageFilter.GaussianBlur(90)))
im = Image.open(f'{S}/ip_preto.webp').convert('RGBA'); a = np.array(im).astype(float); lum = a[..., :3].mean(2); a[..., 3] = np.clip((246 - lum) / 14, 0, 1) * 255
im = Image.fromarray(a.astype('uint8')); im = im.crop(im.getbbox()); im = im.resize((760, int(im.height * 760 / im.width)), Image.LANCZOS).rotate(-8, Image.BICUBIC, expand=True)
sh = Image.new('RGBA', (W, H)); sh.paste((0, 0, 0, 120), (int(W / 2 - im.width / 2) + 20, 1020 + 40), im.split()[3]); b.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30))); b.alpha_composite(im, (int(W / 2 - im.width / 2), 1020))
d = ImageDraw.Draw(b)
# barra de status
d.text((70, 62), hora, font=FT('SemiBold', 38), fill=BR, anchor='lm')
for i in range(4): d.rounded_rectangle((W - 250 + i * 18, 72 - i * 7, W - 238 + i * 18, 82), 3, fill=BR)
d.rounded_rectangle((W - 150, 48, W - 80, 78), 9, outline=BR, width=3); d.rounded_rectangle((W - 145, 53, W - 105, 73), 5, fill=BR); d.rectangle((W - 78, 57, W - 73, 69), fill=BR)
# cadeado, data e relógio
d.rounded_rectangle((W / 2 - 22, 150, W / 2 + 22, 186), 8, fill=BR); d.arc((W / 2 - 16, 124, W / 2 + 16, 164), 180, 360, fill=BR, width=6)
d.text((W / 2, 245), data, font=FT('SemiBold', 44), fill=(255, 255, 255, 235), anchor='mm')
d.text((W / 2, 400), hora, font=F('SemiBold', 250), fill=BR, anchor='mm')
# notificações (vidro fosco)
ic = Image.open('/home/user/leilonozap/public/favicon-512.png').convert('RGBA'); ic.thumbnail((84, 84))
y0 = 590
for k, (e, tit, txt, quando) in enumerate(notifs):
    novo = k == 0; hh = 250 if novo else 200; esc = 1 if novo else .94; x0, x1 = 50 + (0 if novo else 22), W - 50 - (0 if novo else 22)
    vidro = b.crop((x0, y0, x1, y0 + hh)).filter(ImageFilter.GaussianBlur(28)); m = Image.new('L', vidro.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, vidro.width - 1, hh - 1), 44, fill=255)
    b.paste(vidro, (x0, y0), m); cam = Image.new('RGBA', (x1 - x0, hh), (255, 255, 255, 0)); ImageDraw.Draw(cam).rounded_rectangle((0, 0, x1 - x0 - 1, hh - 1), 44, fill=(255, 255, 255, 215 if novo else 165)); b.alpha_composite(cam, (x0, y0))
    b.alpha_composite(ic, (x0 + 30, y0 + (hh - 84) // 2 - (14 if novo else 0))); d = ImageDraw.Draw(b)
    tx = x0 + 140; d.text((tx, y0 + 52), 'LEILÃO NO ZAP', font=FT('SemiBold', 30), fill=(70, 80, 75), anchor='lm'); d.text((x1 - 34, y0 + 52), quando, font=FT('Regular', 30), fill=(90, 100, 95), anchor='rm')
    b.alpha_composite(emoji(e, 46 if novo else 38), (tx, y0 + (84 if novo else 78))); d = ImageDraw.Draw(b)
    d.text((tx + (60 if novo else 50), y0 + (108 if novo else 98)), tit, font=F('Black' if novo else 'Bold', 48 if novo else 38), fill=VE if novo else (40, 50, 45), anchor='lm')
    fo = FT('Medium', 34 if novo else 30)
    while d.textlength(txt, font=fo) > x1 - tx - 30: fo = FT('Medium', fo.size - 1)
    d.text((tx, y0 + (180 if novo else 150)), txt, font=fo, fill=(50, 60, 55), anchor='lm')
    y0 += hh + 22
# chamada + botões da tela de bloqueio
d = ImageDraw.Draw(b); t = 'responde EU QUERO que eu te mando o link'; fo = F('Black', 36); w = d.textlength(t, font=fo)
d.rounded_rectangle((W / 2 - w / 2 - 34, 1610, W / 2 + w / 2 + 34, 1690), 40, fill=VE); d.text((W / 2, 1650), t, font=fo, fill=NEON, anchor='mm')
for cx in (150, W - 150):
    c = Image.new('RGBA', (W, H)); ImageDraw.Draw(c).ellipse((cx - 62, 1740, cx + 62, 1864), fill=(0, 0, 0, 90)); b.alpha_composite(c)
b.alpha_composite(emoji('🔦', 52), (150 - 26, 1774)); b.alpha_composite(emoji('📷', 52), (W - 150 - 26, 1776))
d = ImageDraw.Draw(b); d.rounded_rectangle((W / 2 - 150, 1888, W / 2 + 150, 1898), 5, fill=BR)
b.convert('RGB').save(f'{AQ}/contagem-v2/STORY-{slot}-tela-de-bloqueio.jpg', quality=94); print('ok', slot)
