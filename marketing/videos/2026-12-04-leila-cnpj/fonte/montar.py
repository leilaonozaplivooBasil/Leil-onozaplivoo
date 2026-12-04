# Reels "TEM CNPJ? 2 jeitos de comprar estoque" (04/12) — Leila (voz oficial + boca sincronizada) + tela real do site.
# Ênfase: 15 lotes em leilão amanhã (sáb 05/12) a partir das 15h, lances de R$ 2.241 a R$ 5.533 (banco, 04/12).
# Lote exemplo LZ-M57Q5V: 22 itens, ~R$ 9.864 nas lojas, lance a partir de R$ 5.477, encerra amanhã 15h07.
# Compre agora (cargas fechadas, não vão a leilão): carga LZ-KWNCJ8, 93 guarda-roupas, R$ 97.000.
# Sem cadastro (pedido da Natália). Linhas de "lucro" do site escondidas na gravação. Foto do lote com o "39" borrado.
import os, json, subprocess
TEN = '/home/user/Leil-onozaplivoo/marketing/videos/2026-12-01-lote-tenis/fonte/montar.py'
_meu = os.path.abspath(__file__); __file__ = TEN; exec(open(TEN).read().split('\ndef quadro(t):')[0]); __file__ = _meu
AQ = os.path.dirname(_meu); OUT = os.path.dirname(AQ); C = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/cnpj'
LEAD = 0.3; DUR = 53.4; TOT = LEAD + DUR + 0.8
G2 = json.load(open(f'{C}/g2/meta.json')); G3 = json.load(open(f'{C}/g3/meta.json')); G4 = json.load(open(f'{C}/g4/meta.json')); G5 = json.load(open(f'{C}/g5/meta.json')); G6 = json.load(open(f'{C}/g6/meta.json'))
def fr(g, i): return Image.open(f'{C}/{g}/{({"g2": G2, "g3": G3, "g4": G4, "g5": G5, "g6": G6}[g])[i]["f"]}').convert('RGB')
FOTO = Image.open('/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/dois/foto/m57.jpg').convert('RGB')
_bx = (625, 408, 690, 452); FOTO.paste(FOTO.crop(_bx).filter(ImageFilter.GaussianBlur(10)), _bx[:2])
ARTE93 = Image.open('/home/user/Leil-onozaplivoo/marketing/semana-2026-11-30/carrossel-93-guarda-roupas/1-capa-93-guarda-roupas.jpg').convert('RGB')
def leila_frames(nome):
    d = f'{C}/{nome}_f'; os.makedirs(d, exist_ok=True)
    if not os.listdir(d): subprocess.run(f'ffmpeg -v error -y -i {C}/{nome}.mp4 -vf "fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" {d}/%05d.jpg', shell=True, check=True)
    return sorted(os.listdir(d)), d
L1, D1 = leila_frames('leila1'); L2, D2 = leila_frames('leila2')
def leila(lista, d, u): return Image.open(f'{d}/{lista[min(len(lista) - 1, int(u * 30))]}').convert('RGBA')
F7N = Image.open(f'{C}/7n-borrado.jpg').convert('RGB')
FOTOS_LOTE = {'LZ-M57Q5V': FOTO, 'LZ-7N39ND': F7N}
def tela_lote(i, g='g3'):
    m = {'g2': G2, 'g3': G3, 'g4': G4, 'g5': G5, 'g6': G6}[g][i]; im = fr(g, i); S = im.width / 390
    FOTO_ = FOTOS_LOTE.get(m.get('cod', 'LZ-M57Q5V' if g == 'g3' else ''))
    for r in (m.get('im', []) if FOTO_ is not None else []):
        x, y, w, h = [int(v * S) for v in (r['x'], r['y'], r['w'], r['h'])]
        k = max(w / FOTO_.width, h / FOTO_.height); s = FOTO_.resize((int(FOTO_.width * k) + 1, int(FOTO_.height * k) + 1), Image.LANCZOS)
        s = s.crop(((s.width - w) // 2, (s.height - h) // 2, (s.width - w) // 2 + w, (s.height - h) // 2 + h)); mk = Image.new('L', (w, h)); ImageDraw.Draw(mk).rounded_rectangle((0, 0, w - 1, h - 1), int(12 * S), fill=255); im.paste(s, (x, y), mk)
    if m.get('tap'):
        d = ImageDraw.Draw(im, 'RGBA'); cx, cy = m['tap']['x'] * S, m['tap']['y'] * S; d.ellipse((cx - 60, cy - 60, cx + 60, cy + 60), outline=(255, 255, 255, 220), width=12); d.ellipse((cx - 40, cy - 40, cx + 40, cy + 40), fill=(255, 255, 255, 160))
    return im
# trechos da gravação: (início, fim, fonte, primeiro quadro, último quadro)
SEG = [(8.5, 14.15, 'g4', 0, 36),     # "lotes fechados de grandes varejistas: eletrônicos, eletro, utilidades e móveis" -> Painel
       (14.15, 17.7, 'g6', 0, 30),     # "lances a partir de R$ 2.241" -> o lote de móveis com lance de R$ 2.241
       (17.7, 20.3, 'g6', 31, 43),     # "entrar pelo link da bio, tocar em Lucre" -> site abrindo + toque em Lucre
       (20.3, 22.1, 'g4', 0, 10),      # "Painel do Arrematante"
       (22.1, 23.6, 'g4', 37, 60),     # "e escolher o seu lote" -> aba Lotes
       (23.6, 25.9, 'g6', 54, 59),     # "olha esse aqui: 22 produtos" -> topo do lote LZ-M57Q5V
       (25.9, 27.0, 'g6', 60, 118),    # rola até a lista
       (27.0, 31.6, 'g6', 119, 167),   # "lavadoras, fechadura digital e câmera... quase 10 mil nas lojas" -> lista com preços das lojas
       (31.6, 35.2, 'g6', 168, 181),   # "lance a partir de R$ 5.477" -> o lance no site
       (35.2, 38.2, 'g5', 3, 12),      # "algumas cargas nem vão pra leilão" -> aba Cargas fechadas, aviso COMPRE AGORA · NÃO É LEILÃO
       (38.2, 42.4, 'g5', 13, 75),     # "preço fixo, quem fechar primeiro leva" -> cartões Compre agora
       (42.4, 45.0, 'g6', 182, 212)]   # "como essa, com 93 guarda-roupas" -> a carga LZ-KWNCJ8 no site
LEG = [(0.1, 1.1, 'Tem *CNPJ?*'), (1.1, 2.7, 'Então presta atenção!'), (2.7, 5.55, 'Amanhã, *sábado*, a partir das *15h*'), (5.55, 8.45, '*15 lotes* vão a leilão aqui!'),
       (8.45, 14.15, 'Lotes fechados de *grandes varejistas*'), (14.15, 17.7, 'lances a partir de *R$ 2.241*'), (17.7, 20.3, 'Entra pelo *link da bio*'), (20.3, 23.6, '*Lucre › Painel do Arrematante*'),
       (23.6, 29.4, 'Olha esse: *22 produtos*'), (29.4, 31.6, 'quase *R$ 10 mil* nas lojas'), (31.6, 35.2, 'lance a partir de *R$ 5.477*'), (35.2, 38.15, 'E tem carga que *nem vai pra leilão!*'),
       (38.15, 42.4, '*Preço fixo:* quem fechar primeiro leva'), (42.4, 45.05, 'Como essa: *93 guarda-roupas*'), (45.05, 46.95, 'Leilão: pra quem quer *pagar menos*'), (46.95, 49.5, 'Carga fechada: pra *estoque já*'),
       (49.5, 99, 'Liga pro seu *gerente de conta!*')]
def quadro_orig(t):
    ta = t - LEAD
    if ta < 8.5 or ta >= 45.0:
        b = leila(L1, D1, max(0, ta)) if ta < 8.5 else leila(L2, D2, ta - 44.98)
        g = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(g)
        for y in range(560): gd.line([(0, y), (W, y)], fill=(5, 34, 21, int(200 * (1 - y / 560))))
        b.alpha_composite(g)
        if ta < 8.5:
            if ta > 0.1: cola(b, pill_img('TEM CNPJ?', AN(80), VERM, BR), W / 2, 150, -2, esc=max(.01, mola(ta - .1)))
            if ta > 2.7: cola(b, ouro_txt('AMANHÃ · 15H', AN(120)), W / 2, 300, alfa=ease((ta - 2.7) / .25))
            if ta > 5.55: cola(b, branco_txt('15 LOTES EM LEILÃO', AN(84)), W / 2, 430, esc=max(.01, mola(ta - 5.55)))
        else:
            u = ta - 45.0
            if ta < 49.5:
                cola(b, card_cmp('🔨 LEILÃO', 'paga menos', OURO), 290, 230, -3, esc=max(.01, mola(u)))
                if ta > 46.95: cola(b, card_cmp('⚡ COMPRE AGORA', 'estoque já', NEON), 790, 250, 3, esc=max(.01, mola(ta - 46.95)))
            else:
                cola(b, branco_txt('LIGUE PRO SEU', AN(100)), W / 2, 170, esc=max(.01, mola(ta - 49.5))); cola(b, ouro_txt('GERENTE DE CONTA', AN(110)), W / 2, 300)
                cola(b, pill_img('WhatsApp (21) 97190-4261', F('Black', 40), NEON, VE), W / 2, 430)
        legenda(b, ta); return b
    b = BG.copy()
    if False:
        u = ta - 42.4; a = ARTE93.resize((900, 1125), Image.LANCZOS); mk = Image.new('L', a.size); ImageDraw.Draw(mk).rounded_rectangle((0, 0, 899, 1124), 40, fill=255)
        c = Image.new('RGBA', a.size); c.paste(a, (0, 0), mk); cola(b, c, W / 2, 1000, esc=.9 + .1 * ease(u / .3))
        topo(b, 'COMPRE AGORA', 'CARGA DE R$ 97 MIL', u)
    else:
        a, z, g, i0, i1 = next(s for s in SEG if s[0] <= ta < s[1]); k = (ta - a) / (z - a); i = int(round(i0 + (i1 - i0) * k))
        im = tela_lote(i, g) if g in ('g3', 'g6') else fr(g, i)
        cola(b, celular(im, 740, 1290), W / 2 - 60, 1075)
        if ta < 14.15: tit, u0 = ('LOTES FECHADOS', 'DE GRANDES VAREJISTAS'), 8.5
        elif ta < 17.7: tit, u0 = ('LANCES A PARTIR', 'DE R$ 2.241'), 14.15
        elif ta < 20.3: tit, u0 = ('LINK DA BIO', '› TOCA EM LUCRE'), 17.7
        elif ta < 23.6: tit, u0 = ('PAINEL DO', 'ARREMATANTE'), 20.3
        elif ta < 35.2: tit, u0 = ('LEILÃO', 'AMANHÃ · 15H'), 23.6  # os 15 lotes fecham um atrás do outro, das 15h às 15h07
        elif ta < 42.4: tit, u0 = ('NEM VAI PRA LEILÃO:', 'COMPRE AGORA'), 35.2
        else: tit, u0 = ('COMPRE AGORA', '93 GUARDA-ROUPAS'), 42.4
        topo(b, *tit, ta - u0)
        if 23.6 <= ta < 35.2:
            if ta > 29.4: cola(b, pill_img('~R$ 9.800 nas lojas', F('Black', 38), BR, VE), 340, 1400, -4, esc=max(.01, mola(ta - 29.4)))
            if ta > 31.6: cola(b, pill_img('lance a partir de R$ 5.477', F('Black', 38), OURO, VE), 380, 1510, 2, esc=max(.01, mola(ta - 31.6)))
        d = ImageDraw.Draw(b); d.text((W / 2, 1735), 'devoluções de loja · podem vir com avaria · vendidos no estado', font=F('Bold', 24), fill=MENTA, anchor='mm')
        leiloeiro_l(b, ta)
    legenda(b, ta); return b
LEILA_MINI = Image.open(f'{C}/leila-mini.png').convert('RGBA') if os.path.exists(f'{C}/leila-mini.png') else None
def leiloeiro_l(b, ta):
    if LEILA_MINI is None: return
    bob = 6 * np.sin(ta * 4); b.alpha_composite(LEILA_MINI, (W - LEILA_MINI.width + 30, int(H - LEILA_MINI.height - 190 + bob)))  # recorte limpo, sem borda (João 04/12)
def pill_img(t, f, fu, co, px=30):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); w = int(d0.textlength(t, font=f) + 2 * px); h = int(f.size * 1.6)
    s = Image.new('RGBA', (w + 8, h + 8)); d = ImageDraw.Draw(s); d.rounded_rectangle((0, 0, w, h), h // 2, fill=fu, outline=BR, width=4); d.text((w / 2, h / 2), t, font=f, fill=co, anchor='mm'); return s
def card_cmp(t1, t2, cor):
    s = Image.new('RGBA', (460, 200)); d = ImageDraw.Draw(s); d.rounded_rectangle((0, 0, 459, 199), 36, fill=cor, outline=BR, width=5)
    d.text((230, 70), t1.split(' ', 1)[1], font=AN(64), fill=VE, anchor='mm'); d.text((230, 145), t2, font=F('Black', 40), fill=VE, anchor='mm'); return s
def mola(u):
    if u <= 0: return 0
    return 1 + 0.25 * np.exp(-6 * u) * np.sin(14 * u) if u > .12 else ease(u / .12)

# 04/12 (Natália): sem "Tem CNPJ?". Abertura nova de 7,6 s, gancho de 3 s para o lojista; o resto do vídeo segue igual, adiantado 0,84 s.
ABRE = 7.6; DESLOCA = 1.16  # medido no áudio (correlação): o trecho após a abertura entra 1,16 s antes da marcação original
L0, D0 = leila_frames('leila0')
LEG0 = [(0.1, 2.6, 'Lojista, *para de pagar caro* no estoque!'), (2.6, 4.35, 'Amanhã, às *15h*'), (4.35, 9, '*15 lotes* vão a leilão aqui!')]
def quadro(t):
    ta = t - LEAD
    if ta >= ABRE: return quadro_orig(t + DESLOCA)
    b = leila(L0, D0, max(0, ta)); g = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(g)
    for y in range(640): gd.line([(0, y), (W, y)], fill=(5, 34, 21, int(215 * (1 - y / 640))))
    b.alpha_composite(g); sx = 12 * np.sin(ta * 60) * (1 - ease(ta / .5)) if ta < .5 else 0
    if ta < 2.6:
        cola(b, pill_img('LOJISTA,', AN(84), VERM, BR), W / 2 + sx, 140, -2, esc=max(.01, mola(ta - .1)))
        if ta > .7: cola(b, branco_txt('PARA DE PAGAR CARO', AN(96)), W / 2 + sx, 290, esc=max(.01, mola(ta - .7)))
        if ta > 1.85: cola(b, ouro_txt('NO SEU ESTOQUE!', AN(120)), W / 2 + sx, 420, esc=max(.01, mola(ta - 1.85)))
    else:
        cola(b, ouro_txt('AMANHÃ · 15H', AN(130)), W / 2, 200, esc=max(.01, mola(ta - 2.6)))
        if ta > 4.35: cola(b, branco_txt('15 LOTES EM LEILÃO', AN(90)), W / 2, 350, esc=max(.01, mola(ta - 4.35)))
    for a, z, tx in LEG0:
        if a <= ta < z:
            d = ImageDraw.Draw(b); f = F('Black', 48); w = d.textlength(tx.replace('*', ''), font=f) + 64
            d.rounded_rectangle((W / 2 - w / 2, 1745, W / 2 + w / 2, 1845), 30, fill=VE + (240,), outline=NEON, width=4); rich(d, W / 2, 1795, tx, f)
    return b
DUR = 52.2; TOT = LEAD + DUR + 0.8
if not os.environ.get('PREVIA'):
    n = int(TOT * FPS)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', f'{C}/v.mp4'], stdin=subprocess.PIPE)
    for i in range(n): enc.stdin.write(quadro(i / FPS).convert('RGB').tobytes())
    enc.stdin.close(); enc.wait()
    TR = '/home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3'
    fc = (f'[1:a]adelay={int(LEAD * 1000)}|{int(LEAD * 1000)},volume=1.5,asplit=2[voz][sc];[2:a]volume=0.35,afade=t=in:d=0.3,afade=t=out:st={TOT - 1.0:.2f}:d=1.0[m];'
          f'[m][sc]sidechaincompress=threshold=0.02:ratio=10:attack=12:release=400[md];[voz][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
    subprocess.run(f'ffmpeg -v error -y -i {C}/v.mp4 -i {C}/voz2.wav -stream_loop -1 -i {TR} -filter_complex "{fc}" -map 0:v -map "[a]" -t {TOT:.2f} -c:v copy -c:a aac -b:a 192k -movflags +faststart "{OUT}/VIDEO-leila-cnpj-2-jeitos.mp4"', shell=True, check=True)
    print('ok', round(TOT, 1))
