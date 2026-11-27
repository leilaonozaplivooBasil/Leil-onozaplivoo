# Vídeo de aquecimento (~16s) do leilão do iPhone 18 Pro Max (sáb 28/11, 20h): ponteiro sobe até R$ 7.750 (o último),
# volta pro começo (R$ 197). Voz do Leiloeiro (a mesma da sala do site), trilha do último minuto, whoosh e martelo.
import os, math, subprocess, glob
from PIL import Image, ImageDraw
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ)
src = open(f'{AQ}/artes.py').read().split('\n# 1 · gancho')[0]; g = {'__file__': f'{AQ}/artes.py', '__name__': 'y'}; exec(compile(src, 'artes', 'exec'), g)
globals().update({k: v for k, v in g.items() if not k.startswith('__') and k not in ('OUT', 'AQ')})
H = 1920; [setattr(__import__('builtins'), 'x', 0)]
for fn in ('fundo', 'cola', 'gauge'): g[fn].__globals__['H'] = 1920
T = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/ip18/fr'; os.makedirs(T, exist_ok=True); [os.remove(f) for f in glob.glob(f'{T}/*')]
FPS = 30; n = 0
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def pop(x): x = max(0, min(1, x)); return 1 + .18 * math.sin(math.pi * x) if x < 1 else 1
def real(v): return f'{v:,.0f}'.replace(',', '.')
BG = fundo(900); IP = iphone(330); IPs = iphone(230)
def esc(im, s): return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BICUBIC)
def salva(b):
    global n; b.convert('RGB').save(f'{T}/o_{n:04d}.jpg', quality=90); n += 1
for i in range(int(16.0 * FPS)):
    t = i / FPS; b = BG.copy(); d = ImageDraw.Draw(b)
    if t < 3.0:   # abertura
        pil(d, W / 2, 330, '● LEILÃO DE iPHONE · AMANHÃ, 20H', F('Black', 40), VERM, BR)
        cola(b, esc(ouro('ATENÇÃO!', F('Black', 150)), pop(t / .4) * ease(t / .2) + 1e-3), W / 2, 520, sh=False)
        cola(b, esc(IP, ease((t - .3) / .4) + 1e-3), W / 2, 1050, -6 + 4 * math.sin(t * 3), sh=False)
        if t > 1.2: cola(b, esc(ouro('iPHONE 18 PRO MAX', F('Black', 86)), ease((t - 1.2) / .3) + 1e-3), W / 2, 1530, sh=False)
    elif t < 9.5:  # o último foi até R$ 7.750
        u = t - 3.0; fr = .9 * ease(max(0, u - .6) / 4.2); val = 197 + (7750 - 197) * (fr / .9)
        d.text((W / 2, 360), 'O ÚLTIMO iPHONE 18', font=F('Black', 84), fill=BR, anchor='mm'); d.text((W / 2, 460), 'FOI ATÉ ONDE?', font=F('Black', 96), fill=NEON, anchor='mm')
        gauge(b, W / 2, 1000, 380, fr, [(0, 'R$ 197')]); cola(b, IPs, W / 2, 1150, -6, sh=False)
        d = ImageDraw.Draw(b); fv = F('Black', 150); s_ = f'R$ {real(val)}'
        cola(b, esc(ouro(s_, fv), pop((u - 5.0) / .4) if u > 5.0 else 1), W / 2, 1450, sh=False)
        if u > 5.1: d = ImageDraw.Draw(b); pil(d, W / 2, 1620, '62 lances · 6 pessoas · ao vivo', F('Black', 40), BR, VE, 34)
    elif t < 13.0:  # volta pro começo
        u = t - 9.5; fr = .9 * (1 - ease(u / .9))
        d.text((W / 2, 360), 'AMANHÃ, O PONTEIRO', font=F('Black', 84), fill=BR, anchor='mm'); d.text((W / 2, 460), 'VOLTA PRO COMEÇO', font=F('Black', 84), fill=NEON, anchor='mm')
        gauge(b, W / 2, 1000, 380, fr, [(0, 'R$ 197')]); cola(b, IPs, W / 2, 1150, -6, sh=False)
        if u > .9: cola(b, esc(ouro('R$ 197', F('Black', 170)), pop((u - .9) / .4)), W / 2, 1450, sh=False); d = ImageDraw.Draw(b); pil(d, W / 2, 1620, 'lance inicial', F('Black', 44), BR, VE, 34)
    else:          # chamada
        u = t - 13.0
        cola(b, esc(ouro('VOCÊ SEGURA', F('Black', 110)), ease(u / .25) + 1e-3), W / 2, 560, sh=False); cola(b, esc(ouro('O PONTEIRO?', F('Black', 110)), ease((u - .15) / .25) + 1e-3), W / 2, 690, sh=False)
        cola(b, IP, W / 2, 1060, -6, sh=False); d = ImageDraw.Draw(b)
        d.rounded_rectangle((110, 1360, W - 110, 1560), 40, fill=BR); d.text((W / 2, 1420), 'AMANHÃ · SÁBADO', font=F('Black', 50), fill=VM, anchor='mm'); d.text((W / 2, 1500), '20H · AO VIVO', font=F('Black', 76), fill=VE, anchor='mm')
        lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((220, 220)); b.alpha_composite(lg, ((W - lg.width) // 2, 1610))
    salva(b)
TT = n / FPS; VZ = '/home/user/leilonozap/public/sala/voz/leiloeiro-'; SF = f'{MK}/videos/leila-chegou-iphone/sfx'
FALAS = [('abertura-1', 0.1), ('lance-grande-3', 5.6), ('abertura-2', 10.2), ('trinta-1', 13.3)]
ins = ''.join(f' -i {VZ}{a}.mp3' for a, _ in FALAS) + f' -i {SF}/whoosh.mp3 -i {SF}/whoosh.mp3 -i {SF}/whoosh.mp3 -i {SF}/martelo.mp3'
fc = ''.join(f'[{k + 1}:a]volume=1.6,adelay={int(t * 1000)}|{int(t * 1000)}[f{k}];' for k, (_, t) in enumerate(FALAS)); nf = len(FALAS)
fc += ''.join(f'[{nf + 1 + j}:a]volume=0.6,adelay={int(x * 1000)}|{int(x * 1000)}[w{j}];' for j, x in enumerate((2.85, 9.35, 12.85))) + f'[{nf + 4}:a]volume=1.0,adelay=8000|8000[mt];'
fc += ''.join(f'[f{k}]' for k in range(nf)) + f'amix=inputs={nf}:normalize=0,asplit=2[voz][sc];'
fc += f'[0:a]atrim=0:{TT:.2f},asetpts=N/SR/TB,volume=0.5,afade=t=in:d=0.3,afade=t=out:st={TT - 0.8:.2f}:d=0.8[m];[m][sc]sidechaincompress=threshold=0.02:ratio=8:attack=10:release=350[md];[voz][md][w0][w1][w2][mt]amix=inputs=6:normalize=0,alimiter=limit=0.95[a]'
subprocess.run(f'ffmpeg -nostdin -v error -y -ss 30 -i /home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3{ins} -filter_complex "{fc}" -map "[a]" -t {TT:.2f} -ar 48000 {T}/mix.wav', shell=True, check=True)
subprocess.run(f'ffmpeg -nostdin -v error -y -framerate {FPS} -i {T}/o_%04d.jpg -i {T}/mix.wav -map 0:v -map 1:a -c:v libx264 -pix_fmt yuv420p -crf 19 -c:a aac -b:a 160k -t {TT:.2f} -movflags +faststart {OUT}/VIDEO-iphone18-ate-onde-vai-o-ponteiro.mp4', shell=True, check=True)
subprocess.run(f'ffmpeg -nostdin -v error -y -i {T}/o_0075.jpg {OUT}/CAPA-video-iphone18.jpg', shell=True, check=True)
print('ok', TT)
