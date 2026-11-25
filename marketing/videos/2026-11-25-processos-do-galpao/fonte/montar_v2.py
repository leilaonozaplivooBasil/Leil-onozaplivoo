# v2 "Os bastidores do galpão" com o RIBEIRO guiando (vídeos IMG_5965–5972, 4K HDR do iPhone → convertido para cor normal).
# Abre com o Ribeiro se apresentando ("responsável pela logística"), mostra a carga, a descarga, a conferência, a EMBALAGEM
# (proteção, caixa, papel, fita, etiqueta) e o carregamento. Sem a placa da loja vizinha.
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
G = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/galpao'; R = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/ribeiro'
T = f'{R}/tmp'; os.makedirs(T, exist_ok=True)
MUS = f'{MK}/videos/2026-11-03-quem-posta-e-a-gente/fonte/trilha-A-tropical-house.mp3'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126)
def sh(c): subprocess.run(c, shell=True, check=True)
HDR = 'zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,'
# (arquivo, início, fim, velocidade, voz, hdr, etapa, [legendas no tempo do clipe JÁ acelerado], áudio de outro arquivo (arq, início) ou None)
CL = [(f'{R}/r5972.mov', 0.0, 10.7, 1, True, True, '', [(0.0, 4.4, 'E quem embala o seu pedido no galpão'), (4.4, 7.2, 'é o Ribeiro, responsável pela logística!'), (7.5, 10.7, 'Isso aí, Ribeiro! Leilão no Zap! Bora!')], None),
      (f'{G}/v1.mp4', 27.5, 32.0, 1, False, False, '1 · A CARGA CHEGA', [], None),
      (f'{G}/v2.mp4', 44.0, 54.8, 1, True, False, '2 · DESCARGA', [(0.0, 4.0, '"Tá tudo bem aí, gente?"'), (4.0, 7.0, '"Não acaba nunca!"'), (7.0, 10.8, '"A gente pensa que tá acabando…"')], (f'{G}/v4.mp4', 2.3)),
      (f'{G}/v5.mp4', 0.0, 7.6, 1, True, False, '', [(0.1, 3.4, 'Aí, rapaziada! O Ribeiro tá se amarrando'), (3.4, 4.4, 'em carregar madeira!'), (4.4, 7.6, 'É o melhor lote que ele já pegou!')], None),
      (f'{G}/v7.mp4', 0.5, 8.5, 1, True, False, '3 · CONFERÊNCIA', [(0.1, 8.0, 'Isso é Leilão no Zap: levando a mercadoria pra vocês!')], None),
      (f'{R}/r5965.mov', 2.0, 10.0, 2, False, True, '4 · EMBALAGEM', [(0, 4, 'primeiro, a proteção')], None),
      (f'{R}/r5965.mov', 62.0, 70.0, 2, False, True, '4 · EMBALAGEM', [(0, 4, 'depois, a caixa certa')], None),
      (f'{R}/r5967.mov', 28.0, 38.0, 2, False, True, '4 · EMBALAGEM', [(0, 5, 'papel por fora, pra chegar inteiro')], None),
      (f'{R}/r5968.mov', 9.0, 15.0, 2, False, True, '4 · EMBALAGEM', [(0, 3, 'fita reforçada')], None),
      (f'{R}/r5971.mov', 0.0, 6.0, 2, False, True, '4 · EMBALAGEM', [(0, 3, 'e a etiqueta com o seu pedido')], None),
      (f'{R}/r5971.mov', 9.0, 14.0, 1, False, True, '', [(0, 5, 'Pronto pra sair! ✓'.replace(' ✓', ''))], None),
      (f'{G}/v8.mp4', 3.0, 9.0, 1, False, False, '5 · CARREGAMENTO', [], None),
      (f'{G}/v6.mp4', 30.0, 36.5, 1, True, False, '6 · SAINDO PRA ENTREGA', [(0, 6.5, 'carregando agora, pra vocês!')], None)]
def png(nome, fn):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im)); im.save(f'{T}/{nome}.png'); return f'{T}/{nome}.png'
def etapa(t):
    def f(im, d):
        fo = F('Black', 52); w = d.textlength(t, font=fo); y = 330
        d.rounded_rectangle((W / 2 - w / 2 - 36, y - 50, W / 2 + w / 2 + 36, y + 50), 50, fill=VE + (240,)); d.text((W / 2, y), t, font=fo, fill=NEON, anchor='mm')
    return f
def legenda(t):
    def f(im, d):
        fo = F('Black', 56); w = d.textlength(t, font=fo)
        while w > 980: fo = F('Black', fo.size - 2); w = d.textlength(t, font=fo)
        y = 1460; d.rounded_rectangle((W / 2 - w / 2 - 32, y - 50, W / 2 + w / 2 + 32, y + 50), 30, fill=BR + (240,)); d.text((W / 2, y), t, font=fo, fill=VE, anchor='mm')
    return f
def abertura(im, d):
    t = 'OS BASTIDORES DO GALPÃO'; fo = F('Black', 50); w = d.textlength(t, font=fo); d.rounded_rectangle((W / 2 - w / 2 - 36, 280, W / 2 + w / 2 + 36, 380), 50, fill=(226, 52, 52)); d.text((W / 2, 330), t, font=fo, fill=BR, anchor='mm')
def nome(im, d):
    d.rounded_rectangle((70, 1180, 700, 1330), 30, fill=VE + (240,)); d.text((110, 1225), 'Ribeiro', font=F('Black', 64), fill=BR, anchor='lm'); d.text((110, 1292), 'responsável pela logística', font=F('Bold', 36), fill=NEON, anchor='lm')
def final(im, d):
    d.rectangle((0, 0, W, H), fill=(12, 62, 38, 255))
    for i in range(36): yy = 150 + i * 52; d.line((0, yy, W, yy + 40), fill=(30, 108, 66, 255), width=2)
    d.text((W / 2, 640), 'VOCÊ ARREMATA,', font=F('Black', 96), fill=BR, anchor='mm'); d.text((W / 2, 760), 'A GENTE ENTREGA', font=F('Black', 96), fill=NEON, anchor='mm')
    t = 'segue pra ver os bastidores'; fo = F('Black', 46); w = d.textlength(t, font=fo); d.rounded_rectangle((W / 2 - w / 2 - 36, 900, W / 2 + w / 2 + 36, 990), 45, fill=BR); d.text((W / 2, 945), t, font=fo, fill=VE, anchor='mm')
    lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((280, 280)); im.alpha_composite(lg, (int(W / 2 - lg.width / 2), 1080))
partes, ov, t0 = [], [], 0.0
for i, (arq, a, b, vel, voz, hdr, et, legs, aud) in enumerate(CL):
    dur = (b - a) / vel
    vf = (HDR if hdr else '') + f'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,setpts=PTS/{vel},fps=30,' + ('eq=brightness=0.03:saturation=1.08,' if not hdr else 'eq=saturation=1.05,') + 'format=yuv420p'
    af = ('highpass=f=90,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5' if voz else 'volume=0.05') + (f',atempo={vel}' if vel != 1 else '') + f',afade=t=in:d=0.08,afade=t=out:st={dur - 0.1:.2f}:d=0.1'
    if aud: ain = f'-ss {aud[1]} -t {b - a:.2f} -i {aud[0]}'; amap = '-map 0:v -map 1:a'
    else: ain = ''; amap = '-map 0:v -map 0:a'
    sh(f'ffmpeg -nostdin -v error -y -ss {a} -t {b - a:.2f} -i {arq} {ain} {amap} -vf "{vf}" -af "{af}" -t {dur:.2f} -c:v libx264 -preset veryfast -crf 17 -c:a pcm_s16le -ar 48000 -ac 2 {T}/c{i}.mov')
    partes.append(f'{T}/c{i}.mov')
    if et: ov.append((png(f'e{i}', etapa(et)), t0, t0 + dur))
    for j, (la, lb, tx) in enumerate(legs): ov.append((png(f'l{i}{j}', legenda(tx)), t0 + la, t0 + min(lb, dur)))
    t0 += dur
ov.append((png('abre', abertura), 0, 10.7))
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def emoji(e, s_):
    im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((70, 70), e, font=EMO, embedded_color=True, anchor='mm'); im = im.crop(im.getbbox()); return im.resize((s_, int(s_ * im.height / im.width)), Image.LANCZOS)
def gracinha(im, d):
    e = Image.new('RGBA', (760, 230), (0, 0, 0, 0)); de = ImageDraw.Draw(e); de.rounded_rectangle((0, 0, 759, 229), 50, fill=(255, 214, 10, 255) if False else BR + (255,)); de.rounded_rectangle((8, 8, 751, 221), 44, outline=NEON + (255,), width=6)
    de.text((300, 80), 'AH LÁ ELE!', font=F('Black', 76), fill=VE, anchor='mm'); de.text((300, 160), 'João tirando uma com o Ribeiro', font=F('Bold', 34), fill=VM, anchor='mm')
    e.alpha_composite(emoji('😂', 130), (600, 50)); e = e.rotate(6, Image.BICUBIC, expand=True); im.alpha_composite(e, (W // 2 - e.width // 2, 420))
t5 = sum((c[2] - c[1]) / c[3] for c in CL[:3])
ov.append((png('gracinha', gracinha), t5 + 0.3, t5 + 7.6)); ov.append((png('nome', nome), 4.4, 10.7))
FIM = 3.0
sh(f'ffmpeg -nostdin -v error -y -f lavfi -i color=c=0x0C3E26:s=1080x1920:r=30 -f lavfi -i anullsrc=r=48000:cl=stereo -t {FIM} -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a pcm_s16le {T}/fim.mov')
partes.append(f'{T}/fim.mov'); ov.append((png('final', final), t0, t0 + FIM)); TT = t0 + FIM
open(f'{T}/l.txt', 'w').write(''.join(f"file '{p}'\n" for p in partes))
sh(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i {T}/l.txt -c copy {T}/base.mov')
sh(f'ffmpeg -nostdin -v error -y -i {T}/base.mov -i "{MUS}" -filter_complex "[0:a]asplit=2[v][sc];[1:a]atrim=0:{TT:.2f},asetpts=N/SR/TB,volume=0.55,afade=t=in:d=0.5,afade=t=out:st={TT - 1:.2f}:d=1[m];[m][sc]sidechaincompress=threshold=0.02:ratio=12:attack=15:release=450:makeup=1[md];[v][md]amix=inputs=2:duration=first:normalize=0" -vn -ar 48000 {T}/mix.wav')
ins = ''.join(f' -i {p}' for p, _, _ in ov); fc = ''; prev = '0:v'
for i, (p, a, b) in enumerate(ov):
    nxt = f'v{i}'; fc += f"[{prev}][{i + 1}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[{nxt}];"; prev = nxt
sh(f'ffmpeg -nostdin -v error -y -i {T}/base.mov{ins} -i {T}/mix.wav -filter_complex "{fc[:-1]}" -map "[{prev}]" -map {len(ov) + 1}:a -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {OUT}/BASTIDORES-com-o-Ribeiro.mp4')
print('ok', round(TT, 1))
