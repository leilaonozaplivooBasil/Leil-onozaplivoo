# Vídeo "LOTE DE TÊNIS HOJE 20H" (01/12), ideia B da Natália: chuva de tênis + preço + tela real do site + chamada pro executivo.
# Números do lote mais barato em relação ao mercado (lida no site em 01/12): lance mínimo R$ 12.163 pelo lote de ~100 pares (~R$ 122 o par),
# média nas lojas R$ 374 o par (R$ 37.372 o lote). Fotos reais com a folha do fornecedor ("LOTE 36") borrada. Sem "lucro se revender".
import os, subprocess, glob, random, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
SP = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/tenis'
AN = lambda t: ImageFont.truetype(f'{MK}/marca/fontes/anton-latin-400-normal.woff', t)
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
W, H, FPS = 1080, 1920, 30; VE, VM, MENTA, BR, NEON, OURO, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (245, 196, 81), (226, 52, 52)
NAR = f'{SP}/voz2.mp3'; DUR = 51.6; LEAD = 0.3; TOT = LEAD + DUR + 1.0
TEN = [Image.open(f'{AQ}/t{i}.png').convert('RGBA') for i in range(4)]
FOT = [Image.open(f'{AQ}/L-{n}.jpg').convert('RGB') for n in (3001, 3002, 3003)]
REC = sorted(glob.glob(f'{SP}/f/*.jpg'))[3:48]
LEIL = Image.open(f'{MK}/marca/leiloeiro-martelo-sem-fundo.png').convert('RGBA')
LOGO = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); LOGO.thumbnail((260, 100))
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def fundo(c1=(30, 110, 68), c2=(5, 32, 20)):
    y, x = np.mgrid[0:H, 0:W]; d = np.clip(np.hypot(x - W / 2, y - 900) / 1400, 0, 1)[..., None]
    return Image.fromarray((np.array(c1) * (1 - d) + np.array(c2) * d).astype('uint8')).convert('RGBA')
BG = fundo(); BGR = fundo((200, 40, 40), (70, 8, 8))
def ouro_txt(t, f, prof=8):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 30, y1 - y0 + 30
    m = Image.new('L', (w, h)); ImageDraw.Draw(m).text((15 - x0, 15 - y0), t, font=f, fill=255); o = Image.new('RGBA', (w + prof, h + prof))
    for i in range(prof, 0, -1): o.paste(Image.new('RGBA', (w, h), (90, 56, 12, 255)), (i // 2, i), m)
    g = np.zeros((h, w, 3)); ys = np.linspace(0, 1, h)
    for c, cs in enumerate(zip((255, 244, 200), (246, 205, 110), (196, 140, 50), (232, 182, 86), (150, 98, 32))): g[..., c] = np.interp(ys, [0, .35, .55, .62, 1], cs)[:, None]
    o.paste(Image.fromarray(g.astype('uint8')).convert('RGBA'), (0, 0), m); return o
def branco_txt(t, f, cor=BR, prof=6):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 30, y1 - y0 + 30
    m = Image.new('L', (w, h)); ImageDraw.Draw(m).text((15 - x0, 15 - y0), t, font=f, fill=255); o = Image.new('RGBA', (w + prof, h + prof))
    for i in range(prof, 0, -1): o.paste(Image.new('RGBA', (w, h), (0, 0, 0, 160)), (i // 2, i), m)
    o.paste(Image.new('RGBA', (w, h), cor + (255,)), (0, 0), m); return o
def cola(b, el, cx, cy, ang=0, esc=1, sh=True, alfa=1):
    if esc != 1: el = el.resize((max(1, int(el.width * esc)), max(1, int(el.height * esc))), Image.BILINEAR)
    if ang: el = el.rotate(ang, Image.BILINEAR, expand=True)
    if alfa < 1: el = el.copy(); el.putalpha(el.getchannel('A').point(lambda v: int(v * alfa)))
    x, y = int(cx - el.width / 2), int(cy - el.height / 2)
    if sh: s = Image.new('RGBA', b.size); s.paste((0, 0, 0, 120), (x + 10, y + 18), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(16)))
    b.alpha_composite(el, (x, y))
def emoji(e, s):
    im = Image.new('RGBA', (140, 140)); ImageDraw.Draw(im).text((70, 70), e, font=EMO, embedded_color=True, anchor='mm'); im = im.crop(im.getbbox()); return im.resize((s, int(s * im.height / im.width)), Image.LANCZOS)
def foto_card(im, w, h, zoom=1.0):
    k = max(w / im.width, h / im.height) * zoom; r = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    r = r.crop(((r.width - w) // 2, (r.height - h) // 2, (r.width - w) // 2 + w, (r.height - h) // 2 + h))
    m = Image.new('L', (w, h)); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 30, fill=255)
    o = Image.new('RGBA', (w + 20, h + 20)); ImageDraw.Draw(o).rounded_rectangle((0, 0, w + 19, h + 19), 40, fill=BR); o.paste(r, (10, 10), m); return o
def celular(img, larg=740, hh=1180):
    k = larg / img.width; im = img.resize((larg, int(img.height * k)), Image.LANCZOS).crop((0, 0, larg, hh))
    m = Image.new('L', im.size); ImageDraw.Draw(m).rounded_rectangle((0, 0, larg - 1, hh - 1), 40, fill=255)
    c = Image.new('RGBA', (larg + 28, hh + 28)); ImageDraw.Draw(c).rounded_rectangle((0, 0, larg + 27, hh + 27), 54, fill=(14, 22, 18)); c.paste(im, (14, 14), m); return c

# ---- chuva de tênis: cada tênis cai e para na pilha ----
random.seed(7); TEN_S = []
for i in range(64):
    ts = 1.25 + i * 0.105 + random.uniform(-.05, .05); esc = random.uniform(.24, .32); camada = i // 9
    TEN_S.append(dict(ts=ts, x=random.uniform(90, W - 90), y=1640 - camada * 62 + random.uniform(-25, 25), ang=random.uniform(-35, 35), giro=random.uniform(-200, 200), img=TEN[i % 4], esc=esc))
TEN_C = {}
def tenis_img(s):
    k = (id(s['img']), round(s['esc'], 2))
    if k not in TEN_C: TEN_C[k] = s['img'].resize((int(s['img'].width * s['esc']), int(s['img'].height * s['esc'])), Image.LANCZOS)
    return TEN_C[k]
PILHA = None
def pilha(b, t, alfa=1.0):
    global PILHA
    if t > 9.0 and alfa == 1.0:
        if PILHA is None: PILHA = Image.new('RGBA', (W, H)); [cola(PILHA, tenis_img(s), s['x'], s['y'], s['ang'], sh=False) for s in TEN_S]
        b.alpha_composite(PILHA); return
    for s in TEN_S:
        u = t - s['ts']
        if u < 0: continue
        dur = 0.55; y = -150 + (s['y'] + 150) * min(1, (u / dur) ** 2); ang = s['ang'] + s['giro'] * max(0, dur - u)
        cola(b, tenis_img(s), s['x'], y, ang, sh=False, alfa=alfa)

LEG = [(0.2, 1.1, '*ATENÇÃO!*'), (1.3, 5.55, 'Hoje, às *8 da noite*, tem lote sendo leiloado'), (5.55, 8.2, 'mais de *100 pares de tênis!*'),
       (8.2, 13.62, 'avaliados em média em *R$ 374* nas lojas'), (13.62, 17.0, 'e o lance pra levar o *lote inteiro*'), (17.0, 19.52, 'sai por uns *R$ 122 o par!*'),
       (19.52, 21.05, 'Você não tá *entendendo?!*'), (21.05, 25.72, 'É a sua oportunidade de *renda extra*'), (25.72, 28.3, 'ou *presentear a família* no Natal!'),
       (28.3, 29.3, 'E o *risco?*'), (29.3, 32.5, 'Fica tranquilo: se *não arrematar*…'), (32.5, 35.55, 'seu saldo *não fica parado*'), (35.55, 37.58, '*Saca quando quiser!*'),
       (37.58, 42.65, 'O maior risco é *perder essa oportunidade!*'), (42.65, 46.92, 'Liga *AGORA* pro seu executivo'), (46.92, 49.25, 'antes que *acabe!*'), (49.25, 60, 'Abraços do *leiloeiro!*')]
def rich(d, cx, y, txt, f):
    p = txt.split('*'); w = sum(d.textlength(s, font=f) for s in p); x = cx - w / 2
    for i, s in enumerate(p): d.text((x, y), s, font=f, fill=OURO if i % 2 else BR, anchor='lm'); x += d.textlength(s, font=f)
def legenda(b, t):
    for a, z, tx in LEG:
        if a <= t < z:
            d = ImageDraw.Draw(b); f = F('Black', 48)
            while d.textlength(tx.replace('*', ''), font=f) > 960: f = F('Black', f.size - 2)
            w = d.textlength(tx.replace('*', ''), font=f) + 64; e = ease((t - a) / .15); y = 1795 + 20 * (1 - e)
            d.rounded_rectangle((W / 2 - w / 2, y - 50, W / 2 + w / 2, y + 50), 30, fill=VE + (240,), outline=NEON, width=4); rich(d, W / 2, y, tx, f); return
def topo(b, l1, l2, u, y=170, cor2=OURO):
    a = ease(u / .25); cola(b, branco_txt(l1, AN(86)), W / 2, y - 30 * (1 - a), alfa=a)
    cola(b, ouro_txt(l2, AN(112)) if cor2 == OURO else branco_txt(l2, AN(112), cor2), W / 2, y + 110 - 30 * (1 - a), alfa=a)
def leiloeiro(b, t, cx, cy, larg):
    l = LEIL.copy(); l.thumbnail((larg, larg * 1.3)); bob = 8 * np.sin(t * 6); cola(b, l, cx, cy + bob, 2 * np.sin(t * 3), sh=False)
def selo(b, txt, cx, cy, ang, esc=1, cor=VERM):
    f = AN(64); d0 = ImageDraw.Draw(Image.new('L', (1, 1))); w = d0.textlength(txt, font=f) + 60
    s = Image.new('RGBA', (int(w) + 10, 120)); d = ImageDraw.Draw(s); d.rounded_rectangle((0, 0, w, 110), 26, fill=cor, outline=BR, width=5); d.text((w / 2, 55), txt, font=f, fill=BR, anchor='mm')
    cola(b, s, cx, cy, ang, esc)
def etiqueta(linha1, valor, linha2, cor, cor_txt):
    s = Image.new('RGBA', (620, 330)); d = ImageDraw.Draw(s)
    d.rounded_rectangle((0, 0, 619, 329), 40, fill=cor, outline=BR, width=6); d.ellipse((30, 140, 62, 172), fill=(0, 0, 0, 0), outline=BR, width=5)
    d.text((335, 62), linha1, font=AN(46), fill=cor_txt, anchor='mm'); d.text((335, 170), valor, font=AN(130), fill=cor_txt, anchor='mm'); d.text((335, 272), linha2, font=F('Black', 34), fill=cor_txt, anchor='mm'); return s
ET1 = etiqueta('MÉDIA NAS LOJAS', 'R$ 374', 'cada par, novo', BR, VE); ET2 = etiqueta('NO LANCE DO LOTE', 'R$ 122', 'por par (aprox.)', OURO, VE)

def quadro(t):
    ta = t - LEAD
    if ta < 1.15:  # ATENÇÃO
        b = (BGR if int(ta * 8) % 2 == 0 else BG).copy(); e = ease(ta / .2); sx = 14 * np.sin(ta * 60) * (1 - ease(ta / .9))
        cola(b, emoji('⚠️', 220), W / 2 + sx, 640, esc=.6 + .4 * e); cola(b, branco_txt('ATENÇÃO!', AN(190)), W / 2 + sx, 930, esc=.5 + .5 * e)
        legenda(b, ta); return b
    b = BG.copy()
    if ta < 21.05:  # chuva de tênis, preço, "não tá entendendo"
        pilha(b, ta)
        if ta < 8.2:
            cola(b, ouro_txt('HOJE · 20H', AN(150)), W / 2, 250 - 40 * (1 - ease((ta - 1.3) / .3)), alfa=ease((ta - 1.3) / .3))
            if ta > 5.55: e = ease((ta - 5.55) / .25); cola(b, branco_txt('+100 PARES', AN(170)), W / 2, 470, esc=1.4 - .4 * e, alfa=e); cola(b, branco_txt('DE TÊNIS', AN(110), MENTA), W / 2, 620, alfa=e)
            leiloeiro(b, ta, W / 2, 1180, 520)
        elif ta < 19.52:
            cola(b, branco_txt('LOTE COM +100 PARES', AN(80)), W / 2, 170)
            e1 = ease((ta - 9.6) / .35)
            if ta > 9.6:
                cola(b, ET1, W / 2 - 40 * (1 - e1), 520 - 300 * (1 - e1), -6 * e1, alfa=e1)
                if ta > 17.0: d = ImageDraw.Draw(b); k = ease((ta - 17.0) / .2); d.line([(W / 2 - 250, 590), (W / 2 - 250 + 500 * k, 470)], fill=VERM, width=16)
            if ta > 13.62:
                e = ease((ta - 13.62) / .3); cola(b, branco_txt('LANCE PRO LOTE INTEIRO', AN(66), MENTA), W / 2, 748, alfa=e)
            if ta > 17.0:
                e2 = ease((ta - 17.0) / .18); cola(b, ET2, W / 2 + 60, 1000, 5, esc=1.5 - .5 * e2, alfa=e2)
                d = ImageDraw.Draw(b); f = F('Black', 36); tx = 'lance atual: R$ 12.163 pelo lote todo'; w = d.textlength(tx, font=f) + 50
                d.rounded_rectangle((W / 2 - w / 2, 1205, W / 2 + w / 2, 1277), 36, fill=VE + (245,)); d.text((W / 2, 1241), tx, font=f, fill=BR, anchor='mm')
            leiloeiro(b, ta, 170, 1450, 300)
        else:
            u = ta - 19.52; sx = 16 * np.sin(u * 50) * (1 - ease(u / .8))
            cola(b, branco_txt('VOCÊ NÃO TÁ', AN(130)), W / 2 + sx, 560, esc=1.3 - .3 * ease(u / .2)); cola(b, ouro_txt('ENTENDENDO?!', AN(150)), W / 2 + sx, 740, esc=1.3 - .3 * ease((u - .3) / .2), alfa=ease((u - .3) / .1))
            cola(b, emoji('🤯', 200), W / 2, 980); leiloeiro(b, ta, 170, 1450, 300)
    elif ta < 37.58:  # tela real do site + fotos
        k = (ta - 21.05) / (37.58 - 21.05); i = min(len(REC) - 1, int(ease(k) * (len(REC) - 1)))
        cola(b, celular(Image.open(REC[i]).convert('RGB')), W / 2 + 70, 1060)
        if ta < 28.3: tit = ('RENDA EXTRA', 'NO FIM DE ANO') if ta < 25.72 else ('PRESENTE', 'DE NATAL!'); u = ta - (21.05 if ta < 25.72 else 25.72)
        elif ta < 29.3: tit = ('E O', 'RISCO?'); u = ta - 28.3
        elif ta < 35.55: tit = ('SEU SALDO', 'NÃO FICA PARADO'); u = ta - 29.3
        else: tit = ('SACA QUANDO', 'QUISER!'); u = ta - 35.55
        topo(b, *tit, u)
        if 25.72 <= ta < 28.3: cola(b, emoji('🎄', 150), 140, 560, -10); cola(b, emoji('🎁', 140), 950, 600, 10)
        if ta < 25.72: cola(b, emoji('💰', 150), 130, 560, -10)
        d = ImageDraw.Draw(b); f = F('Bold', 26); tx = 'produtos de devolução · vendidos no estado em que estão'; d.text((W / 2, 1690), tx, font=f, fill=MENTA, anchor='mm')
        leiloeiro(b, ta, 150, 1480, 260)
    elif ta < 42.65:  # fotos reais: não perca
        u = ta - 37.58
        for j, (x, y, a) in enumerate([(300, 760, -6), (780, 820, 5), (540, 1180, -2)]):
            if u > j * .35: e = ease((u - j * .35) / .3); cola(b, foto_card(FOT[j], 420, 520, 1 + .04 * u), x, y + 40 * (1 - e), a, alfa=e)
        topo(b, 'NÃO PERCA', 'ESSA OPORTUNIDADE', u); selo(b, 'FOTOS REAIS DO LOTE', W / 2, 1560, -3, .8)
    elif ta < 49.25:  # CTA executivo
        u = ta - 42.65; sx = 10 * np.sin(u * 40) * (u < 1.2)
        b = BG.copy(); cola(b, branco_txt('LIGA AGORA', AN(170)), W / 2 + sx, 330, esc=1.2 - .2 * ease(u / .2))
        cola(b, ouro_txt('PRO SEU EXECUTIVO', AN(118)), W / 2 + sx, 520)
        r = 1 + .08 * np.sin(u * 18); ImageDraw.Draw(b).ellipse((W / 2 - 190, 670, W / 2 + 190, 1050), fill=NEON); cola(b, emoji('📞', 260), W / 2 + 14 * np.sin(u * 30), 860, 12 * np.sin(u * 25), esc=r)
        d = ImageDraw.Draw(b); [d.arc((W / 2 - 200 - 40 * k, 660 - 40 * k, W / 2 + 200 + 40 * k, 1060 + 40 * k), 300, 340, fill=NEON, width=10) for k in range(3) if int(u * 4) % 3 >= k]
        selo(b, 'ANTES QUE ACABE · HOJE 20H', W / 2, 1190, -2, .85)
        leiloeiro(b, ta, 180, 1460, 300)
    else:  # despedida
        u = ta - 49.25; leiloeiro(b, ta, W / 2, 1020, 640)
        cola(b, branco_txt('ABRAÇOS DO', AN(100)), W / 2, 260, alfa=ease(u / .3)); cola(b, ouro_txt('LEILOEIRO!', AN(140)), W / 2, 400, alfa=ease(u / .3))
        b.alpha_composite(LOGO, ((W - LOGO.width) // 2, 1560))
    legenda(b, ta); return b

n = int(TOT * FPS)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', f'{SP}/v.mp4'], stdin=subprocess.PIPE)
for i in range(n): enc.stdin.write(quadro(i / FPS).convert('RGB').tobytes())
enc.stdin.close(); enc.wait()
TR = '/home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3'
fc = (f'[1:a]adelay={int(LEAD * 1000)}|{int(LEAD * 1000)},volume=1.5,asplit=2[voz][sc];[2:a]volume=0.4,afade=t=in:d=0.3,afade=t=out:st={TOT - 1.2:.2f}:d=1.2[m];'
      f'[m][sc]sidechaincompress=threshold=0.02:ratio=10:attack=12:release=400[md];[voz][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
subprocess.run(f'ffmpeg -v error -y -i {SP}/v.mp4 -i {NAR} -stream_loop -1 -i {TR} -filter_complex "{fc}" -map 0:v -map "[a]" -t {TOT:.2f} -c:v copy -c:a aac -b:a 192k -movflags +faststart "{OUT}/LOTE-TENIS-hoje-20h-leiloeiro.mp4"', shell=True, check=True)
quadro(LEAD + 18.5).convert('RGB').save(f'{OUT}/CAPA-lote-tenis.jpg', quality=93)
print('ok', round(TOT, 1))
