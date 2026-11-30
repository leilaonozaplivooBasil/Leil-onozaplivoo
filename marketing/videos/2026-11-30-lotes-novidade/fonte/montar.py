# Reels "NOVIDADE: LOTES" (30/11): tela real do Painel do Arrematante (gravada no leilaonozap.net, sem login) + narração do leiloeiro.
# Fora do vídeo de propósito: "61% mais barato" e "Se você revender +R$ ... de lucro" (promessa de lucro) e a parte de indicação/comissão.
import os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SP = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad'; FR = f'{SP}/painel2'; T = f'{SP}/lotesvid'; os.makedirs(f'{T}/q', exist_ok=True)
MK = '/home/user/Leil-onozaplivoo/marketing'; OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AN = lambda t: ImageFont.truetype(f'{MK}/marca/fontes/anton-latin-400-normal.woff', t)
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H, FPS = 1080, 1920, 30; VE, VM, MENTA, BR, NEON, OURO, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (245, 196, 81), (226, 52, 52)
NAR = f'{T}/narracao.mp3'; DUR_NAR = 42.68
# ABERTURA (pedido da Natália 30/11): escassez + urgência, voz do leiloeiro acelerada 1,12x
VEL = 1.12; INTRO = 20.85 / VEL; I0 = 0.4; LEAD = I0 + INTRO + 0.3; TOT = LEAD + DUR_NAR + 2.2
subprocess.run(f'ffmpeg -v error -y -i {T}/abertura.mp3 -af atempo={VEL} -ar 44100 -ac 2 {T}/ab.wav && ffmpeg -v error -y -i {NAR} -ar 44100 -ac 2 {T}/nar.wav && ffmpeg -v error -y -i {T}/ab.wav -f lavfi -t 0.3 -i anullsrc=r=44100:cl=stereo -i {T}/nar.wav -filter_complex "[0:a][1:a][2:a]concat=n=3:v=0:a=1[a]" -map "[a]" {T}/voz_total.wav', shell=True, check=True)
LEG_I = [(0.0, 1.88, '*Atenção, atenção!*'), (2.02, 5.76, 'Só os *100 primeiros* que entrarem'), (5.96, 8.44, 'vão ter *acesso pra sempre!*'),
         (8.54, 12.16, 'Aberto *por pouco tempo* pra todo mundo'), (12.2, 15.04, 'e já tem *um monte de lote fechando*'), (15.1, 19.6, '*+400 lotes* fechando *amanhã de manhã!*'), (19.76, 20.85, '*CORRE!*')]
def q(i): return Image.open(f'{FR}/f{int(i):04d}.jpg').convert('RGB')
SALDO = Image.open(f'{SP}/../images/8.webp' if os.path.exists(f'{SP}/../images/8.webp') else '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/images/8.webp').convert('RGB')
SLOTE = SALDO.crop((1008, 508, 1876, 1036)); SLEI = SALDO.crop((124, 508, 992, 720))   # cartões de saldo (R$ 0,00, sem nome de cliente)
VALE = q(245).crop((24, 320, 1056, 830)); AVISO = q(69).crop((24, 380, 1056, 710))
LEIL = Image.open(f'{MK}/marca/leiloeiro-martelo-sem-fundo.png').convert('RGBA'); LEIL.thumbnail((300, 340))
LOGO = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); LOGO.thumbnail((250, 96))
BG = None
def fundo():
    y, x = np.mgrid[0:H, 0:W]; d = np.clip(np.hypot(x - W / 2, y - 900) / 1400, 0, 1)[..., None]
    return Image.fromarray((np.array((30, 110, 68)) * (1 - d) + np.array((5, 32, 20)) * d).astype('uint8')).convert('RGBA')
BG = fundo()
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
# (início, fim, título do topo, tipo, parâmetros) — tempos no áudio da narração
SEG = [(0.0, 2.75, ('NOVIDADE NO', 'LEILÃO NO ZAP!'), 'tela', (0, 8)),
       (2.75, 12.25, ('ARREMATE', 'LOTES INTEIROS'), 'tela', (118, 196)),
       (12.25, 15.55, ('É FÁCIL:', 'ENTRA NO LUCRE'), 'tela', (8, 30)),
       (15.55, 17.4, ('CONFERE', 'CADA ITEM'), 'tela', (196, 226)),
       (17.4, 19.42, ('PREÇO DE', 'MERCADO'), 'card', 'vale'),
       (19.42, 23.85, ('DÁ O SEU', 'LANCE!'), 'tela', (306, 344)),
       (23.85, 34.1, ('SEU SALDO', 'NÃO FICA PRESO'), 'saldo', None),
       (34.1, 40.0, ('LOTES B E C:', 'TROCA E DEVOLUÇÃO'), 'card', 'aviso'),
       (40.0, DUR_NAR + 2.2, ('VEM', 'CONFERIR!'), 'fim', None)]
LEG = [(0.0, 2.64, 'Eeeii! Tem novidade no Leilão no Zap!'), (2.77, 5.68, 'Agora você arremata *lotes inteiros*'), (5.84, 10.48, 'TV, geladeira, fogão, pneu, móveis…'),
       (10.53, 12.2, 'de *grandes varejistas*'), (12.3, 15.52, 'É fácil: entra no *Lucre*, escolhe o lote'), (15.58, 19.36, 'confere os itens e o *preço de mercado*'),
       (19.44, 21.44, 'dá o seu lance! *Arrematou?*'), (21.6, 23.76, 'A gente *entrega na sua casa*'), (23.92, 27.84, 'O seu saldo *não fica preso!*'),
       (27.96, 31.36, 'O que não está em lance, *você saca*'), (31.41, 34.0, 'ou *passa pros leilões* de produtos'), (34.16, 38.24, 'Lotes B e C: *troca e devolução*'),
       (38.3, DUR_NAR, 'confere a lista antes do lance. *Vem conferir!*')]
def rich(d, cx, y, txt, f):
    partes = txt.split('*'); w = sum(d.textlength(p, font=f) for p in partes); x = cx - w / 2
    for i, p in enumerate(partes): d.text((x, y), p, font=f, fill=NEON if i % 2 else BR, anchor='lm'); x += d.textlength(p, font=f)
def celular(img, cx, cy, larg):
    k = larg / img.width; im = img.resize((larg, int(img.height * k)), Image.LANCZOS)
    hh = min(im.height, 1300); im = im.crop((0, 0, larg, hh))
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 40, fill=255)
    cel = Image.new('RGBA', (larg + 28, hh + 28), (0, 0, 0, 0)); ImageDraw.Draw(cel).rounded_rectangle((0, 0, larg + 27, hh + 27), 54, fill=(14, 22, 18))
    cel.paste(im, (14, 14), m); return cel
def cola(b, el, cx, cy, sh=True):
    x, y = int(cx - el.width / 2), int(cy - el.height / 2)
    if sh: s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 150), (x + 14, y + 24), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(24)))
    b.alpha_composite(el, (x, y))
def topo(b, l1, l2, u):
    d = ImageDraw.Draw(b); a = ease(u / .25)
    f1, f2 = AN(84), AN(112); y = 150 - 30 * (1 - a)
    d.text((W / 2 + 3, y + 5), l1, font=f1, fill=(0, 0, 0), anchor='mm'); d.text((W / 2, y), l1, font=f1, fill=BR, anchor='mm')
    d.text((W / 2 + 4, y + 112), l2, font=f2, fill=(60, 36, 8), anchor='mm'); d.text((W / 2, y + 106), l2, font=f2, fill=OURO, anchor='mm')
def legenda(b, t):
    for a, z, tx in LEG:
        if a <= t < z:
            d = ImageDraw.Draw(b); f = F('Black', 50); w = d.textlength(tx.replace('*', ''), font=f) + 70
            d.rounded_rectangle((W / 2 - w / 2, 1745, W / 2 + w / 2, 1845), 30, fill=VE + (235,), outline=NEON, width=4); rich(d, W / 2, 1795, tx, f); return
def destaque(b, box, u):
    if u <= 0: return
    d = ImageDraw.Draw(b); x0, y0, x1, y1 = box; e = ease(u / .3)
    d.rounded_rectangle((x0 - 8 * e, y0 - 8 * e, x1 + 8 * e, y1 + 8 * e), 22, outline=NEON + (int(255 * e),), width=8)
LOTES_BG = [q(i) for i in (150, 175, 186, 200)]
def abertura(t):
    b = BG.copy(); ti = (t - I0) * VEL   # tempo no áudio original da abertura
    d = ImageDraw.Draw(b)
    if ti < 1.95:
        e = ease(ti / .3); f = AN(int(150 + 20 * e)); d.text((W / 2 + 5, 600 + 8), 'ATENÇÃO,', font=f, fill=(0, 0, 0), anchor='mm'); d.text((W / 2, 600), 'ATENÇÃO,', font=f, fill=VERM, anchor='mm')
        d.text((W / 2 + 5, 790 + 8), 'ATENÇÃO!', font=f, fill=(0, 0, 0), anchor='mm'); d.text((W / 2, 790), 'ATENÇÃO!', font=f, fill=BR, anchor='mm')
        big = LEIL.resize((LEIL.width * 2, LEIL.height * 2)); b.alpha_composite(big, (W // 2 - big.width // 2, 980))
    elif ti < 8.5:
        u = ti - 1.95; d.text((W / 2, 330), 'SÓ OS', font=AN(110), fill=BR, anchor='mm')
        n = min(100, int(100 * ease(u / 1.2))) if u < 1.2 else 100
        d.text((W / 2 + 8, 640 + 10), str(n), font=AN(420), fill=(60, 36, 8), anchor='mm'); d.text((W / 2, 640), str(n), font=AN(420), fill=OURO, anchor='mm')
        d.text((W / 2, 920), 'PRIMEIROS', font=AN(130), fill=BR, anchor='mm')
        if ti > 5.9:
            e = ease((ti - 5.9) / .3); d.rounded_rectangle((120, 1060 + 30 * (1 - e), W - 120, 1220 + 30 * (1 - e)), 80, fill=NEON); d.text((W / 2, 1140 + 30 * (1 - e)), 'ACESSO PRA SEMPRE', font=AN(92), fill=VE, anchor='mm')
    elif ti < 12.2:
        u = ti - 8.5; e = ease(u / .3)
        d.rounded_rectangle((90, 560, W - 90, 1060), 60, fill=VERM)
        d.text((W / 2, 700), 'ABERTO', font=AN(170), fill=BR, anchor='mm'); d.text((W / 2, 900), 'POR POUCO TEMPO', font=AN(110), fill=BR, anchor='mm')
        d.text((W / 2, 1180), 'pra todo mundo', font=F('Black', 70), fill=MENTA, anchor='mm')
    else:
        u = ti - 12.2; fot = LOTES_BG[int(u / 2.2) % len(LOTES_BG)]
        cola(b, celular(fot, 0, 0, 640), W / 2, 1120)
        d = ImageDraw.Draw(b); d.text((W / 2 + 6, 330 + 8), '+400 LOTES', font=AN(170), fill=(60, 36, 8), anchor='mm'); d.text((W / 2, 330), '+400 LOTES', font=AN(170), fill=OURO, anchor='mm')
        d.rounded_rectangle((110, 450, W - 110, 590), 70, fill=VERM); d.text((W / 2, 520), 'FECHAM AMANHÃ ÀS 9H', font=AN(84), fill=BR, anchor='mm')
    for a, z, tx in LEG_I:
        if a <= ti < z:
            d = ImageDraw.Draw(b); f = F('Black', 50); w = d.textlength(tx.replace('*', ''), font=f) + 70
            d.rounded_rectangle((W / 2 - w / 2, 1745, W / 2 + w / 2, 1845), 30, fill=VE + (235,), outline=NEON, width=4); rich(d, W / 2, 1795, tx, f)
    if 1.95 <= ti: lx = 150 + 8 * np.sin(t * 3); b.alpha_composite(LEIL, (int(lx - LEIL.width / 2) - 40, H - LEIL.height - 150))
    return b
def quadro(t):
    if t < LEAD - 0.3: return abertura(t)
    b = BG.copy(); ta = t - LEAD
    seg = next((s for s in SEG if s[0] <= ta < s[1]), SEG[0] if ta < 0 else SEG[-1]); a, z, tit, tipo, par = seg; u = max(0, ta - a); dur = z - a; k = u / dur
    if tipo == 'tela':
        i0, i1 = par; im = q(min(i1, i0 + (i1 - i0) * k)); cola(b, celular(im, 0, 0, 760), W / 2, 1000)
    elif tipo == 'card':
        img = VALE if par == 'vale' else AVISO; z_ = 1 + 0.06 * k; im = img.resize((int(980 * z_), int(img.height * 980 / img.width * z_)), Image.LANCZOS)
        mk = Image.new('L', im.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 30, fill=255); c = Image.new('RGBA', im.size); c.paste(im, (0, 0), mk)
        cola(b, c, W / 2, 980); x0 = W / 2 - im.width / 2; y0 = 980 - im.height / 2; destaque(b, (x0, y0, x0 + im.width, y0 + im.height), u - .2)
    elif tipo == 'saldo':
        def cartao(img, larg):
            im = img.resize((larg, int(img.height * larg / img.width)), Image.LANCZOS); mk = Image.new('L', im.size, 0)
            ImageDraw.Draw(mk).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 26, fill=255); c = Image.new('RGBA', im.size); c.paste(im, (0, 0), mk); return c
        larg = 1000; s_ = larg / SLOTE.width; c1 = cartao(SLOTE, larg); y1 = 620; x0 = (W - larg) / 2
        cola(b, c1, W / 2, y1 + c1.height / 2)
        R = lambda X0, Y0, X1, Y1: (x0 + (X0 - 1008) * s_, y1 + (Y0 - 508) * s_, x0 + (X1 - 1008) * s_, y1 + (Y1 - 508) * s_)
        destaque(b, R(1448, 856, 1850, 928), ta - 29.8)                  # Sacar
        destaque(b, R(1034, 938, 1438, 1008), ta - 31.6)                 # Passar para os leilões
        if ta > 31.4:
            e = ease((ta - 31.4) / .4); c2 = cartao(SLEI, 860); y2 = y1 + c1.height + 40 + 60 * (1 - e)
            c2.putalpha(c2.getchannel('A').point(lambda v: int(v * e))); cola(b, c2, W / 2, y2 + c2.height / 2)
    else:
        d = ImageDraw.Draw(b); b.alpha_composite(LOGO.resize((LOGO.width * 2, LOGO.height * 2)), (W // 2 - LOGO.width, 560)); d = ImageDraw.Draw(b)
        d.text((W / 2, 860), 'Lucre  ›  Lotes', font=AN(96), fill=BR, anchor='mm')
        d.rounded_rectangle((170, 960, W - 170, 1080), 60, fill=NEON); d.text((W / 2, 1022), 'ARREMATE NO SITE', font=AN(64), fill=VE, anchor='mm')
        d.text((W / 2, 1160), 'leilaonozap.net', font=F('Black', 56), fill=MENTA, anchor='mm')
    topo(b, tit[0], tit[1], u)
    if tipo != 'fim': legenda(b, ta)
    else: legenda(b, ta)
    if tipo != 'saldo': lx = 150 + 8 * np.sin(t * 3); b.alpha_composite(LEIL, (int(lx - LEIL.width / 2) - 40, H - LEIL.height - 150))
    return b
n = int(TOT * FPS)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', f'{T}/v.mp4'], stdin=subprocess.PIPE)
for i in range(n): enc.stdin.write(quadro(i / FPS).convert('RGB').tobytes())
enc.stdin.close(); enc.wait()
TR = '/home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3'
fc = (f'[1:a]adelay={int(I0 * 1000)}|{int(I0 * 1000)},volume=1.5,asplit=2[voz][sc];[2:a]volume=0.4,afade=t=in:d=0.5,afade=t=out:st={TOT - 1.5:.2f}:d=1.5[m];'
      f'[m][sc]sidechaincompress=threshold=0.02:ratio=10:attack=12:release=400[md];[voz][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
subprocess.run(f'ffmpeg -v error -y -i {T}/v.mp4 -i {T}/voz_total.wav -stream_loop -1 -i {TR} -filter_complex "{fc}" -map 0:v -map "[a]" -t {TOT:.2f} -c:v copy -c:a aac -b:a 192k -movflags +faststart "{OUT}/NOVIDADE-LOTES-painel-do-arrematante-v2-100-primeiros.mp4"', shell=True, check=True)
quadro(I0 + 4.5).convert('RGB').save(f'{OUT}/CAPA-novidade-lotes-v2.jpg', quality=93)
print('ok', round(TOT, 1))
