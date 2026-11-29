# Capa do Reels "CHEGOU CARGA NOVA" (feed 29/11): galpão real ao fundo, título dourado dentro da área da grade (y 300–1620).
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stories_carga.py')).read().split('# 2 · ADIVINHA')[0])
b = quadro(13, 2); veu(b, 200, 90); d = ImageDraw.Draw(b)
pil(d, W / 2, 420, '● DIRETO DO GALPÃO', F('Black', 44), VERM, BR)
cola(b, ouro('CHEGOU', F('Black', 190)), W / 2, 620, sh=False); cola(b, ouro('CARGA NOVA', F('Black', 150)), W / 2, 800, sh=False)
d = ImageDraw.Draw(b); pil(d, W / 2, 1450, 'final de ano chegando… rô, rô, rô!', F('Black', 44), BR, VE, 40)
logo(b, 1520); b.convert('RGB').save(f'{MK}/videos/2026-11-25-chegou-carga-nova/CAPA-chegou-carga-nova.jpg', quality=94); print('ok')
