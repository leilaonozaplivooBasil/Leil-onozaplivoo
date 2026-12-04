# POST 1 (04/12) — só a CARGA FECHADA de R$ 97 mil (compre agora). Um vídeo, uma oferta: nada de leilão aqui.
# Fala da Leila (voz oficial, boca sincronizada, ~24 s). Números da lista oficial do lote LZ-KWNCJ8 (site e banco):
# 93 guarda-roupas, 373 peças, R$ 199.862 nas lojas, R$ 97.000 a carga. Local: RJ (o que o site mostra).
# NÃO usamos "chegou agora no galpão do Recreio" nem o vídeo de descarga: aquela gravação é de outra carga e as fotos deste lote
# são de catálogo. Endereço de retirada e "só CNPJ" não foram confirmados: ficam de fora até o dono confirmar.
import os, json, subprocess
BASE = '/home/user/Leil-onozaplivoo/marketing/videos/2026-12-04-leila-cnpj/fonte/montar.py'
_meu = os.path.abspath(__file__); _previa = os.environ.get('PREVIA', '')
__file__ = BASE; os.environ['PREVIA'] = '1'; exec(open(BASE).read()); __file__ = _meu; os.environ['PREVIA'] = _previa
AQ = '/home/user/Leil-onozaplivoo/marketing/videos/2026-12-04-post1-carga-97mil/fonte'; OUT = os.path.dirname(AQ); C = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/cnpj'
LEAD = 0.3; DUR = 23.9; TOT = LEAD + DUR + 2.2
LP, DP = leila_frames('leila_p1')
SL3 = Image.open('/home/user/Leil-onozaplivoo/marketing/semana-2026-11-30/carrossel-93-guarda-roupas/3-e-ainda-vem-mais.jpg').convert('RGB')
LEG1 = [(0.1, 2.5, '*93 guarda-roupas* numa carga só!'), (2.5, 6.0, 'e ainda vem *cozinha, mesa, cômoda, rack…*'), (6.0, 8.1, '*373 peças*'),
        (8.1, 9.7, 'Agora presta atenção *na conta:*'), (9.7, 13.55, 'nas lojas passa de *R$ 199 mil*'), (13.55, 16.35, 'aqui sai inteira por *R$ 97 mil*'),
        (16.35, 17.5, '*Menos da metade!*'), (17.5, 20.4, 'Uma carga só: *quem fechar primeiro leva*'), (20.4, 99, 'Chama no WhatsApp: *LOTE 97 MIL*')]
def leg(b, ta):
    for a, z, tx in LEG1:
        if a <= ta < z:
            d = ImageDraw.Draw(b); f = F('Black', 48)
            while d.textlength(tx.replace('*', ''), font=f) > 960: f = F('Black', f.size - 2)
            w = d.textlength(tx.replace('*', ''), font=f) + 64; d.rounded_rectangle((W / 2 - w / 2, 1745, W / 2 + w / 2, 1845), 30, fill=VE + (240,), outline=NEON, width=4); rich(d, W / 2, 1795, tx, f); return
def topo_leila(b, ta):
    g = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(g)
    for y in range(620): gd.line([(0, y), (W, y)], fill=(5, 34, 21, int(215 * (1 - y / 620))))
    b.alpha_composite(g)
def quadro(t):
    ta = t - LEAD
    if 2.5 <= ta < 8.1:  # o site (a carga no ar) e o que vem nela
        b = BG.copy()
        if ta < 4.3:  # imagem real do nosso galpão (bastidores), placa do caminhão borrada
            D_ = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/real/desc'; fs = sorted(os.listdir(D_)); i = min(len(fs) - 1, int((ta - 2.5) * 30))
            b = Image.open(f'{D_}/{fs[i]}').convert('RGBA'); g = Image.new('RGBA', (W, H)); gd = ImageDraw.Draw(g)
            for y in range(520): gd.line([(0, y), (W, y)], fill=(5, 34, 21, int(200 * (1 - y / 520))))
            b.alpha_composite(g); topo(b, 'BASTIDORES DO', 'NOSSO GALPÃO', ta - 2.5)
        elif ta < 6.0:
            k = (ta - 4.3) / 1.7; i = int(round(182 + 30 * k)); cola(b, celular(fr('g6', i), 740, 1290), W / 2, 1075); topo(b, 'NO SITE AGORA:', 'COMPRE AGORA', ta - 4.3)
        else:
            u = ta - 6.0; a = SL3.resize((900, 1125), Image.LANCZOS); mk = Image.new('L', a.size); ImageDraw.Draw(mk).rounded_rectangle((0, 0, 899, 1124), 40, fill=255)
            c = Image.new('RGBA', a.size); c.paste(a, (0, 0), mk); cola(b, c, W / 2, 1040, esc=.92 + .08 * ease(u / .3)); topo(b, 'E AINDA VEM:', '373 PEÇAS', u)
        d = ImageDraw.Draw(b); d.text((W / 2, 1720), 'itens de devolução e com avaria · vendidos no estado', font=F('Bold', 24), fill=MENTA, anchor='mm')
        leg(b, ta); return b
    if ta >= 20.4:  # tela verde de chamada (a voz da Leila continua)
        u = ta - 20.4; b = BG.copy()
        cola(b, branco_txt('CHAMA NO', AN(140)), W / 2, 330, esc=max(.01, mola(u))); cola(b, ouro_txt('WHATSAPP', AN(170)), W / 2, 500)
        d = ImageDraw.Draw(b); d.rounded_rectangle((110, 640, W - 110, 800), 80, fill=NEON, outline=BR, width=5); d.text((W / 2, 720), '(21) 97190-4261', font=AN(96), fill=VE, anchor='mm')
        d.text((W / 2, 880), 'e escreve:', font=F('Black', 46), fill=BR, anchor='mm')
        cola(b, pill_img('LOTE 97 MIL', AN(90), OURO, VE, 46), W / 2, 1010, -2, esc=max(.01, mola(u - .4)))
        d = ImageDraw.Draw(b); d.text((W / 2, 1170), 'o gerente te manda a lista completa', font=F('Black', 40), fill=MENTA, anchor='mm')
        cola(b, pill_img('UMA CARGA SÓ · QUEM FECHAR PRIMEIRO LEVA', F('Black', 34), VERM, BR), W / 2, 1290); d = ImageDraw.Draw(b)
        d.text((W / 2, 1400), 'carga no RJ · itens de devolução e com avaria, vendidos no estado', font=F('Bold', 26), fill=MENTA, anchor='mm')
        b.alpha_composite(LOGO, ((W - LOGO.width) // 2, 1520)); leg(b, ta); return b
    b = leila(LP, DP, max(0, ta)); topo_leila(b, ta)
    if ta < 2.5:
        sx = 12 * np.sin(ta * 60) * (1 - ease(ta / .5)) if ta < .5 else 0
        cola(b, ouro_txt('93', AN(260)), W / 2 + sx, 230, esc=max(.01, mola(ta - .1))); cola(b, branco_txt('GUARDA-ROUPAS', AN(110)), W / 2 + sx, 420, esc=max(.01, mola(ta - .7)))
        if ta > 1.4: cola(b, pill_img('NUMA CARGA SÓ', AN(60), VERM, BR), W / 2, 540, -2, esc=max(.01, mola(ta - 1.4)))
    elif ta < 17.5:
        if ta > 9.7:
            s = Image.new('RGBA', (900, 150)); d = ImageDraw.Draw(s); d.rounded_rectangle((0, 0, 899, 149), 34, fill=BR)
            d.text((40, 75), 'NAS LOJAS', font=AN(52), fill=VM, anchor='lm'); d.text((860, 75), 'R$ 199.862', font=AN(80), fill=VE, anchor='rm')
            if ta > 13.55: k = ease((ta - 13.55) / .2); d.line([(440, 95), (440 + 420 * k, 55)], fill=VERM, width=10)
            cola(b, s, W / 2, 180, -1, esc=max(.01, mola(ta - 9.7)))
        if ta > 13.55:
            s = Image.new('RGBA', (900, 190)); d = ImageDraw.Draw(s); d.rounded_rectangle((0, 0, 899, 189), 40, fill=OURO, outline=BR, width=6)
            d.text((40, 95), 'AQUI', font=AN(60), fill=VE, anchor='lm'); d.text((860, 95), 'R$ 97 MIL', font=AN(110), fill=VE, anchor='rm'); cola(b, s, W / 2, 380, 1, esc=max(.01, mola(ta - 13.55)))
        if ta > 16.35: cola(b, pill_img('MENOS DA METADE!', AN(80), NEON, VE), W / 2, 1560, -2, esc=max(.01, mola(ta - 16.35)))
        if ta < 9.7 and ta > 8.1: cola(b, branco_txt('PRESTA ATENÇÃO', AN(100)), W / 2, 200, esc=max(.01, mola(ta - 8.1))); cola(b, ouro_txt('NA CONTA', AN(130)), W / 2, 340)
    else:
        cola(b, branco_txt('UMA CARGA SÓ', AN(120)), W / 2, 210, esc=max(.01, mola(ta - 17.5))); cola(b, ouro_txt('QUEM FECHAR', AN(110)), W / 2, 350); cola(b, ouro_txt('PRIMEIRO LEVA', AN(110)), W / 2, 470)
    leg(b, ta); return b
if not os.environ.get('PREVIA'):
    n = int(TOT * FPS)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', f'{C}/v1.mp4'], stdin=subprocess.PIPE)
    for i in range(n): enc.stdin.write(quadro(i / FPS).convert('RGB').tobytes())
    enc.stdin.close(); enc.wait()
    TR = '/home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3'
    fc = (f'[1:a]adelay={int(LEAD * 1000)}|{int(LEAD * 1000)},volume=1.5,asplit=2[voz][sc];[2:a]volume=0.25,afade=t=in:d=0.3,afade=t=out:st={TOT - 1.0:.2f}:d=1.0[m];'
          f'[m][sc]sidechaincompress=threshold=0.02:ratio=10:attack=12:release=400[md];[voz][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
    subprocess.run(f'ffmpeg -v error -y -i {C}/v1.mp4 -i {C}/leila_p1.mp4 -stream_loop -1 -i {TR} -filter_complex "{fc}" -map 0:v -map "[a]" -t {TOT:.2f} -c:v copy -c:a aac -b:a 192k -movflags +faststart "{OUT}/VIDEO-post1-carga-97mil.mp4"', shell=True, check=True)
    print('ok', round(TOT, 1))
