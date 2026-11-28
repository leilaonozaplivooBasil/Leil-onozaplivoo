# Vídeo curto do feed (28/11): "HOJE TEM LEILÃO DE iPHONE — esses aqui já encontraram dono".
# Elisama ("é golpe?") → Murilo (17 Pro Max lacrado) → presente da filha → Elisama ("18 Pro Max") → cartão final.
# Brutos sem legenda: ep03/proxy.mp4 e iphone3630/sdr.mp4. O clipe do Murilo tem legenda antiga: zoom 1.4 pelo alto esconde.
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from selo_hoje import adesivo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = f'{os.path.dirname(AQ)}/ja-tem-dono'; os.makedirs(OUT, exist_ok=True)
MK = '/home/user/Leil-onozaplivoo/marketing'; SP = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad'
T = f'{SP}/jtd'; os.makedirs(T, exist_ok=True)
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON, VERM = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126), (226, 52, 52)
SFX = f'{MK}/videos/leila-chegou-iphone/sfx'; TRILHA = '/home/user/leilonozap/public/sala/trilha-ultimo-minuto.mp3'
def sh(c): subprocess.run(c, shell=True, check=True)
LOGO = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); LOGO.thumbnail((250, 96))

ELI, PAI, MUR = f'{SP}/ep03/proxy.mp4', f'{SP}/iphone3630/sdr.mp4', f'{MK}/videos/2026-11-03-encontrou-dono/cortes-limpos/5-iphone-murilo.mp4'
ZOOM = 'scale=1512:2688,crop=1080:1920:216:0'
# (fonte, início, fim, filtro extra, selo do topo, legendas [(ini, fim, texto)] no tempo do trecho)
SEG = [(ELI, 7.69, 12.0, '', 'iPHONE 18 PRO MAX', [(0, 2.9, 'É DE VERDADE? É *GOLPE?*'), (3.2, 4.31, 'NÃO É GOLPE, *GENTE!*')]),
       (MUR, 0.0, 4.0, ZOOM, 'iPHONE 17 PRO MAX', [(0, 2.3, 'TUDO *LACRADO*, CERTINHO'), (2.3, 4.0, 'E FOI O *17 PRO MAX!*')]),
       (PAI, 3.3, 6.3, '', 'VIROU PRESENTE DA FILHA', [(0, 3.0, 'ACABEI DE *ARREMATAR* UM iPHONE')]),
       (PAI, 19.0, 21.7, '', 'VIROU PRESENTE DA FILHA', [(0, 2.7, 'AÍ, FILHA, *PRA VOCÊ!*')]),
       (ELI, 34.0, 36.3, '', 'iPHONE 18 PRO MAX', [(0, 2.3, 'É DE ÚLTIMA EDIÇÃO, UM *18 PRO MAX*')])]
CARD = 3.6
SITE = 'site' in sys.argv  # versão sem data para o site (sem abertura 'HOJE' e sem cartão final)
STATUS = 'status' in sys.argv  # versão do status do WhatsApp: pede pra responder o status

def png(n, f):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); f(ImageDraw.Draw(im), im); im.save(f'{T}/{n}.png'); return f'{T}/{n}.png'
def sombra(im, box, r, a=110, b=18):
    s = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(s).rounded_rectangle(box, r, fill=(0, 30, 15, a)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(b)))
def rich(d, x, y, txt, f, c1=BR, c2=NEON):  # *palavra* em neon, centralizado em x
    partes = txt.split('*'); w = sum(d.textlength(p, font=f) for p in partes); cx = x - w / 2
    for i, p in enumerate(partes): d.text((cx, y), p, font=f, fill=c2 if i % 2 else c1, anchor='ls'); cx += d.textlength(p, font=f)
def quebra(txt, f, d, mx=880):
    pal, ln = txt.split(' '), ['']
    for p in pal:
        t = (ln[-1] + ' ' + p).strip()
        if d.textlength(t.replace('*', ''), font=f) > mx and ln[-1]: ln.append(p)
        else: ln[-1] = t
    # mantém marcação *…* fechada em cada linha
    out, aberto = [], False
    for l in ln:
        l2 = ('*' if aberto else '') + l; aberto = l2.count('*') % 2 == 1
        out.append(l2 + ('*' if aberto else ''))
    return out

def legenda(txt):
    def f(d, im):
        fo = F('Black', 66); ls = quebra(txt, fo, d); lh = 80; h = lh * len(ls) + 50
        y0 = 1600 - h // 2; wmax = max(d.textlength(l.replace('*', ''), font=fo) for l in ls) + 80
        box = (W / 2 - wmax / 2, y0, W / 2 + wmax / 2, y0 + h); sombra(im, box, 34); d = ImageDraw.Draw(im)
        d.rounded_rectangle(box, 34, fill=VE + (238,), outline=NEON + (255,), width=4)
        for i, l in enumerate(ls): rich(d, W / 2, y0 + 25 + lh * (i + 1) - 18, l, fo)
    return f

def selo(txt, gancho):
    def f(d, im):
        if gancho:  # abertura: título grande
            adesivo(im, W / 2, 330, 240, -5); d = ImageDraw.Draw(im)
            box = (90, 515, W - 90, 605); sombra(im, box, 40); d = ImageDraw.Draw(im)
            d.rounded_rectangle(box, 40, fill=VE + (240,), outline=NEON + (255,), width=5)
            d.text((W / 2, 560), 'TEM LEILÃO DE iPHONE', font=F('Black', 68), fill=BR, anchor='mm')
            box2 = (210, 2000, W - 210, 2070); d.rounded_rectangle(box2, 39, fill=MENTA)
            d.text((W / 2, 640), 'esses aqui já encontraram dono', font=F('Black', 42), fill=BR, anchor='mm', stroke_width=5, stroke_fill=VE)
            return
        im.alpha_composite(LOGO, (W // 2 - LOGO.width // 2, 150))
        fo = F('Black', 44); tw = d.textlength(txt, font=fo); bw = tw + 150
        box = (W / 2 - bw / 2, 270, W / 2 + bw / 2, 362); sombra(im, box, 46)
        d = ImageDraw.Draw(im); d.rounded_rectangle(box, 46, fill=BR)
        d.ellipse((box[0] + 18, 287, box[0] + 76, 345), fill=VM)
        d.line([(box[0] + 33, 316), (box[0] + 44, 328), (box[0] + 63, 302)], fill=BR, width=8, joint='curve')
        d.text((box[0] + 96, 316), txt, font=fo, fill=VE, anchor='lm')
        d.text((W / 2, 400), 'JÁ TEM DONO', font=F('Black', 34), fill=BR, anchor='mm', stroke_width=3, stroke_fill=VE)
    return f

# 1) trechos com arte por cima
lista = []
for i, (src, a, b, vf, sl, legs) in enumerate(SEG):
    d = b - a; ent = f'-ss {a} -t {d:.3f} -i {src} '; fc = f'[0:v]{vf + "," if vf else ""}fps=30,format=yuv420p,eq=saturation=1.08:contrast=1.03[b0];'; k = 1; u = 'b0'
    camadas = []
    if i == 0 and not SITE: camadas.append((png(f's{i}g', selo('', True)), 0, 2.6)); camadas.append((png(f's{i}', selo(sl, False)), 2.6, d))
    else: camadas.append((png(f's{i}', selo(sl, False)), 0, d))
    for j, (la, lb, tx) in enumerate(legs): camadas.append((png(f'l{i}_{j}', legenda(tx)), la, min(lb, d)))
    for p, ta, tb in camadas:
        ent += f'-loop 1 -framerate 30 -t {d:.3f} -i {p} '
        fc += f"[{u}][{k}:v]overlay=0:0:enable='between(t,{ta},{tb - 0.001:.3f})'[b{k}];"; u = f'b{k}'; k += 1
    af = f'afade=t=in:d=0.03,afade=t=out:st={d - 0.05:.3f}:d=0.05,highpass=f=80,loudnorm=I=-15:TP=-1.5'
    sh(f'ffmpeg -nostdin -v error -y {ent} -filter_complex "{fc}[0:a]{af},aresample=48000[a]" -map "[{u}]" -map "[a]" -t {d:.3f} '
       f'-c:v libx264 -preset veryfast -crf 16 -c:a pcm_s16le -ac 2 {T}/seg{i}.mov'); lista.append(f'{T}/seg{i}.mov')

# 2) cartão final
def cartao(d, im):
    for y in range(H):
        k = y / H; d.line([(0, y), (W, y)], fill=tuple(int(VM[c] * (1 - k) + VE[c] * k) for c in range(3)) + (255,))
    im.alpha_composite(LOGO, (W // 2 - LOGO.width // 2, 200)); d = ImageDraw.Draw(im)
    d.text((W / 2, 440), '4', font=F('Black', 330), fill=NEON, anchor='mm')
    d.text((W / 2, 650), 'iPHONES JÁ', font=F('Black', 96), fill=BR, anchor='mm')
    d.text((W / 2, 755), 'TÊM DONO', font=F('Black', 96), fill=BR, anchor='mm')
    box = (110, 850, W - 110, 940); d.rounded_rectangle(box, 50, fill=MENTA)
    d.text((W / 2, 895), 'o próximo pode ser o seu', font=F('Bold', 50), fill=VE, anchor='mm')
    box = (90, 1240, W - 90, 1520); sombra(im, box, 40, 140); d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, 40, fill=BR)
    d.text((W / 2, 1335), 'iPHONE 18 PRO MAX', font=F('Black', 74), fill=VE, anchor='mm')
    d.text((W / 2, 1415), 'ao vivo no Leilão no Zap', font=F('Bold', 46), fill=VM, anchor='mm')
    d.text((W / 2, 1480), 'quem decide o preço é o seu lance', font=F('Bold', 38), fill=VE, anchor='mm')
    adesivo(im, W / 2, 1105, 170, -5); d = ImageDraw.Draw(im)
    if STATUS:
        box = (90, 1560, W - 90, 1690); d.rounded_rectangle(box, 36, fill=NEON)
        d.text((W / 2, 1605), 'RESPONDE AQUI: EU QUERO', font=F('Black', 52), fill=VE, anchor='mm')
        d.text((W / 2, 1655), 'que a gente te manda o link do leilão', font=F('Bold', 34), fill=VE, anchor='mm')
    else: d.text((W / 2, 1600), 'segue @leilaonozapoficial', font=F('Bold', 42), fill=MENTA, anchor='mm')
c = png('cartao', cartao)
sh(f'ffmpeg -nostdin -v error -y -loop 1 -framerate 30 -t {CARD} -i {c} -f lavfi -t {CARD} -i anullsrc=r=48000:cl=stereo '
   f'-vf "format=yuv420p,zoompan=z=\'1+0.04*on/{int(CARD * 30)}\':d=1:s=1080x1920:fps=30" -c:v libx264 -preset veryfast -crf 16 -c:a pcm_s16le {T}/card.mov')
lista.append(f'{T}/card.mov')
open(f'{T}/l.txt', 'w').write(''.join(f"file '{p}'\n" for p in lista))
sh(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i {T}/l.txt -c copy {T}/base.mov')

# 3) som: falas + trilha abaixando quando falam + whoosh nos cortes + martelo no cartão
durs = [b - a for _, a, b, *_ in SEG]; cortes, t = [], 0
for x in durs: t += x; cortes.append(t)
TT = t + CARD
wh = ''.join(f'[{3 + i}:a]adelay={int((ct - 0.12) * 1000)}|{int((ct - 0.12) * 1000)},volume=0.55[w{i}];' for i, ct in enumerate(cortes[:-1]))
ent = f'-i {T}/base.mov -stream_loop -1 -ss 8 -i {TRILHA} -i {SFX}/martelo.mp3 ' + ''.join(f'-i {SFX}/whoosh.mp3 ' for _ in cortes[:-1])
mi = ''.join(f'[w{i}]' for i in range(len(cortes) - 1))
fc = (f'[0:a]asplit=2[voz][sc];[1:a]atrim=0:{TT:.2f},volume=0.55,afade=t=out:st={TT - 0.8:.2f}:d=0.8[m];'
      f'[m][sc]sidechaincompress=threshold=0.02:ratio=10:attack=12:release=400[md];'
      f'[2:a]adelay={int(cortes[-1] * 1000 + 150)}|{int(cortes[-1] * 1000 + 150)},volume=0.9[mt];{wh}'
      f'[voz][md][mt]{mi}amix=inputs={3 + len(cortes) - 1}:normalize=0,alimiter=limit=0.95[a]')
fin = f'{OUT}/JA-TEM-DONO-hoje-leilao-iphone{"-STATUS-whatsapp" if STATUS else "-SITE-sem-data" if SITE else ""}.mp4'
sh(f'ffmpeg -nostdin -v error -y {ent} -filter_complex "{fc}" -map 0:v -map "[a]" -t {TT:.2f} -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p '
   f'-c:a aac -b:a 192k -movflags +faststart "{fin}"')
print(fin, round(TT, 2))
