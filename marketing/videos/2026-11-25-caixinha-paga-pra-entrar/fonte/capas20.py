# 20 opções de capa (25/11). Regras: texto só entre y 260 e 1660 (grade), nunca sobre o rosto, olhos abertos e sorrindo.
import os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = f'{os.path.dirname(AQ)}/capas'; S = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/caixa'
MK = '/home/user/Leil-onozaplivoo/marketing'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (226, 52, 52)
OURO = [(122, 84, 18), (201, 150, 46), (247, 216, 128), (255, 240, 190), (214, 166, 60), (140, 98, 24)]
FR = {}
for t in ('0.0', '1.5', '2.0', '7.0', '9.5', '12.0'):
    p = f'{S}/fr_{t}.jpg'; subprocess.run(f'ffmpeg -v error -y -ss {t} -i {S}/v1.mov -frames:v 1 -vf scale=1080:1920 {p}', shell=True, check=True); FR[t] = Image.open(p).convert('RGBA')
def fr(t): return FR[t].copy()
def grad_baixo(b, y0, cor=VE, alfa=235, k=.55):
    g = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(g)
    for y in range(y0, H): d.line((0, y, W, y), fill=cor + (int(min(alfa, (y - y0) * k)),))
    b.alpha_composite(g)
def txt(d, xy, t, f, cor, sombra=VE, anc='mm', off=6):
    if sombra: d.text((xy[0] + off, xy[1] + off), t, font=f, fill=sombra, anchor=anc)
    d.text(xy, t, font=f, fill=cor, anchor=anc)
def pil(d, cx, cy, t, f, fu, co, px=34):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .85, cx + w / 2 + px, cy + f.size * .85), f.size, fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
def sombra_el(b, el, x, y, ang=0):
    el = el.rotate(ang, Image.BICUBIC, expand=True); s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 100), (x + 8, y + 16), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(16))); b.alpha_composite(el, (x, y))
def sticker(w, q, topo='Faça uma pergunta'):     # caixinha no estilo do Instagram
    h = 330; e = Image.new('RGBA', (w, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(e)
    d.rounded_rectangle((0, 60, w, h + 60), 40, fill=BR); d.rounded_rectangle((0, 60, w, 170), 40, fill=VE); d.rectangle((0, 120, w, 170), fill=VE)
    mas = Image.open(f'{MK}/marca/leiloeiro-martelo-sem-fundo.png').convert('RGBA'); mas = mas.crop(mas.getbbox()); mas.thumbnail((110, 110))
    d.ellipse((w / 2 - 62, 0, w / 2 + 62, 124), fill=MENTA); e.alpha_composite(mas, (int(w / 2 - mas.width / 2), int(62 - mas.height / 2)))
    d.text((w / 2, 145), topo, font=F('Bold', 34), fill=MENTA, anchor='mm')
    l = q.split('|'); [d.text((w / 2, 235 + i * 80), s, font=F('Black', 70), fill=VE, anchor='mm') for i, s in enumerate(l)]
    return e
def fundo_verde(seed=1):
    y, x = np.mgrid[0:H, 0:W]; dd = np.clip(np.hypot(x - W / 2, (y - 900) * .85) / 1150, 0, 1) ** 1.2
    a = np.array((30, 108, 66))[None, None] * (1 - dd[..., None]) + np.array((12, 62, 38))[None, None] * dd[..., None]
    b = Image.fromarray(a.astype('uint8')).convert('RGBA'); r = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(r)
    for i in range(36): yy = 150 + i * 52; d.line((0, yy, W, yy + 40), fill=(255, 255, 255, 12), width=2)
    b.alpha_composite(r); return b
def moldura(t, w, h, cx, cy, r=40, crop=(80, 250, 1000, 1500), borda=BR):
    im = fr(t).crop(crop).resize((w, h), Image.LANCZOS); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255)
    e = Image.new('RGBA', (w + 24, h + 24), (0, 0, 0, 0)); ImageDraw.Draw(e).rounded_rectangle((0, 0, w + 23, h + 23), r + 10, fill=borda); e.paste(im, (12, 12), m); return e
def ouro_txt(t, f):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 30, y1 - y0 + 30
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((15 - x0, 15 - y0), t, font=f, fill=255)
    a = np.zeros((h, w, 3)); ys = np.linspace(0, 1, h); pos = np.linspace(0, 1, len(OURO))
    for c in range(3): a[..., c] = np.interp(ys, pos, [k[c] for k in OURO])[:, None]
    out = Image.new('RGBA', (w + 8, h + 12), (0, 0, 0, 0)); out.paste(Image.new('RGBA', (w, h), VE + (255,)), (6, 10), m); out.paste(Image.fromarray(a.astype('uint8')).convert('RGBA'), (0, 0), m); return out
C = []
def capa(fn): C.append(fn); return fn
@capa
def c01():
    b = fr('1.5'); grad_baixo(b, 1000); sombra_el(b, sticker(860, 'Precisa pagar|pra entrar?'), 110, 1180); return b
@capa
def c02():
    b = fr('9.5'); grad_baixo(b, 1000); sombra_el(b, sticker(860, 'Precisa pagar|pra entrar?', 'A pergunta que mais chegou'), 110, 1180, 2); return b
@capa
def c03():
    b = fr('1.5'); grad_baixo(b, 950); d = ImageDraw.Draw(b)
    pil(d, W / 2, 1190, 'PRECISA PAGAR PRA ENTRAR?', F('Black', 40), BR, VE)
    txt(d, (W / 2, 1340), 'NÃO PAGA', F('Black', 150), BR); txt(d, (W / 2, 1490), 'NADA!', F('Black', 150), NEON); return b
@capa
def c04():
    b = fr('2.0'); grad_baixo(b, 1000); d = ImageDraw.Draw(b)
    txt(d, (W / 2, 1250), 'PAGA PRA', F('Black', 120), BR); txt(d, (W / 2, 1380), 'ENTRAR?', F('Black', 120), BR)
    st = Image.new('RGBA', (420, 190), (0, 0, 0, 0)); ds = ImageDraw.Draw(st); ds.rounded_rectangle((4, 4, 416, 186), 30, outline=VERM, width=12); ds.text((210, 95), 'NÃO!', font=F('Black', 120), fill=VERM, anchor='mm')
    st = st.resize((320, 145)); b.alpha_composite(st.rotate(-12, expand=True), (380, 1500)); return b
@capa
def c05():
    b = fr('9.5'); grad_baixo(b, 1000); d = ImageDraw.Draw(b)
    g1 = ouro_txt('PRECISA PAGAR', F('Black', 108)); b.alpha_composite(g1, ((W - g1.width) // 2, 1220)); g2 = ouro_txt('PRA ENTRAR?', F('Black', 108)); b.alpha_composite(g2, ((W - g2.width) // 2, 1350))
    d = ImageDraw.Draw(b); pil(d, W / 2, 1560, 'a resposta vai te surpreender', F('Bold', 36), BR, VE); return b
@capa
def c06():
    b = fundo_verde(); d = ImageDraw.Draw(b); pil(d, W / 2, 320, 'CAIXINHA DE PERGUNTAS', F('Black', 40), NEON, VE)
    txt(d, (W / 2, 440), 'PRECISA PAGAR', F('Black', 100), BR, (0, 0, 0)); txt(d, (W / 2, 550), 'PRA ENTRAR?', F('Black', 100), NEON, (0, 0, 0))
    sombra_el(b, moldura('1.5', 760, 1000, 0, 0), 148, 640, -2); return b
@capa
def c07():
    b = Image.new('RGBA', (W, H), (248, 250, 246, 255)); d = ImageDraw.Draw(b)
    for i in range(-8, 30): d.line((i * 90, 0, i * 90 - H * .5, H), fill=(228, 242, 233), width=4)
    txt(d, (W / 2, 330), 'PRECISA PAGAR', F('Black', 100), VE, None); txt(d, (W / 2, 440), 'PRA ENTRAR?', F('Black', 100), VM, None)
    sombra_el(b, moldura('9.5', 760, 1000, 0, 0, borda=VE), 148, 540, 2); d = ImageDraw.Draw(b); pil(d, W / 2, 1600, 'eu respondo  →', F('Black', 40), VE, BR); return b
@capa
def c08():
    b = Image.new('RGBA', (W, H), (250, 251, 248, 255)); d = ImageDraw.Draw(b)
    g = ouro_txt('PAGA PRA', F('Black', 130)); b.alpha_composite(g, ((W - g.width) // 2, 270)); g = ouro_txt('ENTRAR?', F('Black', 130)); b.alpha_composite(g, ((W - g.width) // 2, 410))
    sombra_el(b, moldura('7.0', 720, 960, 0, 0, borda=OURO[1]), 168, 600, -2); return b
@capa
def c09():
    b = fr('1.5'); im = b.crop((0, 300, W, 1600)); b = Image.new('RGBA', (W, H), VE + (255,)); b.alpha_composite(im, (0, 660))
    d = ImageDraw.Draw(b); pil(d, W / 2, 310, 'A DÚVIDA Nº 1 DE QUEM CHEGA', F('Black', 36), NEON, VE)
    txt(d, (W / 2, 440), 'PRECISA PAGAR', F('Black', 104), BR, None); txt(d, (W / 2, 560), 'PRA ENTRAR?', F('Black', 104), NEON, None); return b
@capa
def c10():
    b = fr('0.0'); d = ImageDraw.Draw(b); x0, y0, x1, y1 = 520, 1050, 1040, 1400
    d.rounded_rectangle((x0, y0, x1, y1), 50, fill=BR); d.polygon([(x0 + 60, y1 - 10), (x0 - 10, y1 + 80), (x0 + 150, y1 - 10)], fill=BR)
    d.text(((x0 + x1) / 2, y0 + 110), 'Precisa', font=F('Black', 84), fill=VE, anchor='mm'); d.text(((x0 + x1) / 2, y0 + 200), 'pagar pra', font=F('Black', 84), fill=VE, anchor='mm'); d.text(((x0 + x1) / 2, y0 + 290), 'entrar?', font=F('Black', 84), fill=VM, anchor='mm')
    grad_baixo(b, 1450, k=1.2); d = ImageDraw.Draw(b); pil(d, W / 2, 1600, 'CAIXINHA DE PERGUNTAS', F('Black', 38), NEON, VE); return b
@capa
def c11():
    b = fr('0.0'); grad_baixo(b, 950); d = ImageDraw.Draw(b)
    pil(d, W / 2, 1180, 'A PERGUNTA QUE MAIS CHEGOU', F('Black', 38), NEON, VE)
    txt(d, (W / 2, 1320), '"Precisa pagar', F('Black', 104), BR); txt(d, (W / 2, 1440), 'pra entrar?"', F('Black', 104), BR); return b
@capa
def c12():
    b = fr('1.5'); grad_baixo(b, 950); d = ImageDraw.Draw(b)
    txt(d, (W / 2, 1330), 'R$ 0', F('Black', 260), NEON); pil(d, W / 2, 1540, 'pra entrar no leilão. sério!', F('Black', 46), BR, VE); return b
@capa
def c13():
    b = fr('9.5'); grad_baixo(b, 900, k=.7); d = ImageDraw.Draw(b); txt(d, (W / 2, 1130), 'PAGA PRA ENTRAR?', F('Black', 96), BR)
    for i, t in enumerate(['entrar não custa nada', 'cadastro em 1 minuto', 'não arrematou? o valor não some']):
        y = 1270 + i * 110; d.ellipse((110, y - 34, 178, y + 34), fill=NEON); d.text((144, y), '✓', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 44), fill=VE, anchor='mm'); d.text((205, y), t, font=F('Black', 50), fill=BR, anchor='lm')
    return b
@capa
def c14():
    b = fr('2.0'); d = ImageDraw.Draw(b); d.rounded_rectangle((90, 1260, 990, 1620), 44, fill=MENTA)
    d.text((W / 2, 1335), 'CAIXINHA DE PERGUNTAS', font=F('Black', 36), fill=VM, anchor='mm'); d.text((W / 2, 1440), 'Precisa pagar', font=F('Black', 92), fill=VE, anchor='mm'); d.text((W / 2, 1540), 'pra entrar?', font=F('Black', 92), fill=VE, anchor='mm'); return b
@capa
def c15():
    b = fr('1.5'); grad_baixo(b, 900, cor=(4, 30, 18), k=.7); l = Image.new('RGBA', (W, H)); dl = ImageDraw.Draw(l); dl.rounded_rectangle((80, 1210, 1000, 1600), 40, outline=NEON + (255,), width=10)
    b.alpha_composite(l.filter(ImageFilter.GaussianBlur(14))); b.alpha_composite(l); d = ImageDraw.Draw(b)
    d.text((W / 2, 1330), 'PRECISA PAGAR', font=F('Black', 104), fill=BR, anchor='mm'); d.text((W / 2, 1460), 'PRA ENTRAR?', font=F('Black', 104), fill=NEON, anchor='mm'); return b
@capa
def c16():
    b = fr('7.0'); grad_baixo(b, 950); d = ImageDraw.Draw(b); pil(d, W / 2, 1190, 'MITO OU VERDADE?', F('Black', 52), BR, VE, 40)
    txt(d, (W / 2, 1340), '"Tem que pagar', F('Black', 100), BR); txt(d, (W / 2, 1455), 'pra entrar"', F('Black', 100), NEON); return b
@capa
def c17():
    b = fr('9.5'); grad_baixo(b, 1000); d = ImageDraw.Draw(b); d.text((W / 2, 1230), 'você perguntou,', font=F('Bold', 64), fill=MENTA, anchor='mm')
    txt(d, (W / 2, 1350), 'EU RESPONDI', F('Black', 120), BR); pil(d, W / 2, 1510, 'precisa pagar pra entrar?', F('Black', 46), NEON, VE); return b
@capa
def c18():
    b = fundo_verde(); pol = Image.new('RGBA', (800, 1020), BR + (255,)); pol.paste(fr('1.5').crop((60, 260, 1020, 1460)).resize((740, 925), Image.LANCZOS), (30, 30))
    sombra_el(b, pol, 120, 260, 4); d = ImageDraw.Draw(b)
    d.rounded_rectangle((70, 1330, 1010, 1640), 40, fill=VE); d.text((W / 2, 1420), 'PRECISA PAGAR', font=F('Black', 98), fill=BR, anchor='mm'); d.text((W / 2, 1540), 'PRA ENTRAR?', font=F('Black', 98), fill=NEON, anchor='mm'); return b
@capa
def c19():
    b = fr('0.0'); grad_baixo(b, 1000); d = ImageDraw.Draw(b)
    txt(d, (W / 2, 1300), 'É DE GRAÇA', F('Black', 122), BR); txt(d, (W / 2, 1430), 'ENTRAR?', F('Black', 122), NEON); d.text((W / 2, 1560), 'respondi a sua pergunta da caixinha', font=F('Bold', 40), fill=MENTA, anchor='mm'); return b
@capa
def c20():
    b = fr('1.5'); grad_baixo(b, 1000); fita = Image.new('RGBA', (760, 120), (0, 0, 0, 0)); dfit = ImageDraw.Draw(fita)
    dfit.polygon([(0, 0), (760, 0), (730, 60), (760, 120), (0, 120), (30, 60)], fill=OURO[1]); dfit.text((380, 60), 'DÚVIDA Nº 1 DA CAIXINHA', font=F('Black', 44), fill=VE, anchor='mm')
    b.alpha_composite(fita.rotate(-3, expand=True), (150, 1140)); d = ImageDraw.Draw(b)
    txt(d, (W / 2, 1360), 'PRECISA PAGAR', F('Black', 106), BR); txt(d, (W / 2, 1480), 'PRA ENTRAR?', F('Black', 106), NEON); return b
tiles = []
for i, fn in enumerate(C, 1):
    im = fn().convert('RGB'); im.save(f'{OUT}/CAPA-opcao-{i:02d}.jpg', quality=93)
    t = im.crop((0, 240, 1080, 1680)).resize((300, 400)); dt = ImageDraw.Draw(t); dt.rounded_rectangle((8, 8, 64, 52), 10, fill=VE); dt.text((36, 30), str(i), font=F('Black', 30), fill=BR, anchor='mm'); tiles.append(t)
sheet = Image.new('RGB', (5 * 310 + 10, 4 * 410 + 10), 'white')
for i, t in enumerate(tiles): sheet.paste(t, (10 + (i % 5) * 310, 10 + (i // 5) * 410))
sheet.save(f'{OUT}/00-TODAS-AS-20-CAPAS-recorte-da-grade.jpg', quality=92); print('ok', len(C))
