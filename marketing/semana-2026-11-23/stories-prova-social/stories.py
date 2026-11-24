# 3 stories de prova social puxando pro leilão do GTA VI (quarta 25/11 20h). Valores e números reais do sistema (24/11).
# 1 = vídeo curto: os arremates reais passando + "o próximo é o GTA VI". 2 = vitrine estilo Mercado Livre. 3 = números + chamada.
import os, subprocess, numpy as np
from PIL import Image, ImageDraw
AQ = os.path.dirname(os.path.abspath(__file__)); MK = '/home/user/Leil-onozaplivoo/marketing'
V3 = f'{MK}/semana-2026-11-23/carrossel-campanha-quarta/fonte/carrossel_v3.py'
g = {'__file__': V3, '__name__': 's'}; exec(compile(open(V3).read().split('\n# 1 · CAPA\n')[0], 'v3', 'exec'), g)
W, H = 1080, 1920
for fn in ('fundo', 'cola', 'brilhos', 'neon'): g[fn].__globals__['W'] = W; g[fn].__globals__['H'] = H
VIT = f'{MK}/semana-2026-11-16/arrematados/fonte/vitrine_arrematados.py'
v = {'__file__': VIT, '__name__': 'vit'}; exec(compile(open(VIT).read().split("destaque('STORY-1")[0], 'vit', 'exec'), v)
F, VE, BR, NEON, MENTA = g['F'], g['VE'], g['BR'], g['NEON'], g['MENTA']; card = v['card']; pil = g['pil']
TMP = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/frames'; os.makedirs(TMP, exist_ok=True)

# ---------- 2 · VITRINE estilo ML
b = g['fundo']((540, 700), 8); d = ImageDraw.Draw(b)
pil(d, W / 2, 230, 'VALORES REAIS · DIRETO DO SISTEMA', F('Black', 34), VE, NEON, 30)
d.text((W / 2, 330), 'JÁ FORAM ARREMATADOS', font=F('Black', 70), fill=BR, anchor='mm')
for i, k in enumerate(['pcx', 'iphone18', 'macbook', 'ps5']):
    g['cola'](b, card(k, 465, 520), 300 + (i % 2) * 485, 680 + (i // 2) * 550, (-2, 2, 2, -2)[i])
d = ImageDraw.Draw(b)
d.rounded_rectangle((90, 1500, W - 90, 1690), 40, fill=BR)
d.text((W / 2, 1555), 'O PRÓXIMO É O GTA VI', font=F('Black', 56), fill=VE, anchor='mm')
d.text((W / 2, 1635), 'amanhã, 20h · lance inicial R$ 1,97', font=F('Bold', 40), fill=(27, 122, 72), anchor='mm')
g['brilhos'](b, [(980, 220, 30), (1010, 1460, 24)])
b.convert('RGB').save(f'{AQ}/STORY-2-vitrine-arrematados.jpg', quality=94)

# ---------- 3 · NÚMEROS + CHAMADA
b = g['fundo']((780, 600), 9); g['neon'](b, g['ticket_neon'](-40, 240, 330, 200, 'R$', F('Black', 110))); d = ImageDraw.Draw(b)
d.text((W / 2, 520), 'NÃO É SÓ VOCÊ', font=F('Black', 96), fill=BR, anchor='mm')
d.text((W / 2, 615), 'que tá de olho', font=F('Black', 64), fill=VE, anchor='mm')
nums = [('+1.600', 'pessoas cadastradas'), ('+1.800', 'lances dados'), ('116', 'lances numa moto só')]
for i, (n, t) in enumerate(nums):
    y = 720 + i * 200; c = Image.new('RGBA', (900, 170), (0, 0, 0, 0)); dc = ImageDraw.Draw(c); dc.rounded_rectangle((0, 0, 899, 169), 40, fill=BR)
    dc.text((40, 85), n, font=F('Black', 96), fill=VE, anchor='lm'); w = dc.textlength(n, font=F('Black', 96)); dc.text((70 + w, 85), t, font=F('Bold', 40), fill=(27, 122, 72), anchor='lm')
    g['cola'](b, c, W / 2, y + 85, (-1.5, 1.5, -1)[i])
d = ImageDraw.Draw(b)
d.text((W / 2, 1380), 'amanhã, 20h, é a vez do', font=F('Black', 50), fill=BR, anchor='mm')
d.text((W / 2, 1460), 'GTA VI', font=F('Black', 120), fill=NEON, anchor='mm')
pil(d, W / 2, 1580, 'lance inicial R$ 1,97 · novo ganha R$ 10', F('Black', 36), BR, VE, 34)
g['brilhos'](b, [(980, 330, 34), (90, 1350, 24)])
b.convert('RGB').save(f'{AQ}/STORY-3-numeros-amanha.jpg', quality=94)

# ---------- 1 · VÍDEO ~9s: arremates passando (0,9s cada) → "o próximo é o GTA VI"
base = g['fundo']((540, 760), 10); bd = ImageDraw.Draw(base)
pil(bd, W / 2, 260, 'QUANTO SAIU NO LEILÃO', F('Black', 46), VE, NEON, 34)
seq = ['iphone17', 'ps5', 'macbook', 'iphone18', 'pcx']; FPS = 30; DUR = 22; n = 0
cards = {k: card(k, 900, 900) for k in seq}
fim = g['fundo']((540, 800), 11); g['neon'](fim, g['ticket_neon'](-40, 240, 330, 200, 'R$', F('Black', 110))); df = ImageDraw.Draw(fim)
df.text((W / 2, 520), 'E O PRÓXIMO É...', font=F('Black', 76), fill=BR, anchor='mm')
g['cola'](fim, g['gta'](440), W / 2, 960, -4)
df = ImageDraw.Draw(fim); df.text((W / 2, 1370), 'GTA VI', font=F('Black', 150), fill=VE, anchor='mm')
pil(df, W / 2, 1520, 'AMANHÃ · 20H · R$ 1,97', F('Black', 52), BR, VE, 40)
df.text((W / 2, 1640), 'responde GTA que eu te mando o link', font=F('Black', 38), fill=BR, anchor='mm')
g['brilhos'](fim, [(980, 360, 34), (110, 1250, 26), (990, 1180, 22)])
def salva(im):
    global n; im.convert('RGB').save(f'{TMP}/f{n:04d}.jpg', quality=90); n += 1
for k in seq:
    for t in range(DUR):
        fr = base.copy(); s = 0.86 + 0.14 * min(1, t / 6) ** .5; c = cards[k].resize((int(900 * s), int(900 * s)), Image.LANCZOS)
        if t < 4: c.putalpha(Image.fromarray((np.array(c.split()[3]) * (t + 1) / 4).astype('uint8')))
        g['cola'](fr, c, W / 2, 960, (-2, 2)[seq.index(k) % 2]); salva(fr)
for t in range(int(FPS * 3.6)):
    fr = fim.copy()
    if t < 6: fr = Image.blend(base.convert('RGB'), fim.convert('RGB'), (t + 1) / 6).convert('RGBA')
    salva(fr)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{TMP}/f%04d.jpg', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
                '-shortest', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-c:a', 'aac', f'{AQ}/STORY-1-video-arremates-gta.mp4'], check=True)
print('ok', n / FPS, 's')
