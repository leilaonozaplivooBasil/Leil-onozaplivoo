# Stories de segunda 30/11 (semana "Quem faz o Leilão no Zap"): caixinha "pergunta pra equipe" e PCX "faltam 5 dias".
# Reaproveita os ajudantes de ../../domingo-29-11/fonte/stories.py. Espaço livre para a figurinha do Instagram (sem caixa desenhada).
import os
D = os.path.dirname(os.path.abspath(__file__))
exec(open(f'{D}/../../domingo-29-11/fonte/stories.py').read().split('# 1 · CARGA NOVA')[0])
OUT = os.path.dirname(D)
# 1 · CAIXINHA: pergunta pra equipe
b = fundo(); d = ImageDraw.Draw(b)
pil(d, W / 2, 300, '● SEMANA DE QUEM FAZ O LEILÃO', F('Black', 38), VERM, BR)
cola(b, ouro('PERGUNTA', F('Black', 140)), W / 2, 470, sh=False); cola(b, ouro('PRA EQUIPE', F('Black', 120)), W / 2, 620, sh=False)
d = ImageDraw.Draw(b)
for i, t in enumerate(['logística', 'tecnologia', 'financeiro', 'marketing']):
    pil(d, 210 + (i % 2) * 660, 770 + (i // 2) * 90, t, F('Black', 38), BR, VE, 30)
d.text((W / 2, 980), 'A gente responde aqui nos stories', font=F('Bold', 44), fill=MENTA, anchor='mm')
d.polygon([(W / 2 - 30, 1040), (W / 2 + 30, 1040), (W / 2, 1080)], fill=NEON)
logo(b, 1660); salva(b, 'STORY-caixinha-pergunta-pra-equipe')
