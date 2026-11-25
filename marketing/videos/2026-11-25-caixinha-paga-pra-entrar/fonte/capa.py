# Capa do Reels: frame sorrindo, conteúdo só entre y 260 e 1660 (área da grade), nada sobre o rosto.
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); S = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/caixa'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
VE, NEON, BR = (10, 61, 38), (63, 208, 126), (255, 255, 255)
subprocess.run(f'ffmpeg -v error -y -ss 2.5 -i {S}/v1.mov -frames:v 1 -vf scale=1080:1920 {S}/capa_src.jpg', shell=True, check=True)
b = Image.open(f'{S}/capa_src.jpg').convert('RGBA'); W, H = b.size
g = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(g)
for y in range(1050, H): d.line((0, y, W, y), fill=(10, 61, 38, int(min(235, (y - 1050) * 0.55))))
b.alpha_composite(g); d = ImageDraw.Draw(b)
def pil(cx, cy, t, f, fu, co, px=34):
    w = d.textlength(t, font=f); d.rounded_rectangle((cx - w / 2 - px, cy - f.size * .85, cx + w / 2 + px, cy + f.size * .85), f.size, fill=fu); d.text((cx, cy), t, font=f, fill=co, anchor='mm')
pil(W / 2, 1230, 'CAIXINHA DE PERGUNTAS', F('Black', 40), NEON, VE)
for i, t in enumerate(['PRECISA PAGAR', 'PRA ENTRAR?']):
    d.text((W / 2 + 5, 1360 + i * 120 + 7), t, font=F('Black', 112), fill=VE, anchor='mm'); d.text((W / 2, 1360 + i * 120), t, font=F('Black', 112), fill=BR if i == 0 else NEON, anchor='mm')
b.convert('RGB').save(f'{OUT}/CAPA-caixinha-precisa-pagar.jpg', quality=94)
b.crop((0, 240, 1080, 1680)).convert('RGB').save(f'{S}/capa_grade.jpg', quality=90); print('ok')
