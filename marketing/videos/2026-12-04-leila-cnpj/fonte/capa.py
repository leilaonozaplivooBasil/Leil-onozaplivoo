# Capa do Reels CNPJ: "TEM CNPJ? 2 JEITOS DE COMPRAR ESTOQUE" — leilão x compre agora, bem explícito.
# Tudo dentro da área que aparece na grade do perfil (3:4 central: y 240..1680, largura de texto até 880 px).
import os
CAR = '/home/user/Leil-onozaplivoo/marketing/semana-2026-11-30/carrossel-lotes/fonte/carrossel.py'
_meu = os.path.abspath(__file__); __file__ = CAR; exec(open(CAR).read().split('\n# 1 · CAPA')[0]); __file__ = _meu
OUT = os.path.dirname(os.path.dirname(_meu)); C = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/cnpj'
H = 1920
leila = Image.open(f'{C}/leila-galpao.png').convert('RGB')
b = fundo(H); L = recorte(leila, W, H, fy=.35).convert('RGBA'); m = Image.new('L', L.size, 255); md = ImageDraw.Draw(m)
for y in range(300): md.line([(0, y), (W, y)], fill=int(255 * y / 300))
b.paste(L, (0, 420), m); g = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(g)
for y in range(H):
    a = max(0, (y - 1250) / 350); gd.line([(0, y), (W, y)], fill=(5, 34, 21, int(225 * min(1, a))))
b.alpha_composite(g); d = ImageDraw.Draw(b)
pil(d, W / 2, 300, 'LOJISTA, ATENÇÃO!', AN(64), VERM, BR, 40)
cola(b, branco('2 JEITOS DE', AN(120)), W / 2, 430); cola(b, ouro('COMPRAR ESTOQUE', caber('COMPRAR ESTOQUE', AN, 130, 880)), W / 2, 565)
for x, t1, t2, cor, ang in [(330, 'LEILÃO', 'dá lance · paga menos', OURO, -3), (750, 'COMPRE AGORA', 'preço fixo · leva já', NEON, 3)]:
    s = Image.new('RGBA', (400, 230)); sd = ImageDraw.Draw(s); sd.rounded_rectangle((0, 0, 399, 229), 40, fill=cor, outline=BR, width=6)
    sd.text((200, 85), t1, font=caber(t1, AN, 76, 360), fill=VE, anchor='mm'); sd.text((200, 170), t2, font=F('Black', 32), fill=VE, anchor='mm'); cola(b, s, x, 1360, ang)
d = ImageDraw.Draw(b); pil(d, W / 2, 1560, 'amanhã · 15 lotes em leilão a partir das 15h', F('Black', 36), BR, VE, 30)
b.convert('RGB').save(f'{OUT}/CAPA-leila-cnpj.jpg', quality=93); print('ok')
