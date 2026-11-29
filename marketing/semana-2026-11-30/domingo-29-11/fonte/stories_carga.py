# Stories de domingo 29/11 ligados ao vídeo do feed "CHEGOU CARGA NOVA": (1) carga nova + caixinha [stories.py],
# (2) "adivinha o que chegou?" + enquete, (3) o caminho da mercadoria (galpão → leilão → sua casa), (4) "vídeo novo no feed".
import os, subprocess, numpy as np
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stories.py')).read().split('# 1 · CARGA NOVA')[0])
V = f'{MK}/videos/2026-11-25-chegou-carga-nova/CHEGOU-CARGA-NOVA.mp4'; TMP = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/ipc'
def quadro(t, blur=0):
    p = f'{TMP}/q{t}.jpg'; subprocess.run(f'ffmpeg -v error -y -ss {t} -i {V} -frames:v 1 -vf "crop=720:1280:180:0,scale=1080:1920" {p}', shell=True, check=True)
    im = Image.open(p).convert('RGBA'); return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im
def veu(b, a0=230, a1=110):
    g = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(g)
    for y in range(H): gd.line([(0, y), (W, y)], fill=VE + (int(a0 - (a0 - a1) * np.sin(np.pi * y / H)),))
    b.alpha_composite(g)

# 2 · ADIVINHA O QUE CHEGOU? (galpão desfocado + "?" gigante + enquete)
b = quadro(9, 14); veu(b, 235, 150); d = ImageDraw.Draw(b)
pil(d, W / 2, 300, '● DIRETO DO GALPÃO', F('Black', 40), VERM, BR)
d.text((W / 2, 440), 'ADIVINHA', font=F('Black', 120), fill=BR, anchor='mm'); d.text((W / 2, 560), 'O QUE CHEGOU?', font=F('Black', 100), fill=NEON, anchor='mm')
cola(b, ouro('?', F('Black', 520)), W / 2, 930, -8, sh=False); d = ImageDraw.Draw(b)
d.text((W / 2, 1240), 'tem caixa de todo tamanho…', font=F('Bold', 46), fill=MENTA, anchor='mm')
d.rounded_rectangle((170, 1340, W - 170, 1460), 30, outline=MENTA, width=5); d.text((W / 2, 1400), 'enquete: MÓVEIS ou ELETRO?', font=F('Bold', 36), fill=MENTA, anchor='mm')
d.text((W / 2, 1530), 'a resposta tá no vídeo do feed 👀'.replace(' 👀', ''), font=F('Black', 40), fill=BR, anchor='mm')
logo(b, 1680); salva(b, 'STORY-2-adivinha-o-que-chegou')

ENT = f'{TMP}/entrega.jpg'; subprocess.run(f'ffmpeg -v error -y -ss 3.6 -i /tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/iphone3630/sdr.mp4 -frames:v 1 -vf scale=1080:1920 {ENT}', shell=True, check=True)
# 3 · O CAMINHO DA MERCADORIA (fotos reais do galpão em 3 etapas)
b = fundo(); d = ImageDraw.Draw(b)
cola(b, ouro('DO GALPÃO', F('Black', 120)), W / 2, 310, sh=False); cola(b, ouro('PRA SUA CASA', F('Black', 110)), W / 2, 440, sh=False)
d = ImageDraw.Draw(b)
etapas = [(8, '1', 'CHEGA NO GALPÃO', 'a carga nova desce do caminhão'), (6, '2', 'VAI PRO LEILÃO', 'quem decide o preço é o lance'), (20, '3', 'CHEGA NA SUA CASA', 'lacrado, com nota fiscal')]
for k, (t, n, tt, sub) in enumerate(etapas):
    y = 600 + k * 330; ft = (Image.open(ENT).convert('RGBA').resize((300, 533)).crop((0, 40, 300, 330)) if k == 2 else quadro(t).resize((300, 533)).crop((0, 110, 300, 400)))
    m = Image.new('L', ft.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, ft.width - 1, ft.height - 1), 28, fill=255)
    card = Image.new('RGBA', (900, 300), (0, 0, 0, 0)); dc = ImageDraw.Draw(card); dc.rounded_rectangle((0, 0, 899, 299), 36, fill=BR)
    card.paste(ft, (5, 5), m); dc.ellipse((250, 20, 320, 90), fill=VERM); dc.text((285, 55), n, font=F('Black', 44), fill=BR, anchor='mm')
    dc.text((340, 120), tt, font=F('Black', 48), fill=VE, anchor='lm'); dc.text((340, 185), sub, font=F('Bold', 32), fill=VM, anchor='lm')
    cola(b, card, W / 2, y + 150, 0)
    if k < 2: d = ImageDraw.Draw(b); d.polygon([(W / 2 - 22, y + 310), (W / 2 + 22, y + 310), (W / 2, y + 335)], fill=NEON)
d = ImageDraw.Draw(b); pil(d, W / 2, 1640, 'é assim todo leilão', F('Black', 44), NEON, VE, 40)
logo(b, 1720); salva(b, 'STORY-3-do-galpao-pra-sua-casa')

# 4 · VÍDEO NOVO NO FEED (celular com o quadro do vídeo + botão de play)
b = fundo((40, 150, 90), (6, 46, 28), 900); d = ImageDraw.Draw(b)
pil(d, W / 2, 290, '● POST NOVO NO FEED', F('Black', 40), VERM, BR)
d.text((W / 2, 410), 'VOCÊ JÁ VIU', font=F('Black', 100), fill=BR, anchor='mm'); d.text((W / 2, 520), 'A CARGA NOVA?', font=F('Black', 100), fill=NEON, anchor='mm')
tela = quadro(2).resize((540, 960)); cel = Image.new('RGBA', (600, 1020), (0, 0, 0, 0)); dc = ImageDraw.Draw(cel)
dc.rounded_rectangle((0, 0, 599, 1019), 70, fill=(20, 28, 24)); mk = Image.new('L', (540, 960), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, 539, 959), 46, fill=255)
cel.paste(tela, (30, 30), mk); dc.rounded_rectangle((230, 48, 370, 78), 15, fill=(20, 28, 24))
dc.ellipse((220, 430, 380, 590), fill=(255, 255, 255, 230)); dc.polygon([(280, 470), (280, 550), (345, 510)], fill=VE)
cola(b, cel, W / 2, 1110, -4)
d = ImageDraw.Draw(b); pil(d, W / 2, 1700, 'toca no post e dá o play ▶', F('Black', 46), BR, VE, 40)
salva(b, 'STORY-4-video-novo-no-feed')
