# 4 stories (02/12) ligados ao vídeo do feed "Bastidores com o Ribeiro". Fotos tiradas das gravações originais do galpão.
# Espaços livres marcados para as figurinhas do Instagram (enquete, caixinha, emoji deslizante), com seta.
import os
CAR = '/home/user/Leil-onozaplivoo/marketing/semana-2026-11-30/carrossel-lotes/fonte/carrossel.py'
_meu = os.path.abspath(__file__); __file__ = CAR; exec(open(CAR).read().split('\n# 1 · CAPA')[0]); __file__ = _meu
OUT = os.path.dirname(os.path.dirname(_meu)); B = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/bast'
fo = lambda n: Image.open(f'{B}/{n}.jpg').convert('RGB'); H = 1920
def espaco(b, y0, y1, txt): pass  # 02/12: sem tracejado (a figurinha não cobria as linhas); fica só o espaço limpo
def seta(b, x, y):
    d = ImageDraw.Draw(b); d.polygon([(x - 40, y), (x + 40, y), (x, y + 46)], fill=NEON)

# 1 · quem embala o seu pedido? (enquete)
b = fundo(H); logo(b, 80, 220)
cola(b, branco('VOCÊ SABE', AN(120)), W / 2, 290); cola(b, branco('QUEM EMBALA', AN(120)), W / 2, 420); cola(b, ouro('O SEU PEDIDO?', AN(140)), W / 2, 570)
cola(b, cartao_foto(fo('rib'), 620, 740, 14, 40), W / 2, 1080, -3)
pil(ImageDraw.Draw(b), W / 2, 1480, 'vídeo novo no feed mostra tudo 👇'.replace(' 👇', ''), F('Black', 36), VERM, BR, 30)
seta(b, W / 2, 1545); espaco(b, 1610, 1830, 'cole aqui a enquete: "Conhece o Ribeiro?"')
salva(b, 'STORY-1-quem-embala')

# 2 · do galpão até a sua casa (4 etapas)
b = fundo(H); logo(b, 80, 220)
cola(b, branco('DO GALPÃO', AN(130)), W / 2, 290); cola(b, ouro('ATÉ A SUA CASA', AN(130)), W / 2, 430)
et = [('chega', '1 · A CARGA CHEGA', .6), ('descarga', '2 · DESCARGA', .5), ('embala', '3 · EMBALAGEM', .5), ('pronto', '4 · PRONTO PRA SAIR', .5)]
for i, (n, t, fx) in enumerate(et):
    cx = 290 + (i % 2) * 500; cy = 790 + (i // 2) * 560
    c = cartao_foto(recorte(fo(n), 440, 440, fx=fx), 420, 420, 10, 30); cola(b, c, cx, cy, (-3, 3, 2, -2)[i])
    pil(ImageDraw.Draw(b), cx, cy + 250, t, F('Black', 30), NEON, VE, 24)
pil(ImageDraw.Draw(b), W / 2, 1720, 'tudo isso no vídeo novo do feed', F('Black', 38), BR, VE, 34)
salva(b, 'STORY-2-do-galpao-ate-voce')

# 3 · papel por fora, pra chegar inteiro (emoji deslizante)
b = fundo(H); logo(b, 80, 220)
cola(b, branco('PAPEL POR FORA,', AN(120)), W / 2, 290); cola(b, ouro('PRA CHEGAR INTEIRO', AN(118)), W / 2, 430)
cola(b, cartao_foto(fo('embala'), 680, 700, 14, 40), W / 2, 900, 2)
d = ImageDraw.Draw(b); d.text((W / 2, 1330), 'cada pedido é embalado à mão', font=F('Black', 44), fill=BR, anchor='mm'); d.text((W / 2, 1390), 'aqui no galpão do Leilão no Zap', font=F('Bold', 36), fill=MENTA, anchor='mm')
seta(b, W / 2, 1470); espaco(b, 1540, 1780, 'cole o emoji deslizante 📦 "Ama receber encomenda?"'.replace(' 📦', ''))
salva(b, 'STORY-3-embalado-a-mao')

# 4 · vídeo novo no feed (02/12: redistribuído, espaço livre embaixo para a figurinha de link)
b = fundo(H); logo(b, 70, 200)
pil(ImageDraw.Draw(b), W / 2, 250, '● VÍDEO NOVO NO FEED', F('Black', 38), VERM, BR, 32)
cola(b, cartao_foto(fo('pronto'), 540, 680, 14, 40), W / 2, 700, -2)
b.alpha_composite(emoji('▶️', 130), (W // 2 - 65, 640))
cola(b, branco('BASTIDORES', AN(120)), W / 2, 1150); cola(b, ouro('COM O RIBEIRO', AN(112)), W / 2, 1275)
d = ImageDraw.Draw(b); d.text((W / 2, 1380), 'você arremata, a gente entrega', font=F('Black', 40), fill=BR, anchor='mm')
pil(d, W / 2, 1475, 'toque no link e assista', F('Black', 36), NEON, VE, 32); seta(b, W / 2, 1530)
salva(b, 'STORY-4-video-no-feed')
