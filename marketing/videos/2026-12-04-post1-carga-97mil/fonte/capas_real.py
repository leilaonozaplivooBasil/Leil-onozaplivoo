# Capas v2 (04/12): foto real do galpão, texto mínimo, sem faixa vermelha e sem caixa amarela.
import sys; sys.argv = ['x', 'none']; exec(open('montar_real.py').read())
def capa(foto, linhas, saida, fy=.45):
    im = Image.open(foto).convert('RGB'); k = max(W / im.width, H / im.height); im = im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS)
    x, y = (im.width - W) // 2, int((im.height - H) * fy); b = im.crop((x, y, x + W, y + H)).convert('RGBA')
    g = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(g)
    for yy in range(900): gd.line([(0, yy), (W, yy)], fill=(0, 0, 0, int(160 * (1 - yy / 900))))
    b.alpha_composite(g)
    for t, f, y, cor in linhas: sombra_txt(b, t, f, W / 2, y, cor)
    sombra_txt(b, 'foto real do nosso galpão', F('Bold', 30), W / 2, 1640, (235, 235, 235)); b.convert('RGB').save(saida, quality=93)
capa(f'{S}/real/up-desc.jpg', [('93', AN(300), 400, OURO), ('GUARDA-ROUPAS', AN(130), 620, BR), ('373 PEÇAS · R$ 97 MIL', AN(90), 760, BR)], f'{V}/2026-12-04-post1-carga-97mil/CAPA-post1-carga-97mil.jpg', .4)
capa(f'{S}/real/up-pal.jpg', [('AMANHÃ, SÁBADO', AN(120), 380, BR), ('15H', AN(240), 580, OURO), ('15 LOTES', AN(140), 790, BR), ('LANCES A PARTIR DE R$ 2.241', AN(76), 930, BR)], f'{V}/2026-12-04-post2-leilao-sabado/CAPA-post2-leilao-sabado.jpg', .5)
print('ok')
