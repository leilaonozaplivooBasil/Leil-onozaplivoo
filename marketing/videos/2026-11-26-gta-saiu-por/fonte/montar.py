# Resultado do leilão do GTA VI (25/11): saiu por R$ 86,47 (33 lances, 7 pessoas; loja ~R$ 338). Vídeo curto ~19s.
# Usa a gravação de tela do fim do leilão com os NOMES BORRADOS e a linha de "% abaixo do mercado" coberta (sem % no Instagram).
import os, subprocess, glob, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
S = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/gtafim'; T = f'{S}/fr'; os.makedirs(T, exist_ok=True)
FOT = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/arrem'
MUS = f'{MK}/videos/2026-11-03-quem-posta-e-a-gente/fonte/trilha-C-house-brasileiro.mp3'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H, FPS = 1080, 1920, 30; VE, VM, MENTA, BR, NEON, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (226, 52, 52)
OURO = [(122, 84, 18), (201, 150, 46), (247, 216, 128), (255, 240, 190), (214, 166, 60), (140, 98, 24)]
def sh(c): subprocess.run(c, shell=True, check=True)
PW = 640; K = PW / 1170   # largura da tela do celular no vídeo
for f in glob.glob(f'{T}/*'): os.remove(f)
sh(f'ffmpeg -nostdin -v error -y -ss 4.0 -t 11.9 -i {S}/tela.mp4 -vf "setpts=PTS/1.5,fps=30,scale={PW}:-2" {T}/a_%04d.jpg')
sh(f'ffmpeg -nostdin -v error -y -ss 21.3 -t 4.5 -i {S}/tela.mp4 -vf "fps=30,scale={PW}:-2" {T}/b_%04d.jpg')
BLUR_A = [(400, 590, 640, 650), (60, 1250, 470, 1300), (60, 1000, 520, 1045)]                       # "Virgilio N.", nome no balão
BLUR_B = [(250, 530, 960, 590), (180, 1135, 1000, 1190), (170, 1430, 1000, 1560), (120, 1805, 640, 2160)]   # vencedor, "fulano arrematou por", economia/%, histórico
def limpa(im, caixas, solido=None):
    for (x0, y0, x1, y1) in caixas:
        b = tuple(int(v * K) for v in (x0, y0, x1, y1)); r = im.crop(b).filter(ImageFilter.GaussianBlur(9)); im.paste(r, b)
    return im
def fundo(cy=900):
    y, x = np.mgrid[0:H, 0:W]; d = np.clip(np.hypot(x - W / 2, y - cy) / 1150, 0, 1)[..., None]
    b = Image.fromarray((np.array((70, 200, 120)) * (1 - d) + np.array((8, 70, 42)) * d).astype('uint8')).convert('RGBA'); r = Image.new('RGBA', (W, H)); dr = ImageDraw.Draw(r)
    for a in range(0, 360, 20):
        a0, a1 = math.radians(a), math.radians(a + 8); dr.polygon([(W / 2, cy), (W / 2 + 1800 * math.cos(a0), cy + 1800 * math.sin(a0)), (W / 2 + 1800 * math.cos(a1), cy + 1800 * math.sin(a1))], fill=(255, 255, 255, 24))
    b.alpha_composite(r); return b
def ouro(t, f):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 40, y1 - y0 + 40
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((20 - x0, 20 - y0), t, font=f, fill=255); a = np.zeros((h, w, 3))
    for c in range(3): a[..., c] = np.interp(np.linspace(0, 1, h), np.linspace(0, 1, len(OURO)), [k[c] for k in OURO])[:, None]
    out = Image.new('RGBA', (w + 16, h + 18), (0, 0, 0, 0))
    for i in range(14, 0, -2): out.paste(Image.new('RGBA', (w, h), VE + (255,)), (i, i + 2), m)
    out.paste(Image.fromarray(a.astype('uint8')).convert('RGBA'), (0, 0), m); return out
def cola(b, el, cx, cy, esc=1.0, ang=0, sh_=True):
    if esc <= 0.02: return
    el = el.resize((max(1, int(el.width * esc)), max(1, int(el.height * esc))), Image.BICUBIC)
    if ang: el = el.rotate(ang, Image.BICUBIC, expand=True)
    x, y = int(cx - el.width / 2), int(cy - el.height / 2)
    if sh_: s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 110), (x + 10, y + 18), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(16)))
    b.alpha_composite(el, (x, y))
def pil(d, cx, cy, t, f, fu, co, px=34):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .85, cx + w / 2 + px, cy + f.size * .85), f.size, fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def pop(x): x = max(0, min(1, x)); return 1 + .18 * math.sin(math.pi * x) if x < 1 else 1
def celular(tela):
    m = Image.new('L', tela.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, tela.width - 1, tela.height - 1), 50, fill=255)
    e = Image.new('RGBA', (tela.width + 28, tela.height + 28), (0, 0, 0, 0)); ImageDraw.Draw(e).rounded_rectangle((0, 0, e.width - 1, e.height - 1), 64, fill=(220, 232, 225)); e.paste(tela.convert('RGBA'), (14, 14), m); return e
gimg = Image.open(f'{FOT}/gta0.jpg').convert('RGBA'); gg = np.array(gimg.convert('L')); ys, xs = np.where(gg < 245); gimg = gimg.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
G = gimg.resize((480, int(gimg.height * 480 / gimg.width)), Image.LANCZOS)
BG = fundo(); n = 0
def salva(b):
    global n; b.convert('RGB').save(f'{T}/o_{n:04d}.jpg', quality=90); n += 1
# 1 · gancho (2.8s): GTA VI · na loja R$ 338 (riscado) · saiu por R$ 86,47
for i in range(int(2.8 * FPS)):
    t = i / FPS; b = BG.copy(); d = ImageDraw.Draw(b)
    d0 = ImageDraw.Draw(b); pil(d0, W / 2, 200, 'INACREDITÁVEL O LEILÃO DE ONTEM!', F('Black', 42), VERM, BR)
    cola(b, ouro('OLHA SÓ ESSE JOGO!', F('Black', 96)), W / 2, 350, ease(t / .3))
    cola(b, G, W / 2, 820, ease(t / .35) * (1 + .03 * t), -5)
    d = ImageDraw.Draw(b)
    if t > .6:
        a_ = ease((t - .6) / .25); w = d.textlength('NA LOJA: R$ 338', font=F('Black', 64)); d.text((W / 2, 1250), 'NA LOJA: R$ 338', font=F('Black', 64), fill=MENTA, anchor='mm')
        d.line((W / 2 - w / 2 - 10, 1255, W / 2 - w / 2 - 10 + (w + 20) * ease((t - .9) / .3), 1245), fill=VERM, width=10) if t > .9 else None
    if t > 1.3: cola(b, ouro('SAIU POR R$ 86,47', F('Black', 104)), W / 2, 1420, pop((t - 1.3) / .35) * ease((t - 1.3) / .2))
    salva(b)
# 2 · últimos segundos ao vivo (tela, nomes borrados)
fa = sorted(glob.glob(f'{T}/a_*.jpg'))
for i, f in enumerate(fa):
    t = i / FPS; b = BG.copy(); d = ImageDraw.Draw(b); pil(d, W / 2, 230, '● ÚLTIMOS SEGUNDOS, AO VIVO', F('Black', 44), VERM, BR)
    tela = limpa(Image.open(f).convert('RGB'), BLUR_A).crop((0, 0, PW, int(1500 * K * 1.02))); cola(b, celular(tela), W / 2, 330 + tela.height / 2 + 14)
    salva(b)
# 3 · ARREMATADO (tela, nomes borrados, % coberto)
fb = sorted(glob.glob(f'{T}/b_*.jpg'))
for i, f in enumerate(fb):
    t = i / FPS; b = BG.copy(); d = ImageDraw.Draw(b); pil(d, W / 2, 230, 'ARREMATADO!', F('Black', 56), NEON, VE)
    tela = limpa(Image.open(f).convert('RGB'), BLUR_B).crop((0, int(140 * K), PW, int(2260 * K))); cola(b, celular(tela), W / 2, 330 + tela.height / 2 + 14, 0.98)
    salva(b)
# 4 · números (3.6s)
for i in range(int(3.6 * FPS)):
    t = i / FPS; b = BG.copy(); d = ImageDraw.Draw(b)
    d.text((W / 2, 420), 'COMEÇOU EM', font=F('Black', 70), fill=BR, anchor='mm'); cola(b, ouro('R$ 1,97', F('Black', 150)), W / 2, 560, ease(t / .3))
    lances = int(33 * ease(t / 1.4)); d = ImageDraw.Draw(b)
    for k, (num, txt) in enumerate([(f'{lances}', 'lances'), ('7', 'pessoas disputando')]):
        if t > .3 + k * .3:
            c = Image.new('RGBA', (860, 170), (0, 0, 0, 0)); dc = ImageDraw.Draw(c); dc.rounded_rectangle((0, 0, 859, 169), 40, fill=BR); dc.text((60, 85), num, font=F('Black', 110), fill=VE, anchor='lm')
            dc.text((60 + dc.textlength(num, font=F('Black', 110)) + 30, 85), txt, font=F('Black', 52), fill=VM, anchor='lm'); cola(b, c, W / 2, 820 + k * 210, ease((t - .3 - k * .3) / .25))
    if t > 1.6: d = ImageDraw.Draw(b); pil(d, W / 2, 1320, 'e saiu por R$ 86,47, ao vivo', F('Black', 50), VE, NEON, 40)
    if t > 2.0: cola(b, ouro('ONDE VOCÊ ENCONTRA', F('Black', 84)), W / 2, 1500, ease((t - 2.0) / .25)); cola(b, ouro('UM PREÇO DESSE?', F('Black', 96)), W / 2, 1610, ease((t - 2.15) / .25))
    salva(b)
# 5 · final (2.6s)
for i in range(int(2.6 * FPS)):
    t = i / FPS; b = BG.copy(); d = ImageDraw.Draw(b)
    cola(b, ouro('O PRÓXIMO', F('Black', 120)), W / 2, 700, pop(t / .4) * ease(t / .2)); cola(b, ouro('PODE SER VOCÊ', F('Black', 104)), W / 2, 840, ease((t - .2) / .3))
    d = ImageDraw.Draw(b); pil(d, W / 2, 1010, 'segue o @leilaonozapoficial', F('Black', 48), BR, VE, 40)
    lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((280, 280)); b.alpha_composite(lg, (int(W / 2 - lg.width / 2), 1120))
    salva(b)
TT = n / FPS
VZ = '/home/user/leilonozap/public/sala/voz/leiloeiro-'; SF = f'{MK}/videos/leila-chegou-iphone/sfx'
FALAS = [('guerra-1', 0.15), ('dez-1', 3.6), ('dou-lhe-1', 7.2), ('dou-lhe-2', 8.6), ('dou-lhe-3', 10.0), ('vendido-2', 12.45), ('despedida-1', 18.95)]
ins = ''.join(f' -i {VZ}{a}.mp3' for a, _ in FALAS) + f' -i {SF}/martelo.mp3 -i {SF}/whoosh.mp3 -i {SF}/whoosh.mp3 -i {SF}/whoosh.mp3'
fc = ''.join(f'[{k + 1}:a]volume=1.6,adelay={int(t * 1000)}|{int(t * 1000)}[f{k}];' for k, (_, t) in enumerate(FALAS))
nf = len(FALAS); fc += f'[{nf + 1}:a]volume=1.2,adelay=12350|12350[mt];' + ''.join(f'[{nf + 2 + j}:a]volume=0.6,adelay={int(x * 1000)}|{int(x * 1000)}[w{j}];' for j, x in enumerate((2.7, 10.65, 15.15)))
fc += ''.join(f'[f{k}]' for k in range(nf)) + f'amix=inputs={nf}:normalize=0,asplit=2[voz][sc];'
fc += f'[0:a]atrim=0:{TT:.2f},asetpts=N/SR/TB,volume=0.5,afade=t=in:d=0.3,afade=t=out:st={TT - 0.8:.2f}:d=0.8[m];[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=10:release=350[md];'
fc += f'[voz][md][mt][w0][w1][w2]amix=inputs=6:normalize=0,alimiter=limit=0.95[a]'
sh(f'ffmpeg -nostdin -v error -y -ss 18 -i /home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3{ins} -filter_complex "{fc}" -map "[a]" -t {TT:.2f} -ar 48000 {T}/mix.wav')
sh(f'ffmpeg -nostdin -v error -y -framerate {FPS} -i {T}/o_%04d.jpg -i {T}/mix.wav -map 0:v -map 1:a -c:v libx264 -pix_fmt yuv420p -crf 19 -c:a aac -b:a 160k -t {TT:.2f} -movflags +faststart {OUT}/GTA-VI-saiu-por-86.mp4')
sh(f'ffmpeg -nostdin -v error -y -i {T}/o_{int(2.6 * FPS):04d}.jpg {OUT}/CAPA-gta-saiu-por.jpg')
print('ok', round(TT, 1))
