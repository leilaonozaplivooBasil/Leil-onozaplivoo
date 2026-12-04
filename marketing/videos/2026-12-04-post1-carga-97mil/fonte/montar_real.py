# v2 dos 2 posts (04/12), pelas instruções novas: refeito do zero, SÓ imagem real do nosso galpão, trechos de vídeo de ~3 s,
# pouquíssimo texto, sem faixa vermelha, sem caixa amarela, sem o fundo verde/rodapé dos vídeos anteriores.
# POST 1 = carga de R$ 97 mil (voz da Leila + Leila com boca sincronizada no trecho da conta).
# POST 2 = leilão de amanhã 15h (voz da Leila por cima das imagens reais + tela do site).
# Honestidade: as imagens são do nosso galpão (bastidores), não desta carga; isso vai escrito pequeno no canto.
import os, sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad'; CL = f'{S}/clipes'; MK = '/home/user/Leil-onozaplivoo/marketing'
V = f'{MK}/videos'; W, H, FPS = 1080, 1920, 30
AN = lambda t: ImageFont.truetype(f'{MK}/marca/fontes/anton-latin-400-normal.woff', t)
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
OURO, BR, NEON = (245, 196, 81), (255, 255, 255), (63, 208, 126)
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def quadros(nome, src=None):
    d = f'{S}/q_{nome}'; os.makedirs(d, exist_ok=True)
    if not os.listdir(d): subprocess.run(f'ffmpeg -v error -y -i {src or f"{CL}/{nome}.mp4"} -vf "fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -q:v 3 {d}/%05d.jpg', shell=True, check=True)
    return d, sorted(os.listdir(d))
CACHE = {}
def clip(nome, u, src=None, vel=1.0):
    if nome not in CACHE: CACHE[nome] = quadros(nome, src)
    d, fs = CACHE[nome]; i = min(len(fs) - 1, int(u * 30 * vel)); return Image.open(f'{d}/{fs[i]}').convert('RGBA')
def borra(im, box):
    im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(18)), box[:2])
def sombra_txt(b, t, f, cx, cy, cor=BR, a=1.0, esc=1.0):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 60, y1 - y0 + 60
    m = Image.new('L', (w, h)); ImageDraw.Draw(m).text((30 - x0, 30 - y0), t, font=f, fill=255)
    s = Image.new('RGBA', (w, h), (0, 0, 0, 0)); s.putalpha(m.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * .85 * a)))
    tx = Image.new('RGBA', (w, h), cor + (0,)); tx.putalpha(m.point(lambda v: int(v * a)))
    if esc != 1: s = s.resize((int(w * esc), int(h * esc))); tx = tx.resize((int(w * esc), int(h * esc)))
    b.alpha_composite(s, (int(cx - s.width / 2 + 4), int(cy - s.height / 2 + 8))); b.alpha_composite(tx, (int(cx - tx.width / 2), int(cy - tx.height / 2)))
def entra(b, t, f, cx, cy, u, cor=BR):
    if u <= 0: return
    e = ease(u / .25); sombra_txt(b, t, f, cx, cy + 40 * (1 - e), cor, e, 1.15 - .15 * e)
def escurece(b, a=.55):
    b.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * a))))
def nota(b, t='imagens reais do nosso galpão'):
    sombra_txt(b, t, F('Bold', 28), W / 2, 1830, (230, 230, 230))
def render(quadro, tot, audio, saida, lead=0.3, trilha_vol=0.22):
    tmp = f'{S}/v_real.mp4'
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for i in range(int(tot * FPS)): enc.stdin.write(quadro(i / FPS - lead).convert('RGB').tobytes())
    enc.stdin.close(); enc.wait()
    TR = '/home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3'
    fc = (f'[1:a]adelay={int(lead * 1000)}|{int(lead * 1000)},volume=1.5,asplit=2[voz][sc];[2:a]volume={trilha_vol},afade=t=in:d=0.3,afade=t=out:st={tot - 1.0:.2f}:d=1.0[m];'
          f'[m][sc]sidechaincompress=threshold=0.02:ratio=10:attack=12:release=400[md];[voz][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
    subprocess.run(f'ffmpeg -v error -y -i {tmp} -i {audio} -stream_loop -1 -i {TR} -filter_complex "{fc}" -map 0:v -map "[a]" -t {tot:.2f} -c:v copy -c:a aac -b:a 192k -movflags +faststart "{saida}"', shell=True, check=True)
    print('ok', saida, round(tot, 1))

# ---------------- POST 1: carga de R$ 97 mil ----------------
def p1(ta):
    if ta < 3.0:
        b = clip('descarga', ta); borra(b, (280, 1000, 520, 1140)); entra(b, '93', AN(300), W / 2, 330, ta - .15, OURO); entra(b, 'GUARDA-ROUPAS', AN(130), W / 2, 560, ta - .6)
    elif ta < 6.0: b = clip('paletes', ta - 3.0)
    elif ta < 9.0: b = clip('prateleiras', ta - 6.0); entra(b, '373 PEÇAS', AN(170), W / 2, 420, ta - 6.05, OURO)
    elif ta < 13.5: b = clip('caixas', ta - 9.0)
    elif ta < 20.4:
        b = clip('leila_p1', ta, f'{S}/cnpj/leila_p1.mp4'); g = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(g)
        for y in range(600): gd.line([(0, y), (W, y)], fill=(0, 0, 0, int(150 * (1 - y / 600))))
        b.alpha_composite(g); entra(b, 'R$ 97 MIL', AN(200), W / 2, 330, ta - 14.0, OURO)
        return b
    else:
        u = ta - 20.4; b = clip('paletes2', u * .6); escurece(b, .6)
        entra(b, 'WHATSAPP', AN(150), W / 2, 760, u - .1, OURO); entra(b, '(21) 97190-4261', AN(120), W / 2, 930, u - .4)
        return b
    nota(b); return b

# ---------------- POST 2: leilão de amanhã 15h ----------------
FOTO = Image.open(f'{S}/dois/foto/m57.jpg').convert('RGB'); _bx = (625, 408, 690, 452); FOTO.paste(FOTO.crop(_bx).filter(ImageFilter.GaussianBlur(10)), _bx[:2])
import json
G4 = json.load(open(f'{S}/cnpj/g4/meta.json'))
def p2(ta):
    if ta < 4.2:
        b = clip('paletes', ta * .76); entra(b, 'AMANHÃ, SÁBADO', AN(120), W / 2, 300, ta - .1); entra(b, '15H', AN(220), W / 2, 500, ta - .6, OURO)
        entra(b, '15 LOTES', AN(150), W / 2, 760, ta - 2.6)
    elif ta < 7.7:
        b = clip('paletes2', ta - 4.2); entra(b, 'LANCES A PARTIR DE', AN(90), W / 2, 330, ta - 4.25); entra(b, 'R$ 2.241', AN(200), W / 2, 500, ta - 4.6, OURO)
    elif ta < 11.4:  # foto real do palete de 22 produtos (Kärcher), aproximando devagar
        u = (ta - 7.7) / 3.7; k = 1 + .35 * ease(u); fw, fh = FOTO.width / k, FOTO.height / k; cx, cy = 360 + 0 * u, 470
        x0 = min(max(0, cx - fw / 2), FOTO.width - fw); y0 = min(max(0, cy - fh / 2), FOTO.height - fh)
        p = FOTO.crop((int(x0), int(y0), int(x0 + fw), int(y0 + fh))).resize((W, int(W * fh / fw)), Image.LANCZOS)
        b = Image.new('RGBA', (W, H)); b.paste(p.resize((int(p.width * H / p.height), H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30)).crop((0, 0, W, H)), (0, 0)); b.paste(p, (0, (H - p.height) // 2))
        nota(b, 'foto real do lote'); return b
    elif ta < 14.8:  # a tela do site, cheia (sem moldura de celular)
        k = (ta - 11.4) / 3.4; i = int(round(37 + 33 * k)); im = Image.open(f'{S}/cnpj/g4/{G4[i]["f"]}').convert('RGB')
        im = im.resize((W, int(im.height * W / im.width)), Image.LANCZOS).crop((0, 0, W, H)); return im.convert('RGBA')
    elif ta < 17.6: b = clip('embala', ta - 14.8)
    else:
        u = ta - 17.6; b = clip('embala', 2.8 + u * .3); escurece(b, .62)
        entra(b, 'WHATSAPP', AN(140), W / 2, 700, u - .05, OURO); entra(b, '(21) 97190-4261', AN(110), W / 2, 860, u - .3); entra(b, 'LEILÃO SÁBADO', AN(130), W / 2, 1060, u - .6, NEON)
        return b
    nota(b); return b

if __name__ == '__main__':
    qual = sys.argv[1] if len(sys.argv) > 1 else 'ambos'
    if qual in ('1', 'ambos'): render(p1, 0.3 + 23.9 + 2.6, f'{S}/cnpj/leila_p1.mp4', f'{V}/2026-12-04-post1-carga-97mil/VIDEO-post1-carga-97mil.mp4')
    if qual in ('2', 'ambos'): render(p2, 0.3 + 17.6 + 3.4, f'{S}/cnpj/voz_p2.mp3', f'{V}/2026-12-04-post2-leilao-sabado/VIDEO-post2-leilao-sabado-15h.mp4')
