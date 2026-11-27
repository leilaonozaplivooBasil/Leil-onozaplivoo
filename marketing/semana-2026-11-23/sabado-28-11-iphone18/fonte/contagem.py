# Contagem do leilão do iPhone 18 Pro Max (sáb 28/11, 20h) — mesmo visual da contagem do GTA, com o iPhone.
# v2 do dia do GTA (25/11): visual NOVO, diferente do carrossel e dos stories de ontem.
# Fundo branco-gelo, palco com halo menta, dourado metálico (HOJE, moldura, confete) e verde-escuro da marca.
# Uso: python3 dia_gta_v2.py <slot> <lance> <pessoas>   slots: hoje 12h 16h 18h30 19h30 19h50
import os, sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); MK = '/home/user/Leil-onozaplivoo/marketing'
FOT = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/arrem'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
VE, VM, MENTA, BR, NEON = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126)
OURO = [(122, 84, 18), (201, 150, 46), (247, 216, 128), (255, 240, 190), (214, 166, 60), (140, 98, 24)]
SLOTS = {'amanha': ('AMANHÃ', 'SÁBADO · 20H · AO VIVO'), 'hoje': ('HOJE', 'ÀS 20H · AO VIVO'), '12h': ('FALTAM 8H', 'AINDA DÁ TEMPO'), '16h': ('FALTAM 4H', 'TÁ ESQUENTANDO'),
         '18h30': ('1H30', 'RETA FINAL'), '19h30': ('30 MIN', 'ÚLTIMA CHAMADA'), '19h50': ('10 MIN', 'É AGORA!')}
slot, lance, pessoas = sys.argv[1], sys.argv[2], int(sys.argv[3]); grande, sub = SLOTS[slot]; preco = f'R$ {lance}'
def gradiente(w, h, cores):
    ys = np.linspace(0, 1, h)[:, None]; pos = np.linspace(0, 1, len(cores)); a = np.zeros((h, w, 3))
    for c in range(3): a[..., c] = np.interp(ys, pos, [k[c] for k in cores])
    return Image.fromarray(a.astype('uint8')).convert('RGBA')
def ouro_txt(t, f, contorno=VE):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 40, y1 - y0 + 40
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((20 - x0, 20 - y0), t, font=f, fill=255)
    out = Image.new('RGBA', (w + 16, h + 20), (0, 0, 0, 0)); sh = Image.new('RGBA', (w, h), contorno + (255,)); out.paste(sh, (8, 14), m)   # sombra sólida verde
    g = gradiente(w, h, OURO); out.paste(g, (0, 0), m)
    hl = Image.new('RGBA', (w, h), (255, 255, 255, 0)); ImageDraw.Draw(hl).rectangle((0, int(h * .30), w, int(h * .38)), fill=(255, 255, 255, 120)); out.alpha_composite(Image.composite(hl, Image.new('RGBA', (w, h)), m), (0, 0))
    return out
def fundo(W, H, cy):
    y, x = np.mgrid[0:H, 0:W]; dd = np.clip(np.hypot(x - W / 2, (y - cy) * .9) / 900, 0, 1)
    a = np.array((222, 244, 230))[None, None] * (1 - dd[..., None]) + np.array((250, 251, 248))[None, None] * dd[..., None]
    b = Image.fromarray(a.astype('uint8')).convert('RGBA'); r = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(r)
    for i, ang in enumerate(range(0, 360, 15)):                 # raios dourados finos atrás do produto
        a0, a1 = math.radians(ang), math.radians(ang + 4); L = 1600
        d.polygon([(W / 2, cy), (W / 2 + L * math.cos(a0), cy + L * math.sin(a0)), (W / 2 + L * math.cos(a1), cy + L * math.sin(a1))], fill=(214, 166, 60, 26))
    b.alpha_composite(r.filter(ImageFilter.GaussianBlur(3)))
    for i in range(-8, 30):                                     # listras diagonais menta
        d2 = ImageDraw.Draw(b); x0 = i * 90; d2.line((x0, 0, x0 - H * .5, H), fill=(232, 243, 236, 255), width=3)
    return b
def confete(b, n, seed, area):
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = area
    for _ in range(n):
        w, h = int(rng.integers(10, 22)), int(rng.integers(22, 40)); c = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        cor = [OURO[2], OURO[1], OURO[4], NEON, VM][int(rng.integers(0, 5))]; ImageDraw.Draw(c).rounded_rectangle((0, 0, w - 1, h - 1), 4, fill=cor + (255,))
        c = c.rotate(float(rng.uniform(0, 180)), Image.BICUBIC, expand=True); xx = int(rng.integers(x0, 210)) if rng.random() < .5 else int(rng.integers(870, x1 - 20)); b.alpha_composite(c, (xx, int(rng.integers(y0, y1))))
def cola(b, el, cx, cy, ang=0, sh=True):
    el = el.rotate(ang, Image.BICUBIC, expand=True); x, y = int(cx - el.width / 2), int(cy - el.height / 2)
    if sh:
        s = Image.new('RGBA', b.size); s.paste((10, 61, 38, 90), (x + 10, y + 22), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(20)))
    b.alpha_composite(el, (x, y))
def gta(w):   # aqui = o iPhone 18 Pro Max (fundo branco removido)
    im = Image.open('/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/ip18/ip_preto.webp').convert('RGBA'); a = np.array(im).astype(float); lum = a[..., :3].mean(2); a[..., 3] = np.clip((246 - lum) / 14, 0, 1) * 255
    im = Image.fromarray(a.astype('uint8')); im = im.crop(im.getbbox()); w = int(w * 1.0); return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
def placar(w, h):
    e = Image.new('RGBA', (w, h), (0, 0, 0, 0)); g = gradiente(w, h, OURO); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 40, fill=255); e.paste(g, (0, 0), m)
    d = ImageDraw.Draw(e); d.rounded_rectangle((10, 10, w - 11, h - 11), 32, fill=VE)
    d.text((w / 2, h * .2), ('LANCE INICIAL' if pessoas == 0 else 'LANCE AGORA'), font=F('Black', int(h * .13)), fill=OURO[3], anchor='mm')
    fv = F('Black', int(h * .40))
    while d.textlength(preco, font=fv) > w - 80: fv = F('Black', fv.size - 4)
    d.text((w / 2, h * .52), preco, font=fv, fill=BR, anchor='mm')
    d.text((w / 2, h * .83), ('quem der o maior lance às 20h leva' if pessoas == 0 else f'{pessoas} {"pessoa" if pessoas == 1 else "pessoas"} na disputa · maior lance às 20h leva'), font=F('Bold', 30), fill=MENTA, anchor='mm'); return e
def pil(d, cx, cy, t, f, fu, co, px=34):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .85, cx + w / 2 + px, cy + f.size * .85), f.size, fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
def medalha(r):
    e = Image.new('RGBA', (2 * r, 2 * r), (0, 0, 0, 0)); g = gradiente(2 * r, 2 * r, OURO); m = Image.new('L', (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255); e.paste(g, (0, 0), m)
    d = ImageDraw.Draw(e); d.ellipse((16, 16, 2 * r - 17, 2 * r - 17), fill=VE); d.ellipse((34, 34, 2 * r - 35, 2 * r - 35), outline=OURO[2], width=3)
    return e
def arte(W, H, story):
    if story: L = dict(top=230, hoje=230, big=(440, 230), sub=600, cy=930, med=280, box=330, lab=1240, plac=(1420, 860, 260), cta=1690)
    else: L = dict(top=40, hoje=170, big=(185, 170), sub=310, cy=580, med=225, box=270, lab=830, plac=(1010, 820, 230), cta=1215)
    top = L['top']; cy = L['cy']
    b = fundo(W, H, cy); confete(b, 30, 3, (0, top, W, top + 380)); d = ImageDraw.Draw(b)
    lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((170, 170))
    d.rounded_rectangle((36, top - 6, 36 + lg.width + 28, top + lg.height + 8), 26, fill=VE); b.alpha_composite(lg, (50, top))
    d = ImageDraw.Draw(b); pil(d, W - 220, top + 40, '● AO VIVO NO SITE', F('Black', 28), (226, 52, 52), BR, 26)
    big = ouro_txt(grande, F('Black', L['big'][1] if len(grande) <= 4 else int(L['big'][1] * .7))); cola(b, big, W / 2, L['big'][0], -3, sh=False)
    d = ImageDraw.Draw(b); pil(d, W / 2, L['sub'], sub, F('Black', 46 if story else 40), VE, OURO[3], 40)
    cola(b, medalha(L['med']), W / 2, cy, 0)
    cola(b, gta(L['box']), W / 2, cy, 4)
    d = ImageDraw.Draw(b); pil(d, W / 2, L['lab'], 'iPHONE 18 PRO MAX', F('Black', 52 if story else 44), BR, VE, 34)
    py, pw, ph = L['plac']; cola(b, placar(pw, ph), W / 2, py, -1.5)
    d = ImageDraw.Draw(b)
    if story:
        if False: d.text((W / 2, 1600), '', font=F('Bold', 36), fill=VM, anchor='mm')
        pil(d, W / 2, L['cta'], 'responde EU QUERO que eu te mando o link', F('Black', 40), VE, BR, 36)
    else:
        pil(d, W / 2, L['cta'], 'o link pra participar está na mensagem ↓', F('Black', 34), VE, BR, 34)
    return b.convert('RGB')
arte(1080, 1920, True).save(f'{AQ}/contagem/STORY-{slot}-iphone18.jpg', quality=94)
arte(1080, 1350, False).save(f'{AQ}/contagem/VENDEDORES-{slot}-iphone18.jpg', quality=94); print('ok', slot, preco)
