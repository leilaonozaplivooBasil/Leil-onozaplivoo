# Versão de 40s (pedido da Natália 01/12): voz acelerada (1,17x), sem "fica tranquilo" e sem "o maior risco…",
# final novo: "liga pro executivo que te mandou esse vídeo, seu gerente de conta; não espera as 8: entra e deposita 1 hora antes".
# Parte do site gravada como uso real: toca no lote no Painel do Arrematante -> passa as fotos -> toca no lance.
# As fotos do lote na tela recebem por cima a versão com a folha do fornecedor borrada.
import json
exec(open(__file__.replace('montar_40s.py', 'montar.py')).read().split('\ndef quadro(t):')[0])
G = f'{SP}/g'; META = json.load(open(f'{G}/meta.json')); NAR = f'{SP}/voz40.wav'; K = 1.17; DUR = 39.97; TOT = LEAD + DUR + 0.8
FOTN = {'3001': FOT[0], '3002': FOT[1], '3003': FOT[2]}
LEG = [(0.2, 1.1, '*ATENÇÃO!*'), (1.3, 5.55, 'Hoje, às *8 da noite*, tem lote sendo leiloado'), (5.55, 8.2, 'mais de *100 pares de tênis!*'),
       (8.2, 13.62, 'avaliados em média em *R$ 374* nas lojas'), (13.62, 17.0, 'e o lance pra levar o *lote inteiro*'), (17.0, 19.52, 'sai por uns *R$ 122 o par!*'),
       (19.52, 21.0, 'Você não tá *entendendo?!*'), (21.0, 25.72, 'É a sua oportunidade de *renda extra*'), (25.72, 28.25, 'ou *presentear a família* no Natal!'),
       (28.25, 29.22, 'E o *risco?*'), (29.22, 32.13, 'Se *não arrematar*…'), (32.13, 34.1, 'seu saldo *não fica parado*'), (34.1, 36.1, '*Saca quando quiser!*'),
       (36.1, 39.05, 'Liga *AGORA* pro executivo que te mandou o vídeo'), (39.05, 40.4, 'seu *gerente de conta!*'), (40.4, 42.1, 'Não espera as *8 da noite*'),
       (42.1, 44.86, 'entra no site e *deposita 1 hora antes!*'), (44.86, 99, 'Abraços do *leiloeiro!*')]
def tela(i, u):
    m = META[i]; im = Image.open(f'{G}/{m["f"]}').convert('RGB'); S = im.width / 390
    for r in m['im']:
        x, y, w, h = [int(v * S) for v in (r['x'], r['y'], r['w'], r['h'])]; src = FOTN.get(r['n'])
        if src is None or w < 5 or h < 5: continue
        k = max(w / src.width, h / src.height); s = src.resize((int(src.width * k) + 1, int(src.height * k) + 1), Image.LANCZOS)
        s = s.crop(((s.width - w) // 2, (s.height - h) // 2, (s.width - w) // 2 + w, (s.height - h) // 2 + h))
        mk = Image.new('L', (w, h)); ImageDraw.Draw(mk).rounded_rectangle((0, 0, w - 1, h - 1), int(12 * S), fill=255); im.paste(s, (x, y), mk)
    if m['tap']:
        d = ImageDraw.Draw(im, 'RGBA'); cx, cy = m['tap']['x'] * S, m['tap']['y'] * S; e = ease(u / .35); rr = 40 + 90 * e
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=(255, 255, 255, int(230 * (1 - e))), width=12); d.ellipse((cx - 42, cy - 42, cx + 42, cy + 42), fill=(255, 255, 255, 170))
    return im
# trechos da gravação (frames) por tempo da narração
REC_SEG = [(21.0, 23.6, 0, 5), (23.6, 29.4, 6, 21), (29.4, 32.4, 22, 35), (32.4, 36.1, 36, 45)]
def quadro(t):
    ta = (t - LEAD) * K
    if ta < 1.15:
        b = (BGR if int(ta * 8) % 2 == 0 else BG).copy(); e = ease(ta / .2); sx = 14 * np.sin(ta * 60) * (1 - ease(ta / .9))
        cola(b, emoji('⚠️', 220), W / 2 + sx, 640, esc=.6 + .4 * e); cola(b, branco_txt('ATENÇÃO!', AN(190)), W / 2 + sx, 930, esc=.5 + .5 * e)
        legenda(b, ta); return b
    b = BG.copy()
    if ta < 21.0:
        pilha(b, ta)
        if ta < 8.2:
            cola(b, ouro_txt('HOJE · 20H', AN(150)), W / 2, 250 - 40 * (1 - ease((ta - 1.3) / .3)), alfa=ease((ta - 1.3) / .3))
            if ta > 5.55: e = ease((ta - 5.55) / .25); cola(b, branco_txt('+100 PARES', AN(170)), W / 2, 470, esc=1.4 - .4 * e, alfa=e); cola(b, branco_txt('DE TÊNIS', AN(110), MENTA), W / 2, 620, alfa=e)
            leiloeiro(b, ta, W / 2, 1180, 520)
        elif ta < 19.52:
            cola(b, branco_txt('LOTE COM +100 PARES', AN(80)), W / 2, 170); e1 = ease((ta - 9.6) / .35)
            if ta > 9.6:
                cola(b, ET1, W / 2 - 40 * (1 - e1), 520 - 300 * (1 - e1), -6 * e1, alfa=e1)
                if ta > 17.0: d = ImageDraw.Draw(b); k = ease((ta - 17.0) / .2); d.line([(W / 2 - 250, 590), (W / 2 - 250 + 500 * k, 470)], fill=VERM, width=16)
            if ta > 13.62: e = ease((ta - 13.62) / .3); cola(b, branco_txt('LANCE PRO LOTE INTEIRO', AN(66), MENTA), W / 2, 748, alfa=e)
            if ta > 17.0:
                e2 = ease((ta - 17.0) / .18); cola(b, ET2, W / 2 + 60, 1000, 5, esc=1.5 - .5 * e2, alfa=e2)
                d = ImageDraw.Draw(b); f = F('Black', 36); tx = 'lance atual: R$ 12.163 pelo lote todo'; w = d.textlength(tx, font=f) + 50
                d.rounded_rectangle((W / 2 - w / 2, 1205, W / 2 + w / 2, 1277), 36, fill=VE + (245,)); d.text((W / 2, 1241), tx, font=f, fill=BR, anchor='mm')
            leiloeiro(b, ta, 170, 1450, 300)
        else:
            u = ta - 19.52; sx = 16 * np.sin(u * 50) * (1 - ease(u / .8))
            cola(b, branco_txt('VOCÊ NÃO TÁ', AN(130)), W / 2 + sx, 560, esc=1.3 - .3 * ease(u / .2)); cola(b, ouro_txt('ENTENDENDO?!', AN(150)), W / 2 + sx, 740, esc=1.3 - .3 * ease((u - .3) / .2), alfa=ease((u - .3) / .1))
            cola(b, emoji('🤯', 200), W / 2, 980); leiloeiro(b, ta, 170, 1450, 300)
    elif ta < 36.1:
        a, z, i0, i1 = next(s for s in REC_SEG if s[0] <= ta < s[1]); k = (ta - a) / (z - a); i = int(round(i0 + (i1 - i0) * k))
        j = i;
        while j > 0 and META[j - 1]['tap'] == META[i]['tap'] and META[i]['tap']: j -= 1
        u = (i - j) / 3.0 if META[i]['tap'] else 0
        cola(b, celular(tela(i, u), 740, 1290), W / 2 + 70, 1075)
        if ta < 25.72: tit, u0 = ('RENDA EXTRA', 'NO FIM DE ANO'), 21.0
        elif ta < 28.25: tit, u0 = ('PRESENTE', 'DE NATAL!'), 25.72
        elif ta < 29.22: tit, u0 = ('E O', 'RISCO?'), 28.25
        elif ta < 34.1: tit, u0 = ('SEU SALDO', 'NÃO FICA PARADO'), 29.22
        else: tit, u0 = ('SACA QUANDO', 'QUISER!'), 34.1
        topo(b, *tit, ta - u0)
        d = ImageDraw.Draw(b); d.text((W / 2, 1735), 'produtos de devolução · vendidos no estado em que estão', font=F('Bold', 24), fill=MENTA, anchor='mm')
        leiloeiro(b, ta, 140, 1500, 240)
    elif ta < 44.86:
        u = ta - 36.1
        if ta < 40.4:
            sx = 10 * np.sin(u * 40) * (u < 1.0)
            cola(b, branco_txt('LIGA AGORA', AN(170)), W / 2 + sx, 330, esc=1.2 - .2 * ease(u / .2)); cola(b, ouro_txt('PRO SEU EXECUTIVO', AN(118)), W / 2 + sx, 520)
            r = 1 + .08 * np.sin(u * 18); ImageDraw.Draw(b).ellipse((W / 2 - 190, 670, W / 2 + 190, 1050), fill=NEON); cola(b, emoji('📞', 260), W / 2 + 14 * np.sin(u * 30), 860, 12 * np.sin(u * 25), esc=r)
            d = ImageDraw.Draw(b); [d.arc((W / 2 - 200 - 40 * k, 660 - 40 * k, W / 2 + 200 + 40 * k, 1060 + 40 * k), 300, 340, fill=NEON, width=10) for k in range(3) if int(u * 4) % 3 >= k]
            if ta > 39.05: selo(b, 'SEU GERENTE DE CONTA', W / 2, 1190, -2, .9 * (1.3 - .3 * ease((ta - 39.05) / .2)))
        else:
            v = ta - 40.4; cola(b, branco_txt('NÃO ESPERA', AN(150)), W / 2, 320, esc=1.2 - .2 * ease(v / .2)); cola(b, ouro_txt('AS 20H!', AN(170)), W / 2, 500)
            cola(b, emoji('⏰', 240), W / 2 + 10 * np.sin(v * 40), 790, 8 * np.sin(v * 30))
            if ta > 42.1:
                e = ease((ta - 42.1) / .2); cola(b, branco_txt('ENTRA E DEPOSITA', AN(96)), W / 2, 1020, alfa=e); cola(b, ouro_txt('1 HORA ANTES', AN(120)), W / 2, 1150, esc=1.3 - .3 * e, alfa=e)
        leiloeiro(b, ta, 180, 1460, 300)
    else:
        u = ta - 44.86; leiloeiro(b, ta, W / 2, 1020, 640)
        cola(b, branco_txt('ABRAÇOS DO', AN(100)), W / 2, 260, alfa=ease(u / .3)); cola(b, ouro_txt('LEILOEIRO!', AN(140)), W / 2, 400, alfa=ease(u / .3))
        b.alpha_composite(LOGO, ((W - LOGO.width) // 2, 1560))
    legenda(b, ta); return b
if __name__ == '__main__' and not os.environ.get('PREVIA'):
    n = int(TOT * FPS)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', f'{SP}/v40.mp4'], stdin=subprocess.PIPE)
    for i in range(n): enc.stdin.write(quadro(i / FPS).convert('RGB').tobytes())
    enc.stdin.close(); enc.wait()
    TR = '/home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3'
    fc = (f'[1:a]adelay={int(LEAD * 1000)}|{int(LEAD * 1000)},volume=1.5,asplit=2[voz][sc];[2:a]volume=0.4,afade=t=in:d=0.3,afade=t=out:st={TOT - 1.0:.2f}:d=1.0[m];'
          f'[m][sc]sidechaincompress=threshold=0.02:ratio=10:attack=12:release=400[md];[voz][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
    subprocess.run(f'ffmpeg -v error -y -i {SP}/v40.mp4 -i {NAR} -stream_loop -1 -i {TR} -filter_complex "{fc}" -map 0:v -map "[a]" -t {TOT:.2f} -c:v copy -c:a aac -b:a 192k -movflags +faststart "{OUT}/LOTE-TENIS-hoje-20h-leiloeiro-40s.mp4"', shell=True, check=True)
    quadro(LEAD + 18.5 / K).convert('RGB').save(f'{OUT}/CAPA-lote-tenis.jpg', quality=93)
    print('ok', round(TOT, 1))
