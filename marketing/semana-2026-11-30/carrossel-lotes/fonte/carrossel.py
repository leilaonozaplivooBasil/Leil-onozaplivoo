# Carrossel da campanha LOTES (01/12): 7 telas 1080x1350 + 2 stories 1080x1920 + versão vendedores.
# Sem data que vença (os lotes das TVs/notebooks/eletro fecharam 01/12 9h45: entram como "exemplos que passaram esta semana").
# Sem nome/código do fornecedor, sem "% mais barato", sem "lucro se revender", sem "carteira".
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
SP = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad'; L3 = f'{SP}/l3'
AN = lambda t: ImageFont.truetype(f'{MK}/marca/fontes/anton-latin-400-normal.woff', t)
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
W = 1080; VE, VM, MENTA, BR, NEON, OURO, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (245, 196, 81), (226, 52, 52)
PAL = [(255, 244, 200), (246, 205, 110), (196, 140, 50), (232, 182, 86), (150, 98, 32)]
LOGO = Image.open(f'{MK}/marca/kit-logos/1-logo-horizontal-letra-branca-sem-fundo.png').convert('RGBA')
LEIL = Image.open(f'{MK}/marca/leiloeiro-martelo-sem-fundo.png').convert('RGBA')
CENA = Image.open(f'{MK}/banners/2026-11-30-lotes-preco-de-atacado/gamma/cena-leila.jpg').convert('RGB')
foto = lambda c, n: Image.open(f'{L3}/{c}-{n}.webp').convert('RGB')
def fundo(H, cy=None):
    y, x = np.mgrid[0:H, 0:W]; d = np.clip(np.hypot(x - W / 2, y - (cy or H * .4)) / (H * .9), 0, 1)[..., None]
    b = Image.fromarray((np.array((34, 128, 78)) * (1 - d) + np.array((5, 34, 21)) * d).astype('uint8')).convert('RGBA')
    r = Image.new('RGBA', (W, H)); dr = ImageDraw.Draw(r)
    for k in range(-30, 60): dr.line([(k * 50, 0), (k * 50 - H * .6, H)], fill=(255, 255, 255, 9), width=2)
    b.alpha_composite(r); return b
def ouro(t, f, prof=10):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 30, y1 - y0 + 30
    m = Image.new('L', (w, h)); ImageDraw.Draw(m).text((15 - x0, 15 - y0), t, font=f, fill=255)
    o = Image.new('RGBA', (w + prof + 4, h + prof + 4))
    for i in range(prof, 0, -1):
        k = i / prof; cor = tuple(int(a * (1 - k) + b * k) for a, b in zip((150, 100, 30), (60, 36, 8))) + (255,); o.paste(Image.new('RGBA', (w, h), cor), (int(i * .5), i), m)
    g = np.zeros((h, w, 3)); ys = np.linspace(0, 1, h); stops = [0, .35, .55, .62, 1]
    for c in range(3): g[..., c] = np.interp(ys, stops, [p[c] for p in PAL])[:, None]
    o.paste(Image.fromarray(g.astype('uint8')).convert('RGBA'), (0, 0), m); return o
def branco(t, f, prof=7):
    d0 = ImageDraw.Draw(Image.new('L', (1, 1))); x0, y0, x1, y1 = d0.textbbox((0, 0), t, font=f); w, h = x1 - x0 + 30, y1 - y0 + 30
    m = Image.new('L', (w, h)); ImageDraw.Draw(m).text((15 - x0, 15 - y0), t, font=f, fill=255); o = Image.new('RGBA', (w + prof + 4, h + prof + 4))
    for i in range(prof, 0, -1): o.paste(Image.new('RGBA', (w, h), (130, 150, 140, 255)), (int(i * .4), i), m)
    o.paste(Image.new('RGBA', (w, h), (250, 252, 248, 255)), (0, 0), m); return o
def cola(b, el, cx, cy, ang=0, sh=True, a=130):
    if ang: el = el.rotate(ang, Image.BICUBIC, expand=True)
    x, y = int(cx - el.width / 2), int(cy - el.height / 2)
    if sh: s = Image.new('RGBA', b.size); s.paste((0, 0, 0, a), (x + 10, y + 18), el.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(20)))
    b.alpha_composite(el, (x, y))
def caber(t, f_, tam, larg):
    while ImageDraw.Draw(Image.new('L', (1, 1))).textlength(t, font=f_(tam)) > larg: tam -= 2
    return f_(tam)
def pil(d, cx, cy, t, f, fu, co, px=32, ol=None):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .8, cx + w / 2 + px, cy + f.size * .8), f.size, fill=fu, outline=ol, width=4 if ol else 0); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
def emoji(e, s):
    im = Image.new('RGBA', (140, 140)); ImageDraw.Draw(im).text((70, 70), e, font=EMO, embedded_color=True, anchor='mm'); im = im.crop(im.getbbox()); return im.resize((s, int(s * im.height / im.width)), Image.LANCZOS)
def logo(b, y, larg=260): lg = LOGO.copy(); lg.thumbnail((larg, larg)); b.alpha_composite(lg, ((W - lg.width) // 2, y))
def pag(d, n, H): d.text((W - 50, 60), f'{n}/7', font=F('Bold', 30), fill=MENTA, anchor='rm')
def recorte(im, w, h, fx=.5, fy=.5):
    k = max(w / im.width, h / im.height); im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS); x, y = int((im.width - w) * fx), int((im.height - h) * fy); return im.crop((x, y, x + w, y + h))
def cartao_foto(im, w, h, borda=12, r=34):
    c = recorte(im, w, h); m = Image.new('L', c.size); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255)
    o = Image.new('RGBA', (w + 2 * borda, h + 2 * borda)); ImageDraw.Draw(o).rounded_rectangle((0, 0, w + 2 * borda - 1, h + 2 * borda - 1), r + borda, fill=BR); o.paste(c, (borda, borda), m); return o
def salva(b, nome): b.convert('RGB').save(f'{OUT}/{nome}.jpg', quality=93); print('ok', nome)

# 1 · CAPA (foto da Leila no galpão, Gamma)
def capa(H, rodape='arrasta pro lado  →'):
    b = recorte(CENA, W, H, fx=.12).convert('RGBA')
    g = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(g)
    for y in range(H): gd.line([(0, y), (W, y)], fill=(5, 34, 21, int(255 * min(1, max(0, (y - H * .42) / (H * .33))) * .96)))
    b.alpha_composite(g); d = ImageDraw.Draw(b)
    top = H * .07; lg = LOGO.copy(); lg.thumbnail((230, 230)); b.alpha_composite(lg, (W - lg.width - 50, int(top)))
    pil(d, 230, top + 50, '● NOVO NO LEILÃO NO ZAP', F('Black', 30), VERM, BR, 26)
    y0 = H * .56; cola(b, branco('ARREMATE LOTES', caber('ARREMATE LOTES', AN, 150, 980)), W / 2, y0)
    cola(b, ouro('NO ATACADO.', caber('NO ATACADO.', AN, 190, 980)), W / 2, y0 + 175); d = ImageDraw.Draw(b)
    d.text((W / 2, y0 + 320), 'TVs, geladeiras, notebooks, pneus e muito mais', font=F('Black', 40), fill=BR, anchor='mm')
    d.text((W / 2, y0 + 372), 'em lotes fechados de grandes varejistas', font=F('Bold', 36), fill=MENTA, anchor='mm')
    pil(d, W / 2, H - 90, rodape, F('Black', 34), NEON, VE, 36); return b
salva(capa(1350), '1-capa')

# 2 · O QUE É UM LOTE
b = fundo(1350); d = ImageDraw.Draw(b); pag(d, 2, 1350)
cola(b, branco('COMO ASSIM,', AN(120)), W / 2, 200); cola(b, ouro('LOTE?', AN(170)), W / 2, 350); d = ImageDraw.Draw(b)
d.text((W / 2, 490), 'É um conjunto de produtos', font=F('Black', 46), fill=BR, anchor='mm'); d.text((W / 2, 548), 'que você arremata de uma vez só.', font=F('Black', 46), fill=BR, anchor='mm')
icones = [('📺', 'TVs'), ('💻', 'Notebooks'), ('🛞', 'Pneus'), ('🛋️', 'Móveis'), ('🍳', 'Fogões'), ('🧺', 'Lavadoras')]
for i, (e, t) in enumerate(icones):
    cx = 210 + (i % 3) * 330; cy = 720 + (i // 3) * 250
    d.rounded_rectangle((cx - 140, cy - 100, cx + 140, cy + 110), 36, fill=(255, 255, 255, 235)); b.alpha_composite(emoji(e, 110), (cx - 55, cy - 85)); d = ImageDraw.Draw(b)
    d.text((cx, cy + 70), t, font=F('Black', 36), fill=VE, anchor='mm')
pil(d, W / 2, 1230, '1 lance  ·  vários produtos  ·  entrega na sua casa', F('Black', 36), NEON, VE, 34)
salva(b, '2-o-que-e-lote')

# 3 e 4 · EXEMPLOS REAIS (lotes que passaram no painel nesta semana; valores lidos no site em 30/11)
def exemplo(n, cod, fotos, titulo, itens, loja, lance, nome):
    b = fundo(1350); d = ImageDraw.Draw(b); pag(d, n, 1350)
    pil(d, W / 2, 110, 'PASSOU NO PAINEL ESTA SEMANA', F('Black', 32), VERM, BR, 28)
    cola(b, ouro(titulo, caber(titulo, AN, 120, 980)), W / 2, 235)
    c = cartao_foto(foto(cod, fotos[0]), 620, 560); cola(b, c, 360, 640, -3)
    if len(fotos) > 1: c2 = cartao_foto(foto(cod, fotos[1]), 330, 400); cola(b, c2, 850, 560, 4)
    d = ImageDraw.Draw(b)
    for i, t in enumerate(itens): pil(d, 850, 820 + i * 78, t, F('Black', 30), BR, VE, 24)
    d.rounded_rectangle((70, 1020, 520, 1230), 34, fill=BR); d.text((295, 1070), 'NAS LOJAS, NOVO', font=AN(40), fill=VM, anchor='mm')
    d.text((295, 1160), f'R$ {loja}', font=caber(f'R$ {loja}', AN, 100, 410), fill=VE, anchor='mm'); d.line([(110, 1168), (480, 1150)], fill=VERM, width=8)
    d.rounded_rectangle((560, 1000, 1010, 1250), 40, fill=NEON); d.text((785, 1055), 'LANCE NA VÉSPERA', font=AN(40), fill=VE, anchor='mm')
    d.text((785, 1160), f'R$ {lance}', font=caber(f'R$ {lance}', AN, 120, 420), fill=VE, anchor='mm')
    d.text((W / 2, 1300), 'valores vistos no site em 30/11 · fotos reais do lote · frete à parte', font=F('Medium', 26), fill=(190, 215, 200), anchor='mm')
    salva(b, nome)
exemplo(3, 'LZ-TJ8FG2', (3004, 3001), 'QUASE 20 SMART TVs', ['32" ATÉ 85"', '4K · QLED', 'MINI LED'], '64.472', '6.040', '3-exemplo-tvs')
exemplo(4, 'LZ-X2V79J', (3003, 3004), 'GELADEIRA + LAVA E SECA', ['SIDE BY SIDE', 'LAVADORAS', 'FOGÃO 5 BOCAS'], '40.467', '15.555', '4-exemplo-eletro')

# 5 · POR QUE É DIFERENTE
b = fundo(1350); d = ImageDraw.Draw(b); pag(d, 5, 1350)
cola(b, branco('POR QUE É', AN(130)), W / 2, 190); cola(b, ouro('DIFERENTE?', AN(160)), W / 2, 340); d = ImageDraw.Draw(b)
itens = [('Fotos reais e lista de itens', 'você vê tudo o que vem no lote antes do lance'), ('Preço de mercado de cada item', 'compara o lance com o preço novo nas lojas'),
         ('Seu saldo não fica preso', 'o que não está em lance, você saca ou passa pros leilões'), ('Só paga se o lote for confirmado', 'se não for, o valor volta inteiro'),
         ('Entrega na sua casa', 'frete calculado pelo seu CEP antes de pagar')]
for i, (t, s) in enumerate(itens):
    y = 500 + i * 158; d.rounded_rectangle((70, y - 62, W - 70, y + 62), 30, fill=(255, 255, 255, 240))
    d.ellipse((100, y - 36, 172, y + 36), fill=NEON); d.line([(118, y + 2), (132, y + 18), (156, y - 16)], fill=VE, width=9, joint='curve')
    d.text((200, y - 18), t, font=F('Black', 40), fill=VE, anchor='lm'); d.text((200, y + 26), s, font=F('Bold', 28), fill=VM, anchor='lm')
salva(b, '5-por-que-diferente')

# 6 · PRA QUEM É
b = fundo(1350); d = ImageDraw.Draw(b); pag(d, 6, 1350)
cola(b, branco('PRA QUEM', AN(130)), W / 2, 190); cola(b, ouro('É ISSO?', AN(170)), W / 2, 345); d = ImageDraw.Draw(b)
for i, (e, t, s, cor) in enumerate([('💰', 'RENDA EXTRA', 'revenda no fim de ano', NEON), ('🎄', 'NATAL EM FAMÍLIA', 'presentes pagando bem menos', OURO), ('🏠', 'MONTAR A CASA', 'TV, geladeira e móveis de uma vez', MENTA)]):
    y = 560 + i * 230; d.rounded_rectangle((90, y - 95, W - 90, y + 95), 46, fill=cor); b.alpha_composite(emoji(e, 120), (130, int(y - 60))); d = ImageDraw.Draw(b)
    d.text((290, y - 22), t, font=AN(74), fill=VE, anchor='lm'); d.text((292, y + 48), s, font=F('Bold', 34), fill=VE, anchor='lm')
salva(b, '6-pra-quem-e')

# 7 · CTA
def cta(H, final='LINK NA BIO', sub='toque no link do perfil'):
    b = fundo(H, H * .55); d = ImageDraw.Draw(b); top = (H - 1350) / 2
    if H == 1350: pag(d, 7, H)
    cola(b, branco('ENTRA AGORA', AN(120)), W / 2, top + 190); cola(b, ouro('E DÁ SEU LANCE!', AN(130)), W / 2, top + 335); d = ImageDraw.Draw(b)
    passos = ['Entre no leilaonozap.net', 'Toque em Lucre  ›  Painel do Arrematante', 'Escolha o lote e dê o seu lance']
    for i, t in enumerate(passos):
        y = top + 510 + i * 120; d.ellipse((90, y - 42, 174, y + 42), fill=OURO); d.text((132, y + 2), str(i + 1), font=AN(56), fill=VE, anchor='mm')
        d.text((205, y), t, font=F('Black', 42), fill=BR, anchor='lm')
    pil(d, W / 2, top + 900, 'LOTES NOVOS TODA SEMANA', F('Black', 40), VERM, BR, 36)
    d.rounded_rectangle((150, top + 990, W - 150, top + 1140), 75, fill=NEON, outline=BR, width=5); d.text((W / 2, top + 1066), final, font=AN(92), fill=VE, anchor='mm')
    d.text((W / 2, top + 1195), sub, font=F('Bold', 34), fill=MENTA, anchor='mm')
    lt = LEIL.copy(); lt.thumbnail((250, 280)); b.alpha_composite(lt, (20, int(top + 1350 - lt.height - 10)))
    lg = LOGO.copy(); lg.thumbnail((210, 210)); b.alpha_composite(lg, (W - lg.width - 50, int(top + 1350 - lg.height - 40))); return b
salva(cta(1350), '7-cta')

# STORIES (1080x1920) e VENDEDORES
salva(capa(1920, 'toque no link  ↓'), 'STORY-1-capa'); salva(cta(1920, 'LINK AQUI  ↓', 'toque no link do story'), 'STORY-2-cta')
salva(capa(1350, 'o link está na mensagem  ↓'), 'VENDEDORES-capa-feed'); salva(cta(1920, 'LINK NA MENSAGEM', 'é só tocar no link que eu te mandei'), 'VENDEDORES-status')

# CAPA v2 (pedido da Natália 01/12): FOTOS REAIS dos lotes na capa, no lugar da cena de IA.
# Só fotos já conferidas sem etiqueta/nome do fornecedor: TVs 3004/3001, eletro 3003, notebooks 3001.
def capa_real(H, rodape='arrasta pro lado  →'):
    b = fundo(H); hf = int(H * .60); g = 8
    m = [(('LZ-TJ8FG2', 3004), (0, 0, 640, hf // 2 + 60)), (('LZ-X2V79J', 3003), (640 + g, 0, W, hf // 2 + 60)),
         (('LZ-DEEA4S', 3001), (0, hf // 2 + 60 + g, 430, hf)), (('LZ-TJ8FG2', 3001), (430 + g, hf // 2 + 60 + g, W, hf))]
    for (c, n), (x0, y0, x1, y1) in m: b.paste(recorte(foto(c, n), x1 - x0, y1 - y0, fy=.45), (x0, y0))
    gr = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(gr)
    for y in range(H): gd.line([(0, y), (W, y)], fill=(5, 34, 21, int(255 * min(1, max(0, (y - hf * .72) / (hf * .30))))))
    for y in range(160): gd.line([(0, y), (W, y)], fill=(5, 34, 21, int(150 * (1 - y / 160))))
    b.alpha_composite(gr); d = ImageDraw.Draw(b)
    lg = LOGO.copy(); lg.thumbnail((220, 220)); b.alpha_composite(lg, (W - lg.width - 40, 30))
    pil(d, 250, 72, '📸 FOTOS REAIS DOS LOTES'.replace('📸 ', '● '), F('Black', 30), VERM, BR, 26)
    y0 = hf + (H - hf) * .14
    cola(b, branco('ARREMATE LOTES', caber('ARREMATE LOTES', AN, 150, 980)), W / 2, y0)
    cola(b, ouro('NO ATACADO.', caber('NO ATACADO.', AN, 180, 980)), W / 2, y0 + 165); d = ImageDraw.Draw(b)
    d.text((W / 2, y0 + 295), 'TVs, geladeiras, notebooks e muito mais', font=F('Black', 40), fill=BR, anchor='mm')
    d.text((W / 2, y0 + 345), 'lotes fechados de grandes varejistas', font=F('Bold', 34), fill=MENTA, anchor='mm')
    pil(d, W / 2, H - 70, rodape, F('Black', 34), NEON, VE, 36); return b
salva(capa_real(1350), '1-capa'); salva(capa_real(1920, 'toque no link  ↓'), 'STORY-1-capa'); salva(capa_real(1350, 'o link está na mensagem  ↓'), 'VENDEDORES-capa-feed')
