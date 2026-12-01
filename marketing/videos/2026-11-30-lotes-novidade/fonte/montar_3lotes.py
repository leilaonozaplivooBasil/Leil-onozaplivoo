# Reels "+400 LOTES FECHAM AMANHÃ" (30/11, noite): o leiloeiro mostra 3 lotes reais que fecham 01/12 de manhã
# (20 itens quase tudo Smart TV · 8 notebooks · 11 de eletro pesado), com o preço novo nas lojas e o lance atual lidos no site às ~20h de 30/11.
# Mesmo visual do Reels "Novidade: lotes". Fora do vídeo: "% mais barato" e "+R$ de lucro se revender".
import os
AQ = os.path.dirname(os.path.abspath(__file__))
src = open(f'{AQ}/montar_v1.py').read().split('def quadro(t):')[0]; exec(src)
L3 = f'{SP}/l3'; NAR3 = f'{T}/lotes3.mp3'; DUR3 = 72.36; I0 = 0.4; TOT = I0 + DUR3 + 2.0
LOTES = {'tv': ('LZ-TJ8FG2', '64.472', '6.040', 'Saldo C', 'Candeias, BA', ['20 ITENS', 'SMART TVs 32" A 85"', '4K · QLED · MINI LED']),
         'nb': ('LZ-DEEA4S', '29.568', '4.587', 'Saldo C', 'Alhandra, PB', ['8 NOTEBOOKS', 'i5 · i3 · GAMER', 'SSD · WINDOWS 11']),
         'el': ('LZ-X2V79J', '40.467', '15.555', 'Saldo B', 'Guarulhos, SP', ['11 ITENS', 'GELADEIRA SIDE BY SIDE', 'LAVA E SECA · FOGÃO · LAVA-LOUÇAS'])}
# só fotos SEM a etiqueta/código do lote do fornecedor (o contrato proíbe mostrar); nos notebooks, recorte do alto da prateleira
_ab = lambda i, n: Image.open(f'{L3}/{LOTES[i][0]}-{n}.webp').convert('RGB')
_nb3 = _ab('nb', 3003); _nb3 = _nb3.crop((0, 0, _nb3.width, int(_nb3.height * 0.42)))
FOTOS = {'tv': [_ab('tv', 3004), _ab('tv', 3001), _ab('tv', 3003)], 'nb': [_ab('nb', 3001)], 'el': [_ab('el', 3003), _ab('el', 3004)]}
TOPO = {k: Image.open(f'{L3}/{v[0]}-topo.jpg').convert('RGB') for k, v in LOTES.items()}
# (início, fim, título, tipo, parâmetro) no tempo da narração
SEGS = [(0, 8.25, ('+400 LOTES', 'FECHAM AMANHÃ'), 'tela', (118, 196)),
        (8.25, 17.7, ('GENTE, OLHA', 'ESSE LOTE!'), 'lote', 'tv'), (17.7, 25.05, ('SMART TVs', 'QUANTO VALE?'), 'preco', 'tv'),
        (25.05, 30.9, ('AGORA', 'OLHA ESSE!'), 'lote', 'nb'), (30.9, 36.42, ('8 NOTEBOOKS', 'QUANTO VALE?'), 'preco', 'nb'),
        (36.42, 45.2, ('E ESSE', 'AQUI!'), 'lote', 'el'), (45.2, 51.15, ('ELETRO PESADO', 'QUANTO VALE?'), 'preco', 'el'),
        (51.15, 53.92, ('E TEM', 'MUITO MAIS!'), 'tela', (150, 196)), (53.92, 61.42, ('RENDA EXTRA', 'OU NATAL EM FAMÍLIA'), 'mosaico', None),
        (61.42, 67.33, ('LOTES', 'DE SALDO'), 'card', 'aviso'), (67.33, 99, ('CORRE!', 'FECHA AMANHÃ'), 'fim', None)]
LEG3 = [(0, 1.76, '*Atenção, atenção!*'), (1.88, 5.68, 'Amanhã de manhã fecham *+400 lotes*'), (5.79, 8.16, 'no *Painel do Arrematante!*'),
        (8.32, 11.76, 'Gente, olha só esse lote: *20 itens*'), (11.79, 17.6, 'quase tudo *Smart TV*, de 32" a 85"'), (17.74, 22.72, 'Nas lojas, novo: *+R$ 64 mil*'), (22.76, 24.96, 'e o lance tá em *R$ 6 mil!*'),
        (25.09, 30.8, '*8 notebooks*: i5, i3 e até gamer'), (30.92, 33.76, 'Nas lojas: *quase R$ 30 mil*'), (33.8, 36.32, 'e o lance tá em *menos de R$ 5 mil!*'),
        (36.48, 43.76, 'Geladeira side by side, *lava e seca*, fogão…'), (43.95, 48.24, '*11 itens!* Nas lojas: *+R$ 40 mil*'), (48.28, 51.04, 'e o lance tá em *R$ 15,5 mil!*'),
        (51.24, 53.88, 'E além desses, *tem muito mais!*'), (53.94, 59.12, 'Pra quem quer *renda extra* no fim de ano'), (59.17, 61.36, 'ou comprar pra *família no Natal!*'),
        (61.46, 67.28, 'Lotes de saldo: *confere a lista* antes do lance'), (67.38, 69.36, 'Vocês *não podem perder!*'), (69.5, 72.4, '*Corre*, que fecha *amanhã de manhã!*')]
def foto_cel(img, larg=760, alt=1250):   # foto do lote "dentro" do celular, preenchendo a tela
    k = max(larg / img.width, alt / img.height); im = img.resize((int(img.width * k), int(img.height * k)), Image.LANCZOS)
    x, y = (im.width - larg) // 2, (im.height - alt) // 2; return im.crop((x, y, x + larg, y + alt))
def chips(b, linhas, u):
    d = ImageDraw.Draw(b)
    for i, t in enumerate(linhas):
        e = ease((u - 0.35 * i) / .3)
        if e <= 0: continue
        f = AN(64 if i == 0 else 46); w = d.textlength(t, font=f) + 60; y = 1250 + i * 110 + 30 * (1 - e); fu = OURO if i == 0 else (BR if i == 1 else MENTA)
        d.rounded_rectangle((W / 2 - w / 2, y - 45, W / 2 + w / 2, y + 45), 45, fill=VE + (240,), outline=fu, width=4); d.text((W / 2, y), t, font=f, fill=fu, anchor='mm')
def preco(b, k, u, ta_lance):
    cod, loja, lance, cls, cid, _ = LOTES[k]
    fundo_ = FOTOS[k][0].resize((W, int(FOTOS[k][0].height * W / FOTOS[k][0].width))).filter(ImageFilter.GaussianBlur(18)).convert('RGBA')
    b.alpha_composite(fundo_, (0, 330)); v = Image.new('RGBA', (W, H), VE + (180,)); b.alpha_composite(v)
    d = ImageDraw.Draw(b); e1 = ease(u / .35)
    d.rounded_rectangle((90, 470, W - 90, 800), 40, fill=BR); d.text((W / 2, 545), 'NAS LOJAS, NOVO', font=AN(58), fill=VM, anchor='mm')
    f = AN(150); d.text((W / 2, 690), f'R$ {loja}', font=f, fill=VE, anchor='mm')
    if ta_lance > 0:
        w = d.textlength(f'R$ {loja}', font=f) * ease(ta_lance / .4); d.line([(W / 2 - w / 2, 700), (W / 2 + w / 2, 680)], fill=VERM, width=12)
        e = ease(ta_lance / .35); c = Image.new('RGBA', (920, 380), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
        dc.rounded_rectangle((0, 0, 919, 379), 46, fill=NEON); dc.text((460, 80), 'LANCE AGORA', font=AN(70), fill=VE, anchor='mm'); dc.text((460, 235), f'R$ {lance}', font=AN(200), fill=VE, anchor='mm')
        c = c.resize((int(920 * (0.7 + 0.3 * e)), int(380 * (0.7 + 0.3 * e)))).rotate(-3, Image.BICUBIC, expand=True); cola(b, c, W / 2, 1110)
    d = ImageDraw.Draw(b); d.text((W / 2, 1400), f'{cls} · sai de {cid} · frete à parte', font=F('Bold', 36), fill=MENTA, anchor='mm')
    d.text((W / 2, 1450), 'lance visto no site em 30/11, às 20h', font=F('Medium', 30), fill=(180, 210, 195), anchor='mm')
def quadro(t):
    b = BG.copy(); ta = t - I0; seg = next((s for s in SEGS if s[0] <= ta < s[1]), SEGS[0] if ta < 0 else SEGS[-1]); a, z, tit, tipo, par = seg; u = max(0, ta - a); k = min(1, u / max(.01, z - a))
    if tipo == 'tela':
        i0, i1 = par; cola(b, celular(q(min(i1, i0 + (i1 - i0) * k)), 0, 0, 760), W / 2, 1000)
        if a == 0: d = ImageDraw.Draw(b); d.rounded_rectangle((600, 440, 1020, 520), 40, fill=VERM); d.text((810, 480), 'AMANHÃ ÀS 9H', font=AN(48), fill=BR, anchor='mm')
    elif tipo == 'lote':
        fotos = FOTOS[par]; i = min(len(fotos) - 1, int(k * len(fotos))); im = fotos[i]
        cel = celular(foto_cel(im), 0, 0, 760); cola(b, cel, W / 2, 900)
        if True: d = ImageDraw.Draw(b); d.rounded_rectangle((180, 330, 520, 390), 30, fill=(0, 0, 0, 170)); d.text((350, 360), 'FOTO REAL DO LOTE', font=AN(36), fill=BR, anchor='mm')
        chips(b, LOTES[par][5], u - 1.2)
    elif tipo == 'preco':
        lance_t = {'tv': 22.76, 'nb': 33.8, 'el': 48.28}[par]; preco(b, par, u, ta - lance_t)
    elif tipo == 'mosaico':
        ims = [FOTOS['tv'][0], FOTOS['nb'][0], FOTOS['el'][0], FOTOS['el'][1]]
        for j, im in enumerate(ims):
            e = ease((u - .25 * j) / .35)
            if e <= 0: continue
            c = foto_cel(im, 470, 560); mk = Image.new('L', c.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, c.width - 1, c.height - 1), 30, fill=255)
            cc = Image.new('RGBA', (c.width + 16, c.height + 16), BR + (255,)); cc.paste(c, (8, 8), mk); cc = cc.rotate((-4, 3, 3, -3)[j], Image.BICUBIC, expand=True)
            cola(b, cc, (300, 780, 300, 780)[j], (720, 700, 1300, 1280)[j] + 40 * (1 - e))
        d = ImageDraw.Draw(b)
        if ta > 59.17: d.rounded_rectangle((180, 1560, W - 180, 1660), 50, fill=VERM); d.text((W / 2, 1610), 'PRESENTE DE NATAL', font=AN(62), fill=BR, anchor='mm')
    elif tipo == 'card':
        img = AVISO; z_ = 1 + 0.06 * k; im = img.resize((int(980 * z_), int(img.height * 980 / img.width * z_)), Image.LANCZOS)
        mk = Image.new('L', im.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 30, fill=255); c = Image.new('RGBA', im.size); c.paste(im, (0, 0), mk)
        cola(b, c, W / 2, 980); x0 = W / 2 - im.width / 2; y0 = 980 - im.height / 2; destaque(b, (x0, y0, x0 + im.width, y0 + im.height), u - .2)
    else:
        d = ImageDraw.Draw(b); b.alpha_composite(LOGO.resize((LOGO.width * 2, LOGO.height * 2)), (W // 2 - LOGO.width, 470)); d = ImageDraw.Draw(b)
        d.rounded_rectangle((150, 760, W - 150, 900), 70, fill=VERM); d.text((W / 2, 830), '+400 LOTES ATÉ 9H45', font=AN(80), fill=BR, anchor='mm')
        d.text((W / 2, 1000), 'Lucre  ›  Painel do Arrematante', font=AN(70), fill=BR, anchor='mm')
        d.rounded_rectangle((200, 1080, W - 200, 1200), 60, fill=NEON); d.text((W / 2, 1142), 'DÊ SEU LANCE AGORA', font=AN(64), fill=VE, anchor='mm')
        d.text((W / 2, 1280), 'leilaonozap.net', font=F('Black', 56), fill=MENTA, anchor='mm')
    topo(b, tit[0], tit[1], u)
    for a2, z2, tx in LEG3:
        if a2 <= ta < z2:
            d = ImageDraw.Draw(b); f = F('Black', 50); w = d.textlength(tx.replace('*', ''), font=f) + 70
            d.rounded_rectangle((W / 2 - w / 2, 1745, W / 2 + w / 2, 1845), 30, fill=VE + (235,), outline=NEON, width=4); rich(d, W / 2, 1795, tx, f); break
    if tipo not in ('preco', 'mosaico'): lx = 150 + 8 * np.sin(t * 3); b.alpha_composite(LEIL, (int(lx - LEIL.width / 2) - 40, H - LEIL.height - 150))
    return b
n = int(TOT * FPS)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', f'{T}/v3l.mp4'], stdin=subprocess.PIPE)
for i in range(n): enc.stdin.write(quadro(i / FPS).convert('RGB').tobytes())
enc.stdin.close(); enc.wait()
TR = '/home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3'
fc = (f'[1:a]adelay={int(I0 * 1000)}|{int(I0 * 1000)},volume=1.5,asplit=2[voz][sc];[2:a]volume=0.4,afade=t=in:d=0.5,afade=t=out:st={TOT - 1.5:.2f}:d=1.5[m];'
      f'[m][sc]sidechaincompress=threshold=0.02:ratio=10:attack=12:release=400[md];[voz][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
subprocess.run(f'ffmpeg -v error -y -i {T}/v3l.mp4 -i {NAR3} -stream_loop -1 -i {TR} -filter_complex "{fc}" -map 0:v -map "[a]" -t {TOT:.2f} -c:v copy -c:a aac -b:a 192k -movflags +faststart "{OUT}/LOTES-FECHAM-AMANHA-3-lotes-leiloeiro.mp4"', shell=True, check=True)
quadro(I0 + 23.5).convert('RGB').save(f'{OUT}/CAPA-lotes-fecham-amanha.jpg', quality=93); print('ok', round(TOT, 1))
