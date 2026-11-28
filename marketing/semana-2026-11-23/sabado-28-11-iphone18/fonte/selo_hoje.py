# Adesivo grande "HOJE" (vermelho, inclinado) + "ÀS 20H" — usado na capa, na abertura e no final do vídeo "já tem dono"
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
VERM, BR, VE = (226, 52, 52), (255, 255, 255), (10, 61, 38)
def adesivo(im, cx, cy, tam=230, ang=-5, hora='ÀS 20H'):
    f = F('Black', tam); d0 = ImageDraw.Draw(im)
    l, t, r, b = d0.textbbox((0, 0), 'HOJE', font=f); tw, th = r - l, b - t
    px, py = int(tam * 0.22), int(tam * 0.16); bw, bh = tw + 2 * px, th + 2 * py
    fh = F('Black', int(tam * 0.3)); hw = d0.textlength(hora, font=fh) + tam * 0.3; hh = tam * 0.46
    Wc, Hc = int(bw + 80), int(bh + hh + 80)
    c = Image.new('RGBA', (Wc, Hc), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    x0, y0 = 40, 30
    d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), int(tam * 0.16), fill=VERM, outline=BR, width=max(6, tam // 30))
    d.text((x0 + px - l, y0 + py - t), 'HOJE', font=f, fill=BR)
    hx0 = x0 + bw - hw - tam * 0.1; hy0 = y0 + bh - hh * 0.35
    d.rounded_rectangle((hx0, hy0, hx0 + hw, hy0 + hh), int(hh / 2), fill=BR, outline=VERM, width=max(4, tam // 45))
    d.text((hx0 + hw / 2, hy0 + hh / 2), hora, font=fh, fill=VE, anchor='mm')
    c = c.rotate(-ang if False else ang, resample=Image.BICUBIC, expand=True)
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); sh.putalpha(c.getchannel('A').point(lambda a: int(a * 0.45)))
    sh = Image.merge('RGBA', (*[Image.new('L', c.size, 20)] * 3, sh.getchannel('A'))).filter(ImageFilter.GaussianBlur(14))
    im.alpha_composite(sh, (int(cx - c.width / 2), int(cy - c.height / 2 + 12)))
    im.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))
    return c.size
