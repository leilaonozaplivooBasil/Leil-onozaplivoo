# "Os bastidores do galpão": todos os processos, da carga chegando até sair pra entrega. Fala do Ribeiro (v5) e narração do galpão (v6/v7).
# Vídeos da pasta do Drive (subidos 25/11, gravados 23 e 24/11). Vertical 1080x1920.
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
S = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/galpao'; T = f'{S}/tmp'; os.makedirs(T, exist_ok=True)
MUS = f'{MK}/videos/2026-11-03-quem-posta-e-a-gente/fonte/trilha-A-tropical-house.mp3'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126)
def sh(c): subprocess.run(c, shell=True, check=True)
# (vídeo, início, fim, voz?, etapa, [legendas relativas])
CL = [(1, 21.0, 26.0, False, '1 · A CARGA CHEGA', []),
      (1, 34.0, 41.0, False, '2 · DESCARGA', []),
      ((2, 38.0, 4), 2.3, 13.1, True, '', [(0.0, 4.0, '"Tá tudo bem aí, gente?"'), (4.0, 7.0, '"Não acaba nunca!"'), (7.0, 10.8, '"A gente pensa que tá acabando…"')]),
      (5, 0.0, 8.6, True, '', [(0.1, 3.4, 'Aí, rapaziada! O Ribeiro tá se amarrando'), (3.4, 4.4, 'em carregar madeira!'), (4.4, 7.6, 'É o melhor lote que ele já pegou!'), (7.6, 8.6, 'Tá louco!')]),
      (7, 0.5, 8.5, True, '3 · CONFERÊNCIA', [(0.1, 8.0, 'Isso é Leilão no Zap: levando a mercadoria pra vocês!')]),
      (6, 6.8, 13.6, True, '4 · SEPARAÇÃO', [(0, 6.8, 'a mercadoria chegando!')]),
      (7, 19.5, 25.0, False, '5 · ESTOQUE', []),
      (8, 3.0, 11.0, False, '6 · CARREGAMENTO', []),
      (6, 30.0, 36.5, True, '7 · SAINDO PRA ENTREGA', [(0, 6.5, 'carregando agora, pra vocês!')])]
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
    d.rectangle((0, 0, W, H), fill=(0, 0, 0, 90))
    t = 'OS BASTIDORES DO GALPÃO'; fo = F('Black', 50); w = d.textlength(t, font=fo); d.rounded_rectangle((W / 2 - w / 2 - 36, 640, W / 2 + w / 2 + 36, 740), 50, fill=(226, 52, 52)); d.text((W / 2, 690), t, font=fo, fill=BR, anchor='mm')
    for i, (s, c) in enumerate([('DO LEILÃO', BR), ('ATÉ A SUA CASA', NEON)]):
        d.text((W / 2 + 5, 860 + i * 125 + 7), s, font=F('Black', 112), fill=(0, 0, 0), anchor='mm'); d.text((W / 2, 860 + i * 125), s, font=F('Black', 112), fill=c, anchor='mm')
def final(im, d):
    d.rectangle((0, 0, W, H), fill=(12, 62, 38, 255))
    for i in range(36): yy = 150 + i * 52; d.line((0, yy, W, yy + 40), fill=(30, 108, 66, 255), width=2)
    d.text((W / 2, 640), 'VOCÊ ARREMATA,', font=F('Black', 96), fill=BR, anchor='mm'); d.text((W / 2, 760), 'A GENTE ENTREGA', font=F('Black', 96), fill=NEON, anchor='mm')
    t = 'segue pra ver os bastidores'; fo = F('Black', 46); w = d.textlength(t, font=fo); d.rounded_rectangle((W / 2 - w / 2 - 36, 900, W / 2 + w / 2 + 36, 990), 45, fill=BR); d.text((W / 2, 945), t, font=fo, fill=VE, anchor='mm')
    lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((280, 280)); im.alpha_composite(lg, (int(W / 2 - lg.width / 2), 1080))
VF = 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,eq=brightness=0.03:saturation=1.08,format=yuv420p'
partes, ov, t0 = [], [], 0.0
for i, (v, a, b, voz, et, legs) in enumerate(CL):
    dur = b - a; af = ('highpass=f=90,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5' if voz else 'volume=0.18') + f',afade=t=in:d=0.08,afade=t=out:st={dur - 0.1:.2f}:d=0.1'
    if isinstance(v, tuple):   # imagem de um vídeo, voz de outro (a fala do v4 sobre a descarga do v2)
        vv, va, vaud = v
        sh(f'ffmpeg -nostdin -v error -y -ss {va} -t {dur:.2f} -i {S}/v{vv}.mp4 -ss {a} -t {dur:.2f} -i {S}/v{vaud}.mp4 -map 0:v -map 1:a -vf "{VF}" -af "{af}" -c:v libx264 -crf 17 -c:a pcm_s16le -ar 48000 -ac 2 {T}/c{i}.mov')
    else:
        sh(f'ffmpeg -nostdin -v error -y -ss {a} -i {S}/v{v}.mp4 -t {dur:.2f} -vf "{VF}" -af "{af}" -c:v libx264 -crf 17 -c:a pcm_s16le -ar 48000 -ac 2 {T}/c{i}.mov')
    partes.append(f'{T}/c{i}.mov')
    if et: ov.append((png(f'e{i}', etapa(et)), t0, t0 + dur))
    for j, (la, lb, tx) in enumerate(legs): ov.append((png(f'l{i}{j}', legenda(tx)), t0 + la, t0 + lb))
    t0 += dur
ov.insert(0, (png('abre', abertura), 0, 2.6)); ov[1] = (ov[1][0], 2.6, ov[1][2])
FIM = 3.0
sh(f'ffmpeg -nostdin -v error -y -f lavfi -i color=c=0x0C3E26:s=1080x1920:r=30 -f lavfi -i anullsrc=r=48000:cl=stereo -t {FIM} -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a pcm_s16le {T}/fim.mov')
partes.append(f'{T}/fim.mov'); ov.append((png('final', final), t0, t0 + FIM)); TT = t0 + FIM
open(f'{T}/l.txt', 'w').write(''.join(f"file '{p}'\n" for p in partes))
sh(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i {T}/l.txt -c copy {T}/base.mov')
sh(f'ffmpeg -nostdin -v error -y -i {T}/base.mov -i "{MUS}" -filter_complex "[1:a]atrim=0:{TT:.2f},asetpts=N/SR/TB,volume=0.16,afade=t=in:d=0.5,afade=t=out:st={TT - 1:.2f}:d=1[m];[0:a][m]amix=inputs=2:duration=first:normalize=0" -vn -ar 48000 {T}/mix.wav')
ins = ''.join(f' -i {p}' for p, _, _ in ov); fc = ''; prev = '0:v'
for i, (p, a, b) in enumerate(ov):
    nxt = f'v{i}'; fc += f"[{prev}][{i + 1}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[{nxt}];"; prev = nxt
sh(f'ffmpeg -nostdin -v error -y -i {T}/base.mov{ins} -i {T}/mix.wav -filter_complex "{fc[:-1]}" -map "[{prev}]" -map {len(ov) + 1}:a -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {OUT}/BASTIDORES-processos-do-galpao.mp4')
print('ok', round(TT, 1))
