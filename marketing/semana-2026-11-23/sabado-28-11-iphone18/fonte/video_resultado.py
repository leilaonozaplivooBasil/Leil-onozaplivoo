# Resultado do leilão do iPhone 18 Pro Max de 28/11: os 83 lances reais em balões (7 pessoas, sem nomes), ARREMATADO R$ 7.237,
# comparação com a loja (mais de R$ 9 mil) e fechamento atemporal para o feed. Base: video_lances.py.
import os, math, subprocess, glob, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
S = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/ip18'; T = f'{S}/fr'; os.makedirs(T, exist_ok=True); [os.remove(f) for f in glob.glob(f'{T}/*')]
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H, FPS = 1080, 1920, 30; VE, VM, MENTA, BR, NEON, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (226, 52, 52)
OURO = [(122, 84, 18), (201, 150, 46), (247, 216, 128), (255, 240, 190), (214, 166, 60), (140, 98, 24)]
LANCES = [197,1197,1272,1322,1332,1432,1442,1542,1552,1652,1752,1852,1902,2002,2102,2202,2227,2327,2402,2502,2602,2702,2777,2877,2952,3027,3127,3152,3227,3327,3402,3477,3502,3577,3627,3702,3802,3877,3977,4077,4177,4202,4302,4377,4427,4527,4627,4702,4777,4802,4877,4902,4977,5077,5152,5252,5262,5362,5462,5472,5562,5572,5672,5682,5782,5792,5892,5902,5992,6092,6102,6202,6212,6312,6412,6512,6612,6712,6762,6862,6962,7062,7162,7237]
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def emoji(e, s_):
    im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((70, 70), e, font=EMO, embedded_color=True, anchor='mm'); im = im.crop(im.getbbox()); return im.resize((s_, int(s_ * im.height / im.width)), Image.LANCZOS)
def real(v): return f'{v:,.0f}'.replace(',', '.')
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def pop(x): x = max(0, min(1, x)); return 1 + .2 * math.sin(math.pi * x) if x < 1 else 1
def fundo():
    y, x = np.mgrid[0:H, 0:W]; d = np.clip(np.hypot(x - W / 2, y - 650) / 1250, 0, 1)[..., None]
    b = Image.fromarray((np.array((60, 190, 112)) * (1 - d) + np.array((6, 52, 30)) * d).astype('uint8')).convert('RGBA'); return b
def raios(ang0, cy=650):
    r = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(r)
    for a in range(0, 360, 18):
        a0, a1 = math.radians(a + ang0), math.radians(a + ang0 + 7); d.polygon([(W / 2, cy), (W / 2 + 1900 * math.cos(a0), cy + 1900 * math.sin(a0)), (W / 2 + 1900 * math.cos(a1), cy + 1900 * math.sin(a1))], fill=(255, 255, 255, 22))
    return r
def ouro(t, f):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 40, y1 - y0 + 40
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((20 - x0, 20 - y0), t, font=f, fill=255); a = np.zeros((h, w, 3))
    for c in range(3): a[..., c] = np.interp(np.linspace(0, 1, h), np.linspace(0, 1, len(OURO)), [k[c] for k in OURO])[:, None]
    out = Image.new('RGBA', (w + 16, h + 18), (0, 0, 0, 0))
    for i in range(14, 0, -2): out.paste(Image.new('RGBA', (w, h), (4, 30, 18, 255)), (i, i + 2), m)
    out.paste(Image.fromarray(a.astype('uint8')).convert('RGBA'), (0, 0), m); return out
def cola(b, el, cx, cy, esc=1.0, ang=0, sh=True):
    if esc <= .02: return
    if esc != 1: el = el.resize((max(1, int(el.width * esc)), max(1, int(el.height * esc))), Image.BICUBIC)
    if ang: el = el.rotate(ang, Image.BICUBIC, expand=True)
    x, y = int(cx - el.width / 2), int(cy - el.height / 2)
    if sh: s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 110), (x + 10, y + 18), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(16)))
    b.alpha_composite(el, (x, y))
def pil(d, cx, cy, t, f, fu, co, px=34):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .85, cx + w / 2 + px, cy + f.size * .85), f.size, fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
def iphone(larg):
    im = Image.open(f'{S}/ip_preto.webp').convert('RGBA'); a = np.array(im).astype(float); lum = a[..., :3].mean(2); a[..., 3] = np.clip((246 - lum) / 14, 0, 1) * 255
    im = Image.fromarray(a.astype('uint8')); im = im.crop(im.getbbox()); im = im.resize((larg, int(im.height * larg / im.width)), Image.LANCZOS)
    P = 220; h = Image.new('RGBA', (im.width + 2 * P, im.height + 2 * P), (0, 0, 0, 0)); ImageDraw.Draw(h).ellipse((P - 60, P - 40, P + im.width + 60, P + im.height + 40), fill=(255, 255, 255, 170))
    o = h.filter(ImageFilter.GaussianBlur(70)); o.alpha_composite(im, (P, P)); return o
MARTELO = emoji('🔨', 54); FOGO = emoji('🔥', 54)
def balao(v, k, destaque=False):
    w, h = 600, 150; e = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(e)
    d.rounded_rectangle((0, 0, w, h), 40, fill=(255, 240, 190) if destaque else BR); d.polygon([(40 if k % 2 == 0 else w - 40, h - 2), (20 if k % 2 == 0 else w - 20, h + 28), (80 if k % 2 == 0 else w - 80, h - 2)], fill=(255, 240, 190) if destaque else BR)
    d.ellipse((24, 28, 118, 122), fill=VE); e.alpha_composite(FOGO if destaque else MARTELO, (44, 46))
    d.text((140, 48), 'novo lance' if not destaque else 'MAIOR LANCE', font=F('Bold', 30), fill=VM, anchor='lm'); d.text((140, 102), f'R$ {real(v)}', font=F('Black', 64), fill=VE, anchor='lm'); return e
IP = iphone(400); BG = fundo()
n = 0; t_ini, t_fim = 2.6, 11.0; tempos = [t_ini + (t_fim - t_ini) * (k / (len(LANCES) - 1)) ** 0.8 for k in range(len(LANCES))]
pops = []
def salva(b):
    global n; b.convert('RGB').save(f'{T}/o_{n:04d}.jpg', quality=90); n += 1
for i in range(int(19.0 * FPS)):
    t = i / FPS; b = BG.copy(); b.alpha_composite(raios(t * 18)); d = ImageDraw.Draw(b)
    flut = 10 * math.sin(t * 2.2)
    if t < 13.0:
        pil(d, W / 2, 285, '● OLHA COMO FOI ESSE LEILÃO' if t < 11 else '● ARREMATADO!', F('Black', 38), VERM, BR)
        cola(b, ouro('iPHONE 18 PRO MAX', F('Black', 90)), W / 2, 420, ease(t / .35) + 1e-3, sh=False)
        cola(b, IP, W / 2, 790 + flut, ease((t - .2) / .5) * (1 + .03 * math.sin(t * 1.3)) + 1e-3, -7 + 3 * math.sin(t), sh=False)
        vis = [k for k, tk in enumerate(tempos) if tk <= t]
        if vis:
            k = vis[-1]; d = ImageDraw.Draw(b); d.text((W / 2, 1110), f'{len(vis)} lances', font=F('Black', 44), fill=MENTA, anchor='mm')
            # chat de balões: o mais novo embaixo, empurrando os antigos pra cima
            for j, kk in enumerate(reversed(vis[-3:])):
                idade = t - tempos[kk]; y = 1660 - j * 165 - 30 * (1 - ease(idade / .18)) * (j == 0)
                bal = balao(LANCES[kk], kk, destaque=(kk == len(LANCES) - 1))
                x = W / 2 - 110 if kk % 2 == 0 else W / 2 + 110; esc = pop(idade / .25) if j == 0 else 1
                alfa_ok = 1 if j < 3 else .5
                if alfa_ok < 1: bal.putalpha(Image.fromarray((np.array(bal.split()[3]) * alfa_ok).astype('uint8')))
                cola(b, bal, x, y, esc, sh=(j == 0))
        if t >= 11.0:
            u = t - 11.0; st = Image.new('RGBA', (760, 260), (0, 0, 0, 0)); ds = ImageDraw.Draw(st); ds.rounded_rectangle((6, 6, 754, 254), 34, fill=VERM)
            ds.text((380, 80), 'ARREMATADO', font=F('Black', 72), fill=BR, anchor='mm'); ds.text((380, 180), 'R$ 7.237', font=F('Black', 110), fill=BR, anchor='mm')
            cola(b, st, W / 2, 1150, pop(u / .35) * ease(u / .15) + 1e-3, -6)
    elif t < 16.3:
        u = t - 13.0
        cola(b, ouro('QUANTO CUSTA', F('Black', 110)), W / 2, 330, ease(u / .3) + 1e-3, sh=False)
        cola(b, IP, W / 2, 700 + flut, .75, -7 + 3 * math.sin(t), sh=False)
        if u > .4:
            d = ImageDraw.Draw(b); e = ease((u - .4) / .2); d.rounded_rectangle((120, 1000, W - 120, 1170), 40, fill=(255, 255, 255, int(230 * e)))
            d.text((W / 2, 1045), 'NA LOJA', font=F('Black', 40), fill=VM, anchor='mm'); d.text((W / 2, 1115), 'mais de R$ 9.000', font=F('Black', 70), fill=VE, anchor='mm')
            if u > 1.0: d.line([(200, 1122), (W - 200, 1104)], fill=VERM + (210,), width=6)
        if u > 1.4:
            st = Image.new('RGBA', (840, 300), (0, 0, 0, 0)); ds = ImageDraw.Draw(st); ds.rounded_rectangle((6, 6, 834, 294), 40, fill=NEON)
            ds.text((420, 85), 'NO LEILÃO SAIU POR', font=F('Black', 54), fill=VE, anchor='mm'); ds.text((420, 200), 'R$ 7.237', font=F('Black', 130), fill=VE, anchor='mm')
            cola(b, st, W / 2, 1400, pop((u - 1.4) / .35) * ease((u - 1.4) / .15) + 1e-3, -3)
    else:
        u = t - 16.3
        cola(b, ouro('83 LANCES', F('Black', 120)), W / 2, 330, sh=False); d = ImageDraw.Draw(b)
        d.text((W / 2, 450), '7 pessoas disputando ao vivo', font=F('Black', 48), fill=BR, anchor='mm')
        cola(b, IP, W / 2, 800 + flut, .8, -7, sh=False)
        d = ImageDraw.Draw(b); d.rounded_rectangle((100, 1140, W - 100, 1420), 44, fill=BR)
        d.text((W / 2, 1210), 'O PRÓXIMO', font=F('Black', 70), fill=VM, anchor='mm'); d.text((W / 2, 1300), 'PODE SER VOCÊ', font=F('Black', 86), fill=VE, anchor='mm'); d.text((W / 2, 1375), 'aqui quem decide o preço é o lance', font=F('Bold', 38), fill=VM, anchor='mm')
        lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((240, 240)); b.alpha_composite(lg, ((W - lg.width) // 2, 1480))
    salva(b)
TT = n / FPS; VZ = '/home/user/leilonozap/public/sala/voz/leiloeiro-'; SF = f'{MK}/videos/leila-chegou-iphone/sfx'
FALAS = [('abertura-1', 0.1), ('guerra-1', 4.4), ('guerra-2', 7.6), ('vendido-2', 11.0), ('despedida-1', 16.4)]
POPS = [tempos[k] for k in range(0, len(LANCES), 3)]
ins = ''.join(f' -i {VZ}{a}.mp3' for a, _ in FALAS) + f' -i {SF}/martelo.mp3' + ''.join(f' -i {SF}/pop.mp3' for _ in POPS)
nf = len(FALAS); fc = ''.join(f'[{k + 1}:a]volume=1.6,adelay={int(t * 1000)}|{int(t * 1000)}[f{k}];' for k, (_, t) in enumerate(FALAS))
fc += f'[{nf + 1}:a]volume=1.1,adelay=10950|10950[mt];' + ''.join(f'[{nf + 2 + j}:a]volume=0.35,adelay={int(x * 1000)}|{int(x * 1000)}[p{j}];' for j, x in enumerate(POPS))
fc += ''.join(f'[f{k}]' for k in range(nf)) + f'amix=inputs={nf}:normalize=0,asplit=2[voz][sc];'
fc += f'[0:a]atrim=0:{TT:.2f},asetpts=N/SR/TB,volume=0.55,afade=t=in:d=0.3,afade=t=out:st={TT - 0.8:.2f}:d=0.8[m];[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=10:release=350[md];'
fc += '[voz][md][mt]' + ''.join(f'[p{j}]' for j in range(len(POPS))) + f'amix=inputs={3 + len(POPS)}:normalize=0,alimiter=limit=0.95[a]'
subprocess.run(f'ffmpeg -nostdin -v error -y -ss 30 -i /home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3{ins} -filter_complex "{fc}" -map "[a]" -t {TT:.2f} -ar 48000 {T}/mix.wav', shell=True, check=True)
subprocess.run(f'ffmpeg -nostdin -v error -y -framerate {FPS} -i {T}/o_%04d.jpg -i {T}/mix.wav -map 0:v -map 1:a -c:v libx264 -pix_fmt yuv420p -crf 19 -c:a aac -b:a 160k -t {TT:.2f} -movflags +faststart {OUT}/VIDEO-iphone18-resultado-83-lances.mp4', shell=True, check=True)
subprocess.run(f'ffmpeg -nostdin -v error -y -i {T}/o_{int(14.9 * FPS):04d}.jpg {OUT}/CAPA-video-iphone18-resultado.jpg', shell=True, check=True)
print('ok', TT)
