# Stories (1080x1920) do carrossel quiz do palete: cada tela vira um cartão no fundo verde, com uma chamada embaixo.
# O último ganha espaço livre para a figurinha de link (WhatsApp), com seta.
import os
CAR = '/home/user/Leil-onozaplivoo/marketing/semana-2026-11-30/carrossel-lotes/fonte/carrossel.py'
_meu = os.path.abspath(__file__); __file__ = CAR; exec(open(CAR).read().split('\n# 1 · CAPA')[0]); __file__ = _meu
OUT = os.path.dirname(os.path.dirname(_meu)); H = 1920
TELAS = [('1-capa-quanto-voce-pagaria', 'responde na caixinha: quanto você pagaria?', 1),
         ('2-o-que-tem-dentro', 'olha o que tem dentro  →', 0), ('3-so-os-3-mais-caros', 'só esses 3 já dão R$ 4.565  →', 0),
         ('4-a-conta-das-lojas', 'e quanto tá o lance?  →', 0), ('5-a-resposta', 'acertou? fecha sábado às 15h!', 0), ('6-abasteca-sua-loja', None, 2)]
for i, (nome, chamada, extra) in enumerate(TELAS, 1):
    s = Image.open(f'{OUT}/{nome}.jpg').convert('RGBA')
    if i > 1: s.paste(s.crop((926, 25, 930, 95)).resize((150, 70)).filter(ImageFilter.GaussianBlur(3)), (930, 25))   # tira o "n/6"
    larg = 980 if extra == 0 else 800;  # REGRA (Natália 03/12): story com figurinha = arte mais alta e menor, espaço livre longe da lixeira
    s = s.resize((larg, int(1350 * larg / W)), Image.LANCZOS)
    m = Image.new('L', s.size); ImageDraw.Draw(m).rounded_rectangle((0, 0, s.width - 1, s.height - 1), 44, fill=255); c = Image.new('RGBA', s.size); c.paste(s, (0, 0), m)
    b = fundo(H); logo(b, 50 if extra else 70, 190 if extra else 220)
    cy = 960 if extra == 0 else 700; cola(b, c, W / 2, cy, a=160); d = ImageDraw.Draw(b)
    if extra == 0: pil(d, W / 2, 1790, chamada, F('Black', 36), NEON, VE, 38)
    elif extra == 1:  # espaço para a caixinha de pergunta
        pil(d, W / 2, 1250, chamada, F('Black', 34), OURO, VE, 32); d.polygon([(W / 2 - 40, 1305), (W / 2 + 40, 1305), (W / 2, 1350)], fill=NEON)
    else:  # espaço para a figurinha de link do WhatsApp
        pil(d, W / 2, 1250, 'toque no link e fale com a gente', F('Black', 34), NEON, VE, 32); d.polygon([(W / 2 - 40, 1305), (W / 2 + 40, 1305), (W / 2, 1350)], fill=NEON)
    salva(b, f'STORY-{i}-{nome[2:]}')
