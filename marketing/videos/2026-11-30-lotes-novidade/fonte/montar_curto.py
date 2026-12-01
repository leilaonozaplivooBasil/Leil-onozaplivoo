# Reels curto (~42 s) "RENDA EXTRA OU NATAL? +400 LOTES FECHAM AMANHÃ" (30/11): gancho de renda extra/Natal no início,
# 3 lotes reais passando rápido (preço novo nas lojas x lance atual às ~20h de 30/11), urgência e CTA forte no fim.
# Pedido da Natália: sem falar de Saldo B/C. Só fotos sem etiqueta/código do fornecedor. Sem "% mais barato" nem "lucro se revender".
import os
AQ = os.path.dirname(os.path.abspath(__file__))
exec(open(f'{AQ}/montar_3lotes.py').read().split('\ndef quadro(t):')[0])
VEL = 1.17; NARC = f'{T}/curto.mp3'; DURC = 49.4 / VEL; I0 = 0.3; TOT = I0 + DURC + 1.6
def s(x): return x / VEL   # tempo da fala original -> tempo acelerado
SEGS = [(0, s(6.9), ('RENDA EXTRA', 'OU NATAL EM FAMÍLIA?'), 'mosaico', None),
        (s(6.9), s(11.1), ('+400 LOTES', 'FECHAM AMANHÃ'), 'tela', (118, 196)),
        (s(11.1), s(14.5), ('OLHA', 'ESSE LOTE!'), 'lote', 'tv'), (s(14.5), s(20.4), ('QUASE 20', 'SMART TVs'), 'preco', 'tv'),
        (s(20.4), s(22.1), ('8 NOTEBOOKS', 'i5 · i3 · GAMER'), 'lote', 'nb'), (s(22.1), s(27.0), ('8 NOTEBOOKS', 'QUANTO VALE?'), 'preco', 'nb'),
        (s(27.0), s(30.6), ('GELADEIRA', 'LAVA E SECA · FOGÃO'), 'lote', 'el'), (s(30.6), s(35.5), ('ELETRO PESADO', 'QUANTO VALE?'), 'preco', 'el'),
        (s(35.5), s(37.1), ('E TEM', 'MUITO MAIS!'), 'tela', (150, 196)),
        (s(37.1), s(44.1), ('CORRE!', 'É POR POUCO TEMPO'), 'urgencia', None), (s(44.1), 999, ('DÊ SEU LANCE', 'AGORA!'), 'cta', None)]
LANCE_T = {'tv': s(18.28), 'nb': s(24.44), 'el': s(33.19)}
LEGC = [(0, s(3.2), 'Quer fazer uma *renda extra* no fim de ano…'), (s(3.25), s(5.36), 'ou *presentear a família no Natal?*'), (s(5.52), s(6.8), 'Então *se liga!*'),
        (s(7.0), s(11.04), 'Amanhã de manhã fecham *+400 lotes!*'), (s(11.17), s(14.4), 'Olha esse: *quase 20 smart TVs!*'), (s(14.54), s(18.24), 'Nas lojas: *+R$ 64 mil*'),
        (s(18.28), s(20.24), 'e o lance tá em *R$ 6 mil!*'), (s(20.48), s(24.4), '*8 notebooks*: quase R$ 30 mil nas lojas'), (s(24.44), s(26.96), 'e o lance: *menos de R$ 5 mil!*'),
        (s(27.12), s(33.12), 'Geladeira, lava e seca, fogão: *+R$ 40 mil*'), (s(33.19), s(35.44), 'lance em *R$ 15,5 mil!*'), (s(35.6), s(37.04), 'E *tem muito mais!*'),
        (s(37.18), s(44.0), 'Corre: *não vai ficar aberto por muito tempo!*'), (s(44.2), s(49.3), 'Entra no *Painel do Arrematante* e dá seu lance!')]
def preco_c(b, k, u, tl):
    cod, loja, lance, cls, cid, _ = LOTES[k]
    fundo_ = FOTOS[k][0].resize((W, int(FOTOS[k][0].height * W / FOTOS[k][0].width))).filter(ImageFilter.GaussianBlur(18)).convert('RGBA')
    b.alpha_composite(fundo_, (0, 330)); b.alpha_composite(Image.new('RGBA', (W, H), VE + (180,)))
    d = ImageDraw.Draw(b); d.rounded_rectangle((90, 470, W - 90, 800), 40, fill=BR); d.text((W / 2, 545), 'NAS LOJAS, NOVO', font=AN(58), fill=VM, anchor='mm')
    f = AN(150); d.text((W / 2, 690), f'R$ {loja}', font=f, fill=VE, anchor='mm')
    if tl > 0:
        w = d.textlength(f'R$ {loja}', font=f) * ease(tl / .3); d.line([(W / 2 - w / 2, 700), (W / 2 + w / 2, 680)], fill=VERM, width=10)
        e = ease(tl / .3); c = Image.new('RGBA', (920, 380), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
        dc.rounded_rectangle((0, 0, 919, 379), 46, fill=NEON); dc.text((460, 80), 'LANCE AGORA', font=AN(70), fill=VE, anchor='mm'); dc.text((460, 235), f'R$ {lance}', font=AN(200), fill=VE, anchor='mm')
        c = c.resize((int(920 * (0.7 + 0.3 * e)), int(380 * (0.7 + 0.3 * e)))).rotate(-3, Image.BICUBIC, expand=True); cola(b, c, W / 2, 1110)
    d = ImageDraw.Draw(b); d.text((W / 2, 1420), 'lance visto no site em 30/11, às 20h · frete à parte', font=F('Medium', 30), fill=(190, 215, 200), anchor='mm')
def quadro(t):
    b = BG.copy(); ta = t - I0; seg = next((x for x in SEGS if x[0] <= ta < x[1]), SEGS[0] if ta < 0 else SEGS[-1]); a, z, tit, tipo, par = seg; u = max(0, ta - a); k = min(1, u / max(.01, z - a))
    d = ImageDraw.Draw(b)
    if tipo == 'tela':
        i0, i1 = par; cola(b, celular(q(min(i1, i0 + (i1 - i0) * k)), 0, 0, 760), W / 2, 1000)
        if a == s(6.9): d = ImageDraw.Draw(b); d.rounded_rectangle((600, 440, 1020, 520), 40, fill=VERM); d.text((810, 480), 'AMANHÃ ÀS 9H', font=AN(48), fill=BR, anchor='mm')
    elif tipo == 'lote':
        fotos = FOTOS[par]; im = fotos[min(len(fotos) - 1, int(k * len(fotos)))]
        cola(b, celular(foto_cel(im), 0, 0, 760), W / 2, 900); d = ImageDraw.Draw(b)
        d.rounded_rectangle((180, 330, 520, 390), 30, fill=(0, 0, 0, 170)); d.text((350, 360), 'FOTO REAL DO LOTE', font=AN(36), fill=BR, anchor='mm')
    elif tipo == 'preco': preco_c(b, par, u, ta - LANCE_T[par])
    elif tipo == 'mosaico':
        ims = [FOTOS['tv'][0], FOTOS['nb'][0], FOTOS['el'][0], FOTOS['el'][1]]
        for j, im in enumerate(ims):
            e = ease((u - .18 * j) / .3)
            if e <= 0: continue
            c = foto_cel(im, 470, 560); mk = Image.new('L', c.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, c.width - 1, c.height - 1), 30, fill=255)
            cc = Image.new('RGBA', (c.width + 16, c.height + 16), BR + (255,)); cc.paste(c, (8, 8), mk); cc = cc.rotate((-4, 3, 3, -3)[j], Image.BICUBIC, expand=True)
            cola(b, cc, (300, 780, 300, 780)[j], (720, 700, 1300, 1280)[j] + 40 * (1 - e))
        d = ImageDraw.Draw(b)
        if ta > s(3.25): e = ease((ta - s(3.25)) / .25); d.rounded_rectangle((180, 1560 + 20 * (1 - e), W - 180, 1660 + 20 * (1 - e)), 50, fill=VERM); d.text((W / 2, 1610 + 20 * (1 - e)), 'PRESENTE DE NATAL', font=AN(62), fill=BR, anchor='mm')
        if ta > s(5.5): e = ease((ta - s(5.5)) / .25); c = Image.new('RGBA', (760, 200), (0, 0, 0, 0)); dc = ImageDraw.Draw(c); dc.rounded_rectangle((0, 0, 759, 199), 100, fill=NEON); dc.text((380, 100), 'ENTÃO SE LIGA!', font=AN(110), fill=VE, anchor='mm'); c = c.resize((int(760 * (0.6 + 0.4 * e)), int(200 * (0.6 + 0.4 * e)))).rotate(-4, Image.BICUBIC, expand=True); cola(b, c, W / 2, 1000)
    elif tipo == 'urgencia':
        pul = 1 + 0.04 * np.sin(u * 8); d = ImageDraw.Draw(b)
        c = Image.new('RGBA', (900, 520), (0, 0, 0, 0)); dc = ImageDraw.Draw(c); dc.rounded_rectangle((0, 0, 899, 519), 60, fill=VERM)
        dc.text((450, 150), 'ABERTO POR', font=AN(120), fill=BR, anchor='mm'); dc.text((450, 330), 'POUCO TEMPO', font=AN(150), fill=BR, anchor='mm'); dc.text((450, 460), 'arremate os nossos lotes enquanto dá', font=F('Bold', 38), fill=BR, anchor='mm')
        c = c.resize((int(900 * pul), int(520 * pul))); cola(b, c, W / 2, 820)
        d = ImageDraw.Draw(b); d.rounded_rectangle((160, 1180, W - 160, 1300), 60, fill=BR); d.text((W / 2, 1240), '+400 LOTES FECHAM AMANHÃ ÀS 9H', font=AN(56), fill=VE, anchor='mm')
    else:   # CTA final
        b.alpha_composite(LOGO.resize((LOGO.width * 2, LOGO.height * 2)), (W // 2 - LOGO.width, 420)); d = ImageDraw.Draw(b)
        d.text((W / 2, 720), 'Lucre  ›  Painel do Arrematante', font=AN(74), fill=BR, anchor='mm')
        pul = 1 + 0.06 * np.sin(u * 9); w, h = 860 * pul, 170 * pul
        g = Image.new('RGBA', (W, H)); ImageDraw.Draw(g).rounded_rectangle((W / 2 - w / 2, 900 - h / 2, W / 2 + w / 2, 900 + h / 2), h / 2, fill=NEON + (200,)); b.alpha_composite(g.filter(ImageFilter.GaussianBlur(30)))
        d = ImageDraw.Draw(b); d.rounded_rectangle((W / 2 - w / 2, 900 - h / 2, W / 2 + w / 2, 900 + h / 2), h / 2, fill=NEON, outline=BR, width=5); d.text((W / 2, 902), 'DAR MEU LANCE  ›', font=AN(int(92 * pul)), fill=VE, anchor='mm')
        d.rounded_rectangle((200, 1080, W - 200, 1180), 50, fill=VERM); d.text((W / 2, 1130), 'FECHA AMANHÃ ÀS 9H', font=AN(62), fill=BR, anchor='mm')
        d.text((W / 2, 1270), 'leilaonozap.net', font=F('Black', 60), fill=MENTA, anchor='mm')
        y = 1380 + 18 * np.sin(u * 6); d.polygon([(W / 2 - 40, y), (W / 2 + 40, y), (W / 2, y + 50)], fill=OURO)
    topo(b, tit[0], tit[1], u)
    for a2, z2, tx in LEGC:
        if a2 <= ta < z2:
            d = ImageDraw.Draw(b); f = F('Black', 48); w = d.textlength(tx.replace('*', ''), font=f) + 70
            d.rounded_rectangle((W / 2 - w / 2, 1745, W / 2 + w / 2, 1845), 30, fill=VE + (235,), outline=NEON, width=4); rich(d, W / 2, 1795, tx, f); break
    if tipo in ('tela', 'lote', 'cta', 'urgencia'): lx = 150 + 8 * np.sin(t * 3); b.alpha_composite(LEIL, (int(lx - LEIL.width / 2) - 40, H - LEIL.height - 150))
    return b
n = int(TOT * FPS)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', f'{T}/vcurto.mp4'], stdin=subprocess.PIPE)
for i in range(n): enc.stdin.write(quadro(i / FPS).convert('RGB').tobytes())
enc.stdin.close(); enc.wait()
TR = '/home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3'
fc = (f'[1:a]atempo={VEL},adelay={int(I0 * 1000)}|{int(I0 * 1000)},volume=1.5,asplit=2[voz][sc];[2:a]volume=0.45,afade=t=in:d=0.4,afade=t=out:st={TOT - 1.2:.2f}:d=1.2[m];'
      f'[m][sc]sidechaincompress=threshold=0.02:ratio=9:attack=12:release=350[md];[voz][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
subprocess.run(f'ffmpeg -v error -y -i {T}/vcurto.mp4 -i {NARC} -stream_loop -1 -i {TR} -filter_complex "{fc}" -map 0:v -map "[a]" -t {TOT:.2f} -c:v copy -c:a aac -b:a 192k -movflags +faststart "{OUT}/LOTES-RENDA-EXTRA-NATAL-curto.mp4"', shell=True, check=True)
quadro(I0 + s(19.0)).convert('RGB').save(f'{OUT}/CAPA-lotes-renda-extra-natal.jpg', quality=93); print('ok', round(TOT, 1))
