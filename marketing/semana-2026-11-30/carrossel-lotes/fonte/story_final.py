# Último story: "CLICA AQUI E PARTICIPE AGORA" com espaço livre para a figurinha de link.
exec(open('carrossel.py').read().split('\n# 1 · CAPA')[0])
H = 1920; b = fundo(H, H * .5)
fs = [('LZ-TJ8FG2', 3004), ('LZ-X2V79J', 3003), ('LZ-DEEA4S', 3001)]
for i, (c, n) in enumerate(fs): cola(b, cartao_foto(foto(c, n), 300, 300, 10, 26), 200 + i * 340, 400, (-5, 3, -3)[i])
logo(b, 110, 240); d = ImageDraw.Draw(b)
cola(b, branco('CLICA AQUI', AN(190)), W / 2, 760)
cola(b, ouro('E PARTICIPE', AN(165)), W / 2, 950); cola(b, ouro('AGORA!', AN(200)), W / 2, 1150); d = ImageDraw.Draw(b)
for k in range(3):  # setas para baixo
    y = 1300 + k * 45; d.polygon([(W / 2 - 50, y), (W / 2 + 50, y), (W / 2, y + 40)], fill=(*NEON, 255 - k * 60))
d.rounded_rectangle((190, 1470, W - 190, 1630), 80, outline=BR, width=6)
d.text((W / 2, 1550), 'cole o link aqui', font=F('Bold', 34), fill=(255, 255, 255, 120), anchor='mm')
pil(d, W / 2, 1760, 'LOTES NOVOS TODA SEMANA', F('Black', 36), VERM, BR, 34)
salva(b, 'STORY-8-clica-aqui')
# versão sem a marcação "cole o link aqui"
b2 = Image.open(f'{OUT}/STORY-8-clica-aqui.jpg')
