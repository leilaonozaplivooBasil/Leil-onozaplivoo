# Telas 2 a 6 do carrossel em formato story (1080x1920): a tela vira um cartão no fundo verde da marca.
exec(open('carrossel.py').read().split('\n# 1 · CAPA')[0])
from PIL import Image
for n, nome, chamada in [(2, '2-o-que-e-lote', 'SEGURA AÍ QUE TEM MAIS  →'), (3, '3-exemplo-tvs', 'OLHA ESSE AQUI  →'), (4, '4-exemplo-eletro', 'E TEM MAIS  →'),
                         (5, '5-por-que-diferente', 'VEJA PRA QUEM É  →'), (6, '6-pra-quem-e', 'COMO ENTRAR  →')]:
    s = Image.open(f'{OUT}/{nome}.jpg').convert('RGBA')
    s.paste(s.crop((926, 20, 930, 100)).resize((150, 80)).filter(ImageFilter.GaussianBlur(3)), (930, 20))  # tira o "n/7"
    k = 980 / W; s = s.resize((980, int(1350 * k)), Image.LANCZOS)
    m = Image.new('L', s.size); ImageDraw.Draw(m).rounded_rectangle((0, 0, s.width - 1, s.height - 1), 44, fill=255); c = Image.new('RGBA', s.size); c.paste(s, (0, 0), m)
    b = fundo(1920); cola(b, c, W / 2, 960, a=160); d = ImageDraw.Draw(b)
    logo(b, 95, 250); pil(d, W / 2, 1790, chamada, F('Black', 36), NEON, VE, 38)
    salva(b, f'STORY-{n}-{nome[2:]}')
