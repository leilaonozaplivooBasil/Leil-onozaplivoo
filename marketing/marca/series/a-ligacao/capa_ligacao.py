# Série "A LIGAÇÃO" (25/11): molde de capa. Conceito: a tela de "chamada recebida" do Leilão no Zap.
# Sem rosto e sem nome do cliente (só com autorização escrita). Conteúdo entre y 260 e 1660 (grade do perfil).
# Uso: python3 capa_ligacao.py <ep> <foto_produto> "<produto>" "<preço>" "<frase do cliente>" <saida.jpg>
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
MK = '/home/user/Leil-onozaplivoo/marketing'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (226, 52, 52)
def fundo():
    y, x = np.mgrid[0:H, 0:W]; d = np.clip(np.hypot(x - W / 2, y - 760) / 1150, 0, 1)[..., None]
    b = Image.fromarray((np.array((36, 128, 78)) * (1 - d) + np.array((6, 42, 26)) * d).astype('uint8')).convert('RGBA')
    l = Image.new('RGBA', (W, H)); dl = ImageDraw.Draw(l)
    for r in (240, 330, 420, 510):   # ondas de "tocando"
        dl.ellipse((W / 2 - r, 760 - r, W / 2 + r, 760 + r), outline=(63, 208, 126, int(120 - r / 6)), width=6)
    b.alpha_composite(l.filter(ImageFilter.GaussianBlur(2))); return b
def foto(path, cx):
    im = Image.open(path).convert('RGBA'); g = np.array(im.convert('L')); ys, xs = np.where(g < 245)
    if len(xs): im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    im.thumbnail((cx, cx)); return im
def capa(ep, prod, nome, preco, frase, saida):
    b = fundo(); d = ImageDraw.Draw(b)
    # marca da série
    d.rounded_rectangle((W / 2 - 250, 270, W / 2 + 250, 350), 40, fill=VERM); d.ellipse((W / 2 - 220, 297, W / 2 - 194, 323), fill=BR)
    d.text((W / 2 + 14, 310), f'A LIGAÇÃO · EP. {int(ep):02d}', font=F('Black', 44), fill=BR, anchor='mm')
    # tela de chamada recebida
    c = Image.new('RGBA', (640, 760), (0, 0, 0, 0)); dc = ImageDraw.Draw(c); dc.rounded_rectangle((0, 0, 639, 759), 70, fill=(12, 34, 22, 245)); dc.rounded_rectangle((0, 0, 639, 759), 70, outline=(63, 208, 126, 255), width=4)
    dc.text((320, 70), 'chamada de vídeo', font=F('Medium', 32), fill=MENTA, anchor='mm')
    ic = Image.open(f'{MK}/marca/kit-logos/3-icone-sem-fundo.png').convert('RGBA'); ic.thumbnail((200, 200)); dc.ellipse((200, 110, 440, 350), fill=(30, 108, 66)); c.alpha_composite(ic, (320 - ic.width // 2, 230 - ic.height // 2))
    dc = ImageDraw.Draw(c); dc.text((320, 410), 'Leilão no Zap', font=F('Black', 58), fill=BR, anchor='mm'); dc.text((320, 470), 'está ligando…', font=F('Bold', 38), fill=NEON, anchor='mm')
    for x, cor, sim in ((170, VERM, '✕'), (470, (46, 190, 100), '✓')):
        dc.ellipse((x - 70, 560, x + 70, 700), fill=cor); dc.text((x, 630), sim, font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 70), fill=BR, anchor='mm')
    s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 120), (int(W / 2 - 320) + 10, 400 + 20), c.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(20))); b.alpha_composite(c, (int(W / 2 - 320), 400))
    # produto arrematado
    p = Image.new('RGBA', (900, 300), (0, 0, 0, 0)); dp = ImageDraw.Draw(p); dp.rounded_rectangle((0, 0, 899, 299), 44, fill=BR)
    im = foto(prod, 240); p.alpha_composite(im, (40 + (240 - im.width) // 2, 30 + (240 - im.height) // 2)); dp = ImageDraw.Draw(p)
    dp.text((320, 70), 'ARREMATOU', font=F('Black', 36), fill=VM, anchor='lm'); dp.text((320, 140), nome, font=F('Black', 56), fill=VE, anchor='lm'); dp.text((320, 225), preco, font=F('Black', 84), fill=VE, anchor='lm')
    p = p.rotate(-2, Image.BICUBIC, expand=True); s = Image.new('RGBA', (W, H)); s.paste((0, 0, 0, 110), (100, 1220), p.split()[3]); b.alpha_composite(s.filter(ImageFilter.GaussianBlur(16))); b.alpha_composite(p, (W // 2 - p.width // 2, 1200))
    d = ImageDraw.Draw(b); d.text((W / 2 + 5, 1585 + 6), f'"{frase}"', font=F('Black', 86), fill=(4, 30, 18), anchor='mm'); d.text((W / 2, 1585), f'"{frase}"', font=F('Black', 86), fill=NEON, anchor='mm')
    b.convert('RGB').save(saida, quality=94)
if __name__ == '__main__': capa(*sys.argv[1:7])
