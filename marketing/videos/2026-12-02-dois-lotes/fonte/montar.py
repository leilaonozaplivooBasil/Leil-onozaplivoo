# Vídeo "TEM LOTE PRA TODO BOLSO" (02/12): balança na abertura + calculadora em cada lado (ideia A+C da Natália).
# Lado 1: carga fechada (análise /resultado/9ovukvu3an6s): 373 peças, R$ 199.862 nas lojas, R$ 97.000 a carga. É Saldo C:
#   a fala não cita (pedido da Natália), mas fica um aviso pequeno na tela — vender carga com avaria sem avisar vira reclamação.
# Lado 2: LZ-M57Q5V, 22 itens, ~R$ 9.864 nas lojas (soma do site), lance a partir de R$ 5.477, fecha sáb 05/12 15h07.
# Ilustrações geradas no Magnific (o Gamma estava sem créditos). Voz do leiloeiro acelerada 1,1x.
import os, subprocess
TEN_DIR = '/home/user/Leil-onozaplivoo/marketing/videos/2026-12-01-lote-tenis/fonte/montar.py'
_meu = os.path.abspath(__file__)
_src = open(TEN_DIR).read().split('\ndef quadro(t):')[0]
__file__ = TEN_DIR; exec(_src, globals()); __file__ = _meu
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); SP = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/dois'
K = 1.1; LEAD = 0.3; DUR = 45.9 / K; TOT = LEAD + DUR + 0.8
BAL = Image.open(f'{AQ}/balanca.png').convert('RGB')
def cobre(im, w, h):
    k = max(w / im.width, h / im.height); r = im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS)
    return r.crop(((r.width - w) // 2, (r.height - h) // 2, (r.width - w) // 2 + w, (r.height - h) // 2 + h))
BALF = cobre(BAL, W, H).convert('RGBA')
MOV = Image.open(f'{AQ}/moveis.png').convert('RGBA'); MOV = MOV.crop(MOV.getbbox()); MOV.thumbnail((900, 760))
PRO = Image.open(f'{AQ}/produtos.png').convert('RGBA'); PRO = PRO.crop(PRO.getbbox()); PRO.thumbnail((900, 700))
def zoom(img, k, cx, cy):  # zoom no ponto (cx,cy) da imagem cheia
    w, h = W / k, H / k; x0 = min(max(0, cx - w / 2), W - w); y0 = min(max(0, cy - h / 2), H - h)
    return img.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.BILINEAR)
def pill(txt, f, fu, co, px=30, ol=None):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); w = int(d0.textlength(txt, font=f) + 2 * px); h = int(f.size * 1.6)
    s = Image.new('RGBA', (w + 8, h + 8)); d = ImageDraw.Draw(s); d.rounded_rectangle((0, 0, w, h), h // 2, fill=fu, outline=ol, width=5 if ol else 0)
    d.text((w / 2, h / 2), txt, font=f, fill=co, anchor='mm'); return s
def etq(nome, preco, mult=None):
    f1, f2 = F('Bold', 30), AN(64); d0 = ImageDraw.Draw(Image.new('L', (1, 1)))
    w = int(max(d0.textlength(nome, font=f1), d0.textlength(preco, font=f2) + (110 if mult else 0)) + 60)
    s = Image.new('RGBA', (w + 6, 150)); d = ImageDraw.Draw(s); d.rounded_rectangle((0, 0, w, 140), 30, fill=BR, outline=VM, width=4)
    d.text((30, 38), nome, font=f1, fill=VM, anchor='lm'); d.text((30, 96), preco, font=f2, fill=VE, anchor='lm')
    if mult: x = 30 + d.textlength(preco, font=f2) + 20; d.rounded_rectangle((x, 72, x + 96, 120), 24, fill=OURO); d.text((x + 48, 96), mult, font=AN(40), fill=VE, anchor='mm')
    return s
def mola(u):  # pulo com mola
    if u <= 0: return 0
    return 1 + 0.25 * np.exp(-6 * u) * np.sin(14 * u) if u > .12 else ease(u / .12)
def calc(b, valor, cy, rot='NAS LOJAS'):
    s = Image.new('RGBA', (700, 230)); d = ImageDraw.Draw(s); d.rounded_rectangle((0, 0, 699, 229), 40, fill=(14, 30, 22), outline=OURO, width=6)
    d.rounded_rectangle((30, 70, 669, 200), 24, fill=(160, 205, 150)); d.text((350, 38), f'🧮  {rot}'.replace('🧮  ', ''), font=AN(40), fill=OURO, anchor='mm')
    d.text((640, 136), f'R$ {valor:,.0f}'.replace(',', '.'), font=AN(100), fill=(16, 40, 24), anchor='rm'); cola(b, s, W / 2, cy)
def carimbo(b, txt1, txt2, cx, cy, u):
    if u <= 0: return
    e = ease(u / .14); s = Image.new('RGBA', (760, 260)); d = ImageDraw.Draw(s)
    d.rounded_rectangle((6, 6, 754, 254), 30, outline=VERM, width=14, fill=(255, 255, 255, 235)); d.text((380, 92), txt1, font=AN(120), fill=VERM, anchor='mm'); d.text((380, 200), txt2, font=AN(56), fill=VERM, anchor='mm')
    cola(b, s, cx, cy, -8, esc=2.2 - 1.2 * e, alfa=e)
def aviso(b, txt, y=1690):
    d = ImageDraw.Draw(b); f = F('Bold', 27); w = d.textlength(txt, font=f) + 40; d.rounded_rectangle((W / 2 - w / 2, y - 24, W / 2 + w / 2, y + 24), 24, fill=(0, 0, 0, 120)); d.text((W / 2, y), txt, font=f, fill=MENTA, anchor='mm')
LEG = [(0.1, 0.9, '*Eeeii!*'), (0.9, 4.1, 'Tem lote pra *todo bolso!*'), (4.1, 9.78, 'Pra quem pensa grande: carga com *373 peças!*'),
       (9.78, 12.2, '*Guarda-roupa, cozinha, mesa…*'), (12.2, 16.55, 'nas lojas passa de *R$ 199 mil!*'), (16.55, 17.4, '*Aqui?*'), (17.4, 20.15, '*R$ 97 mil* a carga inteira!'),
       (20.15, 23.95, 'E pra quem tá começando: *22 produtos!*'), (23.95, 29.45, 'lavadora, fechadura digital, câmera, jantar…'), (29.45, 32.4, 'quase *R$ 10 mil* nas lojas!'),
       (32.4, 36.15, 'Lance a partir de *R$ 5.477!*'), (36.15, 38.9, 'Fecha *sábado às 15h!*'), (38.9, 43.85, 'Liga *agora* pro seu *gerente de conta!*'), (43.85, 99, 'Abraços do *leiloeiro!*')]
TAG1 = [(9.8, ('Guarda-roupa casal', 'R$ 1.159', '×17'), 230, 560, -5), (10.7, ('Cozinha compacta', 'R$ 1.614', '×5'), 840, 640, 5),
        (11.47, ('Mesa + 4 cadeiras', 'R$ 2.381', None), 250, 1020, 4), (12.2, ('DVD com karaokê', 'R$ 289', '×8'), 840, 1060, -4)]
TAG2 = [(24.04, ('Lavadora WAP 2500W', 'R$ 2.691', None), 250, 560, -5), (24.7, ('Lavadora Kärcher K5', 'R$ 997', None), 830, 600, 5),
        (25.7, ('Fechadura digital', 'R$ 504', None), 240, 980, 4), (27.17, ('Câmera Wi-Fi', 'R$ 596', None), 850, 980, -4), (28.06, ('Jogo de jantar 42 pç', 'R$ 877', None), 540, 1180, 2)]
TAGI = {}
def tags(b, ta, lista):
    for t0, (n, p, m), x, y, a in lista:
        u = ta - t0
        if u > 0:
            k = (n, p)
            if k not in TAGI: TAGI[k] = etq(n, p, m)
            cola(b, TAGI[k], x, y, a, esc=max(.01, mola(u)))
def lado(b, ta, t0, t1, l1, l2, img, lista, calc_t, calc_v, cy_img):
    u = ta - t0; topo(b, l1, l2, u, y=150)
    e = ease(u / .4); cola(b, img, W / 2, cy_img + 80 * (1 - e), esc=.85 + .15 * e, alfa=e)
    tags(b, ta, lista)
    if ta > calc_t[0]: k = ease((ta - calc_t[0]) / (calc_t[1] - calc_t[0])); calc(b, calc_v * k, 1420)
def quadro(t):
    ta = (t - LEAD) * K
    if ta < 4.1:  # abertura: balança
        sh = 12 * np.sin(ta * 70) * (1 - ease(ta / .5)) if ta < .5 else 0
        b = zoom(BALF, 1.06, W / 2, H / 2).rotate(1.6 * np.sin(ta * 2.4), Image.BICUBIC, center=(W / 2, H * .5), fillcolor=(8, 60, 36, 255)) if ta > .5 else BALF.copy()
        b = b.copy(); cola(b, branco_txt('TEM LOTE PRA', AN(110)), W / 2 + sh, 210, alfa=ease((ta - .9) / .25)); cola(b, ouro_txt('TODO BOLSO!', AN(150)), W / 2 + sh, 360, alfa=ease((ta - 1.6) / .25))
        if ta > 2.2: cola(b, pill('PRA QUEM PENSA GRANDE', F('Black', 30), VERM, BR, 24), 270, 980, -4, esc=mola(ta - 2.2))
        if ta > 3.0: cola(b, pill('PRA QUEM TÁ COMEÇANDO', F('Black', 30), NEON, VE, 24), 820, 1040, 4, esc=mola(ta - 3.0))
        leiloeiro(b, ta, W / 2, 1560, 330)
    elif ta < 4.6:  # zoom no prato esquerdo
        k = ease((ta - 4.1) / .5); b = zoom(BALF, 1 + 2.2 * k, 230, 1180); b.alpha_composite(Image.new('RGBA', (W, H), VE + (int(255 * k),)))
    elif ta < 20.15:  # carga grande
        b = BG.copy(); lado(b, ta, 4.6, 20.15, 'CARGA FECHADA', '373 PEÇAS', MOV, TAG1, (12.2, 15.9), 199862, 820)
        if ta > 16.55 and ta < 17.4: cola(b, branco_txt('AQUI?', AN(150), OURO), W / 2, 1180, esc=mola(ta - 16.55))
        carimbo(b, 'R$ 97 MIL', 'A CARGA INTEIRA', W / 2, 1400, ta - 17.73)
        if ta > 18.6: cola(b, pill('QUASE METADE DO PREÇO DAS LOJAS', F('Black', 34), OURO, VE, 30), W / 2, 1590, esc=mola(ta - 18.6))
        aviso(b, 'carga Saldo C · itens com avaria, para reparo e revenda')
        leiloeiro(b, ta, 120, 1500, 220)
    elif ta < 21.8:  # volta para a balança e zoom no prato direito
        u = ta - 20.15
        if u < .6: k = 1 - ease(u / .6); b = zoom(BALF, 1 + 2.2 * k, 230, 1180)
        else: k = ease((u - .6) / (1.65 - .6)); b = zoom(BALF, 1 + 2.2 * k, 850, 1180)
        b = b.copy(); cola(b, branco_txt('E PRA QUEM', AN(110)), W / 2, 230); cola(b, ouro_txt('TÁ COMEÇANDO?', AN(130)), W / 2, 370)
    elif ta < 38.9:  # lote pequeno
        b = BG.copy(); lado(b, ta, 21.8, 38.9, 'LOTE COM', '22 PRODUTOS', PRO, TAG2, (29.47, 31.5), 9864, 830)
        if ta > 32.4:
            e = mola(ta - 32.4); s = Image.new('RGBA', (760, 220)); d = ImageDraw.Draw(s); d.rounded_rectangle((0, 0, 759, 219), 40, fill=OURO, outline=BR, width=6)
            d.text((380, 58), 'LANCE A PARTIR DE', font=AN(52), fill=VE, anchor='mm'); d.text((380, 150), 'R$ 5.477', font=AN(118), fill=VE, anchor='mm'); cola(b, s, W / 2, 1420, 4, esc=max(.01, e))
        if ta > 36.15: cola(b, pill('⏰ FECHA SÁBADO · 15H'.replace('⏰ ', ''), F('Black', 40), VERM, BR, 34), W / 2, 1600, -2, esc=mola(ta - 36.15)); cola(b, emoji('⏰', 90), W / 2 - 300, 1590, -10)
        aviso(b, 'devoluções de loja · pode vir com pequenas avarias', 1690)
        leiloeiro(b, ta, 120, 1500, 220)
    elif ta < 43.85:  # chamada
        u = ta - 38.9; b = BG.copy(); sx = 10 * np.sin(u * 40) * (u < 1.0)
        cola(b, branco_txt('LIGA AGORA', AN(170)), W / 2 + sx, 320, esc=1.2 - .2 * ease(u / .2)); cola(b, ouro_txt('PRO SEU GERENTE', AN(118)), W / 2 + sx, 500); cola(b, ouro_txt('DE CONTA!', AN(118)), W / 2 + sx, 630)
        r = 1 + .08 * np.sin(u * 18); ImageDraw.Draw(b).ellipse((W / 2 - 170, 780, W / 2 + 170, 1120), fill=NEON); cola(b, emoji('📞', 230), W / 2 + 14 * np.sin(u * 30), 950, 12 * np.sin(u * 25), esc=r)
        if ta > 41.36: cola(b, pill('GARANTE O SEU ANTES QUE ACABE', F('Black', 38), VERM, BR, 32), W / 2, 1250, -2, esc=mola(ta - 41.36))
        leiloeiro(b, ta, 180, 1470, 300)
    else:
        u = ta - 43.85; b = BG.copy(); leiloeiro(b, ta, W / 2, 1020, 640)
        cola(b, branco_txt('ABRAÇOS DO', AN(100)), W / 2, 260, alfa=ease(u / .3)); cola(b, ouro_txt('LEILOEIRO!', AN(140)), W / 2, 400, alfa=ease(u / .3))
        b.alpha_composite(LOGO, ((W - LOGO.width) // 2, 1560))
    legenda(b, ta); return b
if not os.environ.get('PREVIA'):
    n = int(TOT * FPS)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', f'{SP}/v.mp4'], stdin=subprocess.PIPE)
    for i in range(n): enc.stdin.write(quadro(i / FPS).convert('RGB').tobytes())
    enc.stdin.close(); enc.wait()
    TR = '/home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3'
    fc = (f'[1:a]atempo={K},adelay={int(LEAD * 1000)}|{int(LEAD * 1000)},volume=1.5,asplit=2[voz][sc];[2:a]volume=0.4,afade=t=in:d=0.3,afade=t=out:st={TOT - 1.0:.2f}:d=1.0[m];'
          f'[m][sc]sidechaincompress=threshold=0.02:ratio=10:attack=12:release=400[md];[voz][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
    subprocess.run(f'ffmpeg -v error -y -i {SP}/v.mp4 -i {SP}/voz.mp3 -stream_loop -1 -i {TR} -filter_complex "{fc}" -map 0:v -map "[a]" -t {TOT:.2f} -c:v copy -c:a aac -b:a 192k -movflags +faststart "{OUT}/LOTE-PRA-TODO-BOLSO-leiloeiro.mp4"', shell=True, check=True)
    quadro(LEAD + 18.4 / K).convert('RGB').save(f'{OUT}/CAPA-lote-pra-todo-bolso.jpg', quality=93)
    print('ok', round(TOT, 1))
