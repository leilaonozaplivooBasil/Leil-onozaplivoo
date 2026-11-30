# v3 (30/11): abertura de escassez/urgência NO MESMO VISUAL do vídeo (título Anton branco/dourado + celular com a tela + legenda + leiloeiro),
# ponte "E você quer saber quais os benefícios do Painel do Arrematante? Então se liga!" e a explicação (narração original a partir de "Agora você arremata…").
import os
AQ = os.path.dirname(os.path.abspath(__file__))
src = open(f'{AQ}/montar_v1.py').read().split('def quadro(t):')[0]; exec(src)
VEL = 1.12; INTRO = 20.85 / VEL; I0 = 0.4; P0 = I0 + INTRO + 0.25; PONTE = 5.95; CUT = 2.77; L = P0 + PONTE + 0.25
TOT = L + (DUR_NAR - CUT) + 2.2
subprocess.run(f'ffmpeg -v error -y -i {T}/abertura.mp3 -af atempo={VEL} -ar 44100 -ac 2 {T}/ab.wav && ffmpeg -v error -y -t {PONTE} -i {T}/ponte.mp3 -ar 44100 -ac 2 {T}/po.wav && '
               f'ffmpeg -v error -y -ss {CUT} -i {NAR} -ar 44100 -ac 2 {T}/nar2.wav && ffmpeg -v error -y -i {T}/ab.wav -f lavfi -t 0.25 -i anullsrc=r=44100:cl=stereo -i {T}/po.wav -f lavfi -t 0.25 -i anullsrc=r=44100:cl=stereo -i {T}/nar2.wav '
               f'-filter_complex "[0:a][1:a][2:a][3:a][4:a]concat=n=5:v=0:a=1[a]" -map "[a]" {T}/voz_v3.wav', shell=True, check=True)
# trechos em tempo de SAÍDA: (início, fim, título, tipo, parâmetros, relógio-da-fala-> legendas)
def tI(x): return I0 + x / VEL
TL = [(0, tI(8.44), ('SÓ OS 100 PRIMEIROS', 'ACESSO PRA SEMPRE'), 'tela', (0, 8)),
      (tI(8.44), tI(12.18), ('ABERTO POR', 'POUCO TEMPO'), 'tela', (118, 150)),
      (tI(12.18), P0 - 0.05, ('+400 LOTES', 'FECHAM AMANHÃ 9H'), 'tela', (150, 196)),
      (P0 - 0.05, P0 + 4.6, ('QUER SABER OS', 'BENEFÍCIOS?'), 'tela', (0, 6)),
      (P0 + 4.6, L, ('ENTÃO', 'SE LIGA!'), 'tela', (6, 8))]
for a, z, tit, tipo, par in SEG[1:]:
    TL.append((L + max(a, CUT) - CUT, L + z - CUT if z < 99 else TOT, tit, tipo, par))
LEGS = [(tI(0), tI(1.88), '*Atenção, atenção!*'), (tI(2.02), tI(5.76), 'Só os *100 primeiros* que entrarem'), (tI(5.96), tI(8.44), 'vão ter *acesso pra sempre!*'),
        (tI(8.54), tI(12.16), 'Aberto *por pouco tempo* pra todo mundo'), (tI(12.2), tI(15.04), 'e já tem *um monte de lote fechando*'), (tI(15.1), tI(19.6), '*+400 lotes* fechando *amanhã de manhã!*'),
        (tI(19.76), tI(20.85), '*Corre!*'), (P0, P0 + 4.49, 'Quer saber os *benefícios* do painel?'), (P0 + 4.6, P0 + 5.95, 'Então *se liga!*')]
LEGS += [(L + a - CUT, L + z - CUT, tx) for a, z, tx in LEG[1:]]
SELO100 = None
def selo100(b, u):
    if u <= 0: return
    e = ease(u / .35); r = int(120 * (0.6 + 0.4 * e)); c = Image.new('RGBA', (2 * r + 20, 2 * r + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.ellipse((10, 10, 10 + 2 * r, 10 + 2 * r), fill=OURO, outline=BR, width=8); d.text((r + 10, r - 6), '100', font=AN(int(r * 0.9)), fill=VE, anchor='mm'); d.text((r + 10, r + int(r * .52)), 'PRIMEIROS', font=AN(int(r * .26)), fill=VE, anchor='mm')
    c = c.rotate(-10, Image.BICUBIC, expand=True); cola(b, c, 860, 520)
def quadro(t):
    b = BG.copy(); seg = next((s for s in TL if s[0] <= t < s[1]), TL[-1]); a, z, tit, tipo, par = seg; u = t - a; k = min(1, u / max(.01, z - a)); ta = t - L + CUT
    if tipo == 'tela':
        i0, i1 = par; cola(b, celular(q(min(i1, i0 + (i1 - i0) * k)), 0, 0, 760), W / 2, 1000)
        if t < tI(8.44): selo100(b, t - tI(2.3))
        if tI(8.44) <= t < tI(12.18):
            d = ImageDraw.Draw(b); e = ease(u / .3); d.rounded_rectangle((640, 440 - 20 * (1 - e), 1010, 520 - 20 * (1 - e)), 40, fill=VERM); d.text((825, 480 - 20 * (1 - e)), 'POR POUCO TEMPO', font=AN(44), fill=BR, anchor='mm')
        if tI(12.18) <= t < P0:
            d = ImageDraw.Draw(b); e = ease(u / .3); d.rounded_rectangle((600, 440, 1020, 520), 40, fill=VERM); d.text((810, 480), 'AMANHÃ ÀS 9H', font=AN(48), fill=BR, anchor='mm')
    elif tipo == 'card':
        img = VALE if par == 'vale' else AVISO; z_ = 1 + 0.06 * k; im = img.resize((int(980 * z_), int(img.height * 980 / img.width * z_)), Image.LANCZOS)
        mk = Image.new('L', im.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 30, fill=255); c = Image.new('RGBA', im.size); c.paste(im, (0, 0), mk)
        cola(b, c, W / 2, 980); x0 = W / 2 - im.width / 2; y0 = 980 - im.height / 2; destaque(b, (x0, y0, x0 + im.width, y0 + im.height), u - .2)
    elif tipo == 'saldo':
        def cartao(img, larg):
            im = img.resize((larg, int(img.height * larg / img.width)), Image.LANCZOS); mk = Image.new('L', im.size, 0)
            ImageDraw.Draw(mk).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 26, fill=255); c = Image.new('RGBA', im.size); c.paste(im, (0, 0), mk); return c
        larg = 1000; s_ = larg / SLOTE.width; c1 = cartao(SLOTE, larg); y1 = 620; x0 = (W - larg) / 2; cola(b, c1, W / 2, y1 + c1.height / 2)
        R = lambda X0, Y0, X1, Y1: (x0 + (X0 - 1008) * s_, y1 + (Y0 - 508) * s_, x0 + (X1 - 1008) * s_, y1 + (Y1 - 508) * s_)
        destaque(b, R(1448, 856, 1850, 928), ta - 29.8); destaque(b, R(1034, 938, 1438, 1008), ta - 31.6)
        if ta > 31.4:
            e = ease((ta - 31.4) / .4); c2 = cartao(SLEI, 860); y2 = y1 + c1.height + 40 + 60 * (1 - e); c2.putalpha(c2.getchannel('A').point(lambda v: int(v * e))); cola(b, c2, W / 2, y2 + c2.height / 2)
    else:
        d = ImageDraw.Draw(b); b.alpha_composite(LOGO.resize((LOGO.width * 2, LOGO.height * 2)), (W // 2 - LOGO.width, 560)); d = ImageDraw.Draw(b)
        d.text((W / 2, 860), 'Lucre  ›  Lotes', font=AN(96), fill=BR, anchor='mm')
        d.rounded_rectangle((170, 960, W - 170, 1080), 60, fill=NEON); d.text((W / 2, 1022), 'ARREMATE NO SITE', font=AN(64), fill=VE, anchor='mm')
        d.text((W / 2, 1160), 'leilaonozap.net', font=F('Black', 56), fill=MENTA, anchor='mm')
    topo(b, tit[0], tit[1], u)
    for a2, z2, tx in LEGS:
        if a2 <= t < z2:
            d = ImageDraw.Draw(b); f = F('Black', 50); w = d.textlength(tx.replace('*', ''), font=f) + 70
            d.rounded_rectangle((W / 2 - w / 2, 1745, W / 2 + w / 2, 1845), 30, fill=VE + (235,), outline=NEON, width=4); rich(d, W / 2, 1795, tx, f); break
    if tipo != 'saldo': lx = 150 + 8 * np.sin(t * 3); b.alpha_composite(LEIL, (int(lx - LEIL.width / 2) - 40, H - LEIL.height - 150))
    return b
n = int(TOT * FPS)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', f'{T}/v3.mp4'], stdin=subprocess.PIPE)
for i in range(n): enc.stdin.write(quadro(i / FPS).convert('RGB').tobytes())
enc.stdin.close(); enc.wait()
TR = '/home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3'
fc = (f'[1:a]adelay={int(I0 * 1000)}|{int(I0 * 1000)},volume=1.5,asplit=2[voz][sc];[2:a]volume=0.4,afade=t=in:d=0.5,afade=t=out:st={TOT - 1.5:.2f}:d=1.5[m];'
      f'[m][sc]sidechaincompress=threshold=0.02:ratio=10:attack=12:release=400[md];[voz][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
subprocess.run(f'ffmpeg -v error -y -i {T}/v3.mp4 -i {T}/voz_v3.wav -stream_loop -1 -i {TR} -filter_complex "{fc}" -map 0:v -map "[a]" -t {TOT:.2f} -c:v copy -c:a aac -b:a 192k -movflags +faststart "{OUT}/NOVIDADE-LOTES-painel-do-arrematante-v3.mp4"', shell=True, check=True)
quadro(tI(4)).convert('RGB').save(f'{OUT}/CAPA-novidade-lotes-v3.jpg', quality=93); print('ok', round(TOT, 1))
