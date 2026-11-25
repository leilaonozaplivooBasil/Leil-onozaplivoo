# v3 "Bastidores com o Ribeiro" mais dinâmico (25/11): cortes curtos, zoom lento em toda cena, "punch-in" nas piadas,
# transições (deslizar, círculo, cortina, zoom, flash) com som de "whoosh", música que abaixa nas falas.
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
G = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/galpao'; R = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/ribeiro'
T = f'{R}/tmp3'; os.makedirs(T, exist_ok=True)
MUS = f'{MK}/videos/2026-11-03-quem-posta-e-a-gente/fonte/trilha-A-tropical-house.mp3'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126)
def sh(c): subprocess.run(c, shell=True, check=True)
HDR = 'zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,'
r72, r65, r67, r68, r71 = (f'{R}/r{n}.mov' for n in (5972, 5965, 5967, 5968, 5971)); v = lambda n: f'{G}/v{n}.mp4'
# CENAS: (peças de imagem [(arq, ini, fim, vel, zoom_inicial, hdr)], áudio: 'proprio' | (arq, ini) , voz?, etapa, legendas [(a, b, texto)])
CENAS = [
 ([(r72, 0.0, 4.4, 1, 1.0, True), (r72, 4.4, 10.7, 1, 1.28, True)], (r72, 0.0), True, '',
  [(0.0, 4.4, 'E quem embala o seu pedido no galpão'), (4.4, 7.2, 'é o Ribeiro, responsável pela logística!'), (7.5, 10.7, 'Isso aí, Ribeiro! Leilão no Zap! Bora!')]),
 ([(v(1), 27.5, 30.3, 1, 1.0, False)], 'proprio', False, '1 · A CARGA CHEGA', []),
 ([(v(2), 44.0, 47.6, 1, 1.0, False), (v(1), 35.0, 38.6, 1, 1.15, False), (v(2), 50.0, 53.6, 1, 1.1, False)], (v(4), 2.3), True, '2 · DESCARGA',
  [(0.0, 4.0, '"Tá tudo bem aí, gente?"'), (4.0, 7.0, '"Não acaba nunca!"'), (7.0, 10.8, '"A gente pensa que tá acabando…"')]),
 ([(v(5), 0.0, 3.4, 1, 1.0, False), (v(5), 3.4, 7.6, 1, 1.35, False)], (v(5), 0.0), True, '',
  [(0.1, 3.4, 'Aí, rapaziada! O Ribeiro tá se amarrando'), (3.4, 4.4, 'em carregar madeira!'), (4.4, 7.6, 'É o melhor lote que ele já pegou!')]),
 ([(v(7), 0.5, 4.5, 1, 1.0, False), (v(6), 7.0, 11.0, 1, 1.1, False)], (v(7), 0.5), True, '3 · CONFERÊNCIA', [(0.1, 8.0, 'Isso é Leilão no Zap: levando a mercadoria pra vocês!')]),
 ([(r65, 2.0, 8.0, 3, 1.0, True)], 'proprio', False, '4 · EMBALAGEM', [(0, 2, 'primeiro, a proteção')]),
 ([(r65, 62.0, 68.0, 3, 1.0, True)], 'proprio', False, '4 · EMBALAGEM', [(0, 2, 'depois, a caixa certa')]),
 ([(r67, 28.0, 37.0, 3, 1.0, True)], 'proprio', False, '4 · EMBALAGEM', [(0, 3, 'papel por fora, pra chegar inteiro')]),
 ([(r68, 9.0, 15.0, 3, 1.1, True)], 'proprio', False, '4 · EMBALAGEM', [(0, 2, 'fita reforçada')]),
 ([(r71, 0.0, 6.0, 3, 1.0, True)], 'proprio', False, '4 · EMBALAGEM', [(0, 2, 'e a etiqueta com o seu pedido')]),
 ([(r71, 9.0, 13.5, 1, 1.0, True)], 'proprio', False, '', [(0, 4.5, 'Pronto pra sair!')]),
 ([(v(8), 4.0, 7.5, 1, 1.0, False)], 'proprio', False, '5 · CARREGAMENTO', []),
 ([(v(6), 30.0, 36.5, 1, 1.0, False)], 'proprio', True, '6 · SAINDO PRA ENTREGA', [(0, 6.5, 'carregando agora, pra vocês!')])]
TRANS = ['slideleft', 'circleopen', 'wiperight', 'zoomin', 'slideup', 'fadewhite', 'smoothleft', 'radial', 'slideright', 'circleclose', 'wipeleft', 'zoomin', 'fadewhite']
TD = 0.3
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
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def emoji(e, s_):
    im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((70, 70), e, font=EMO, embedded_color=True, anchor='mm'); im = im.crop(im.getbbox()); return im.resize((s_, int(s_ * im.height / im.width)), Image.LANCZOS)
def gracinha(im, d):
    e = Image.new('RGBA', (760, 230), (0, 0, 0, 0)); de = ImageDraw.Draw(e); de.rounded_rectangle((0, 0, 759, 229), 50, fill=BR + (255,)); de.rounded_rectangle((8, 8, 751, 221), 44, outline=NEON + (255,), width=6)
    de.text((300, 80), 'AH LÁ ELE!', font=F('Black', 76), fill=VE, anchor='mm'); de.text((300, 160), 'João tirando uma com o Ribeiro', font=F('Bold', 34), fill=VM, anchor='mm')
    e.alpha_composite(emoji('😂', 130), (600, 50)); e = e.rotate(6, Image.BICUBIC, expand=True); im.alpha_composite(e, (W // 2 - e.width // 2, 420))
def final(im, d):
    d.rectangle((0, 0, W, H), fill=(12, 62, 38, 255))
    for i in range(36): yy = 150 + i * 52; d.line((0, yy, W, yy + 40), fill=(30, 108, 66, 255), width=2)
    d.text((W / 2, 640), 'VOCÊ ARREMATA,', font=F('Black', 96), fill=BR, anchor='mm'); d.text((W / 2, 760), 'A GENTE ENTREGA', font=F('Black', 96), fill=NEON, anchor='mm')
    t = 'segue pra ver os bastidores'; fo = F('Black', 46); w = d.textlength(t, font=fo); d.rounded_rectangle((W / 2 - w / 2 - 36, 900, W / 2 + w / 2 + 36, 990), 45, fill=BR); d.text((W / 2, 945), t, font=fo, fill=VE, anchor='mm')
    lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((280, 280)); im.alpha_composite(lg, (int(W / 2 - lg.width / 2), 1080))
# 1) cada peça: cor, zoom lento (empurrando a câmera) e velocidade
def peca(i, j, arq, a, b, vel, z0, hdr):
    dur = (b - a) / vel; z1 = z0 + 0.07
    vf = (HDR if hdr else '') + f'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,setpts=PTS/{vel},fps=30,' \
         + f"scale=w='trunc(1080*({z0}+{z1 - z0}*t/{dur:.3f})/2)*2':h=-2:eval=frame,crop=1080:1920," + ('eq=brightness=0.03:saturation=1.1,' if not hdr else 'eq=saturation=1.06,') + 'format=yuv420p'
    o = f'{T}/p{i}_{j}.mp4'; sh(f'ffmpeg -nostdin -v error -y -ss {a} -t {b - a:.3f} -i {arq} -an -vf "{vf}" -t {dur:.3f} -c:v libx264 -preset veryfast -crf 17 {o}'); return o, dur
cenas = []
for i, (pecas, aud, voz, et, legs) in enumerate(CENAS):
    outs = [peca(i, j, *p) for j, p in enumerate(pecas)]; dur = sum(d for _, d in outs)
    open(f'{T}/c{i}.txt', 'w').write(''.join(f"file '{o}'\n" for o, _ in outs)); sh(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i {T}/c{i}.txt -c copy {T}/cv{i}.mp4')
    af = ('highpass=f=90,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5' if voz else 'volume=0.05')
    if aud == 'proprio':
        p0 = pecas[0]; src, ini, vel = p0[0], p0[1], p0[3]; af += f',atempo={vel}' if vel == 2 else (',atempo=1.5,atempo=2' if vel == 3 else '')
        sh(f'ffmpeg -nostdin -v error -y -ss {ini} -i {src} -vn -af "{af},apad" -t {dur:.3f} -ar 48000 -ac 2 {T}/ca{i}.wav')
    else:
        sh(f'ffmpeg -nostdin -v error -y -ss {aud[1]} -i {aud[0]} -vn -af "{af},apad" -t {dur:.3f} -ar 48000 -ac 2 {T}/ca{i}.wav')
    cenas.append((f'{T}/cv{i}.mp4', f'{T}/ca{i}.wav', dur, et, legs))
FIM = 3.0
sh(f'ffmpeg -nostdin -v error -y -f lavfi -i color=c=0x0C3E26:s=1080x1920:r=30 -t {FIM} -c:v libx264 -crf 17 -pix_fmt yuv420p {T}/cvF.mp4')
sh(f'ffmpeg -nostdin -v error -y -f lavfi -i anullsrc=r=48000:cl=stereo -t {FIM} {T}/caF.wav'); cenas.append((f'{T}/cvF.mp4', f'{T}/caF.wav', FIM, '', []))
# 2) junta com transições
ins = ''.join(f' -i {c[0]}' for c in cenas) + ''.join(f' -i {c[1]}' for c in cenas); n = len(cenas)
fc = ''; pv, pa = '[0:v]', f'[{n}:a]'; off = 0.0; inicios = [0.0]
for k in range(1, n):
    off += cenas[k - 1][2] - TD; inicios.append(off)
    fc += f'{pv}[{k}:v]xfade=transition={TRANS[(k - 1) % len(TRANS)]}:duration={TD}:offset={off:.3f}[x{k}];'; pv = f'[x{k}]'
    fc += f'{pa}[{n + k}:a]acrossfade=d={TD}:c1=tri:c2=tri[y{k}];'; pa = f'[y{k}]'
TT = inicios[-1] + FIM
sh(f'ffmpeg -nostdin -v error -y{ins} -filter_complex "{fc[:-1]}" -map "{pv}" -map "{pa}" -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a pcm_s16le {T}/base.mov')
# 3) whoosh em cada transição + música que abaixa nas falas
sh(f'ffmpeg -nostdin -v error -y -f lavfi -i "anoisesrc=d=0.45:c=pink:a=0.6" -af "highpass=f=400,lowpass=f=5000,afade=t=in:d=0.2,afade=t=out:st=0.22:d=0.23,volume=0.5" -ar 48000 -ac 2 {T}/whoosh.wav')
wins = ''.join(f' -i {T}/whoosh.wav' for _ in inicios[1:]); wf = ''.join(f'[{k + 2}:a]adelay={int((t - 0.2) * 1000)}|{int((t - 0.2) * 1000)}[w{k}];' for k, t in enumerate(inicios[1:]))
wl = ''.join(f'[w{k}]' for k in range(len(inicios) - 1))
sh(f'ffmpeg -nostdin -v error -y -i {T}/base.mov -i "{MUS}"{wins} -filter_complex "[0:a]asplit=2[v][sc];[1:a]atrim=0:{TT:.2f},asetpts=N/SR/TB,volume=0.55,afade=t=in:d=0.5,afade=t=out:st={TT - 1:.2f}:d=1[m];[m][sc]sidechaincompress=threshold=0.02:ratio=12:attack=15:release=450[md];{wf}[v][md]{wl}amix=inputs={2 + len(inicios) - 1}:duration=first:normalize=0" -vn -ar 48000 {T}/mix.wav')
# 4) textos
ov = []
for k, (_, _, dur, et, legs) in enumerate(cenas):
    t0 = inicios[k]
    if et: ov.append((png(f'e{k}', etapa(et)), t0 + TD, t0 + dur - TD))
    for j, (la, lb, tx) in enumerate(legs): ov.append((png(f'l{k}{j}', legenda(tx)), t0 + la, t0 + min(lb, dur)))
ov += [(png('abre', abertura), 0, 10.4), (png('nome', nome), 4.4, 10.4), (png('gracinha', gracinha), inicios[3] + 3.4, inicios[3] + 7.4), (png('final', final), inicios[-1], TT)]
oins = ''.join(f' -i {p}' for p, _, _ in ov); fc = ''; prev = '0:v'
for i, (p, a, b) in enumerate(ov):
    nxt = f'o{i}'; fc += f"[{prev}][{i + 1}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[{nxt}];"; prev = nxt
sh(f'ffmpeg -nostdin -v error -y -i {T}/base.mov{oins} -i {T}/mix.wav -filter_complex "{fc[:-1]}" -map "[{prev}]" -map {len(ov) + 1}:a -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {OUT}/BASTIDORES-com-o-Ribeiro-v3.mp4')
print('ok', round(TT, 1))
