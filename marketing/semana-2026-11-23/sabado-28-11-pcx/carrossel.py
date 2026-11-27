# Carrossel da PCX de sábado 28/11 — repete o formato que mais deu certo ("Quanto você daria nessa moto?", 5.8 mil views)
# e foi pensado para PODER SER IMPULSIONADO: sem "comenta X" (isca de engajamento), sem preço de loja/%, sem "de graça",
# sem promessa exagerada, só números reais do sistema. Uso: carrossel.py "<pílula de data>" "<linha de data da pág. 3>"
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = os.path.dirname(os.path.abspath(__file__)); MK = '/home/user/Leil-onozaplivoo/marketing'; FT = f'{MK}/semana-2026-11-16/sabado-21-11-pcx/fonte/fotos'
DATA_PILULA = sys.argv[1] if len(sys.argv) > 1 else 'LEILÃO SÁBADO · 20H'; DATA_LINHA = sys.argv[2] if len(sys.argv) > 2 else 'sábado, 28/11, às 20h · ao vivo no site'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1350
VE, VM, MENTA, M2, M3, BR, NEON = (10, 61, 38), (27, 122, 72), (214, 236, 221), (190, 222, 200), (150, 200, 168), (255, 255, 255), (63, 208, 126)
LADO = Image.open(f'{FT}/pcx-plataforma-lado.webp').convert('RGBA'); LADO = LADO.crop(LADO.getbbox())
FRENTE = Image.open(f'{FT}/pcx-plataforma-frente.png').convert('RGBA'); FRENTE = FRENTE.crop(FRENTE.getbbox())
LOGO = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA')
def logo(b, y=H - 110):
    lg = LOGO.copy(); lg.thumbnail((200, 200)); x = (W - lg.width) // 2
    ImageDraw.Draw(b).rounded_rectangle((x - 22, y - 12, x + lg.width + 22, y + lg.height + 12), 34, fill=VE); b.alpha_composite(lg, (x, y))
def moto(b, img, larg, cx, chao, c1, c2):
    m = img.resize((larg, int(img.height * larg / img.width)), Image.LANCZOS); d = ImageDraw.Draw(b)
    pw, ph, pr = larg * .9, 54, 36; x0 = cx - pw / 2
    d.polygon([(x0, chao), (x0 + pw, chao), (x0 + pw + pr, chao - pr), (x0 + pr, chao - pr)], fill=c1); d.rectangle((x0, chao, x0 + pw, chao + ph), fill=c2)
    d.polygon([(x0 + pw, chao), (x0 + pw + pr, chao - pr), (x0 + pw + pr, chao + ph - pr), (x0 + pw, chao + ph)], fill=tuple(int(v * .9) for v in c2))
    chao -= pr / 2; s = Image.new('RGBA', (W, H)); ImageDraw.Draw(s).ellipse((cx - larg * .42, chao - 14, cx + larg * .42, chao + 18), fill=(0, 0, 0, 110)); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
    b.alpha_composite(m, (int(cx - larg / 2), int(chao - m.height + 6)))
def pilula(d, cx, cy, t, f, fundo, cor, px=30):
    w = d.textlength(t, font=f); h = f.size * 1.75; d.rounded_rectangle((cx - w / 2 - px, cy - h / 2, cx + w / 2 + px, cy + h / 2), h / 2, fill=fundo); d.text((cx, cy), t, font=f, fill=cor, anchor='mm')
def pagina(d, n, cor): d.text((W - 60, 60), f'{n}/3', font=F('Bold', 30), fill=cor, anchor='rm')
def salva(b, n): b.convert('RGB').save(f'{OUT}/{n}.jpg', quality=94); print('ok', n)
# 1 · GANCHO (igual ao que deu certo)
b = Image.new('RGBA', (W, H), MENTA + (255,)); d = ImageDraw.Draw(b); pagina(d, 1, VE)
pilula(d, W / 2, 95, DATA_PILULA, F('Black', 30), VE, MENTA)
d.text((W / 2, 205), 'QUANTO VOCÊ', font=F('Black', 112), fill=VE, anchor='mm'); d.text((W / 2, 320), 'DARIA NESSA', font=F('Black', 112), fill=VE, anchor='mm')
d.text((W / 2, 440), 'MOTO?', font=F('Black', 150), fill=VM, anchor='mm')
moto(b, LADO, 900, W / 2, 1100, M2, M3); d = ImageDraw.Draw(b)
d.text((W / 2, 1165), 'PCX 160 · leilão ao vivo', font=F('Medium', 36), fill=VE, anchor='mm')
pilula(d, W / 2, 1265, 'arrasta pro lado  →', F('Bold', 32), VM, BR, 40)
salva(b, 'CARROSSEL-1-quanto-voce-daria')
# 2 · PROVA — o sábado passado (números reais)
b = Image.new('RGBA', (W, H), MENTA + (255,)); d = ImageDraw.Draw(b); pagina(d, 2, VE)
d.text((W / 2, 110), 'NO SÁBADO PASSADO,', font=F('Black', 60), fill=VE, anchor='mm'); d.text((W / 2, 185), 'UMA IGUAL SAIU POR', font=F('Black', 60), fill=VM, anchor='mm')
d.rounded_rectangle((90, 240, W - 90, 470), 44, fill=VE)
fr, fn = F('Black', 70), F('Black', 180); wr, wn = d.textlength('R$', font=fr), d.textlength('10.667', font=fn); x = (W - wr - 14 - wn) / 2
d.text((x, 330), 'R$', font=fr, fill=NEON, anchor='lm'); d.text((x + wr + 14, 360), '10.667', font=fn, fill=BR, anchor='lm')
moto(b, FRENTE, 600, W / 2, 1010, M2, M3); d = ImageDraw.Draw(b)
for i, t in enumerate(['116 lances', '6 pessoas', 'ao vivo']):
    pilula(d, 210 + i * 330, 1090, t, F('Black', 38), BR, VE, 30)
d.text((W / 2, 1200), 'quem decidiu o preço', font=F('Bold', 44), fill=VE, anchor='mm'); d.text((W / 2, 1260), 'foi quem deu o lance', font=F('Bold', 44), fill=VM, anchor='mm')
salva(b, 'CARROSSEL-2-sabado-passado')
# 3 · CHAMADA — amanhã tem de novo (sem "comenta", sem link)
b = Image.new('RGBA', (W, H), VM + (255,)); d = ImageDraw.Draw(b); pagina(d, 3, MENTA)
d.text((W / 2, 150), 'E AMANHÃ', font=F('Black', 120), fill=BR, anchor='mm'); d.text((W / 2, 275), 'TEM DE NOVO!', font=F('Black', 120), fill=NEON, anchor='mm')
moto(b, LADO, 640, W / 2, 790, (63, 160, 106), (20, 92, 56)); d = ImageDraw.Draw(b)
d.rounded_rectangle((90, 850, W - 90, 1110), 40, fill=BR)
d.text((W / 2, 905), 'LANCE INICIAL', font=F('Black', 40), fill=VM, anchor='mm'); d.text((W / 2, 995), 'R$ 497', font=F('Black', 130), fill=VE, anchor='mm')
d.text((W / 2, 1075), DATA_LINHA, font=F('Bold', 34), fill=VM, anchor='mm')
d.text((W / 2, 1170), 'Quem tá dentro? 🙋'.replace(' 🙋', ''), font=F('Black', 56), fill=BR, anchor='mm')
logo(b, H - 120)
salva(b, 'CARROSSEL-3-amanha-tem-de-novo')
