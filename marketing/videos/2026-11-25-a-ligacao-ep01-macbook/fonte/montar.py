# A LIGAÇÃO EP. 01: ligação para quem arrematou o MacBook (R$ 5.597). Vídeo do Drive (25/11), 68s → ~45s.
# Regras: o nome do cliente sai do áudio e da legenda; o trecho em que a tela mostra nomes e "% abaixo" é coberto por arte própria.
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
S = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/drv25'; T = f'{S}/tmp'; os.makedirs(T, exist_ok=True)
FOT = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/arrem'
MUS = f'{MK}/videos/2026-11-03-quem-posta-e-a-gente/fonte/trilha-D-deep-house-elegante.mp3'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126)
def sh(c): subprocess.run(c, shell=True, check=True)
# (início, fim, cobrir_com_arte, [legendas relativas ao trecho])
SEG = [(2.30, 3.00, False, [(0, .7, 'Caraca,')]),
       (3.74, 5.60, False, [(0, 1.86, 'parabéns pela aquisição!')]),
       (6.40, 10.90, False, [(0, 2.4, 'Qual foi a sensação de ganhar?'), (3.6, 4.5, '"Foi ótimo."')]),
       (14.20, 18.60, True, [(0, 4.4, 'O senhor sempre participa dos nossos leilões')]),
       (22.25, 25.10, False, [(0, 2.85, 'Já arrematou uns 2, 3 produtos com a gente?')]),
       (31.05, 34.10, False, [(0, 3.05, '"Arrematei uma bike, peguei um patinete…"')]),
       (34.75, 43.96, False, [(0, 3.0, 'E agora um MacBook'), (3.0, 6.2, 'que custa uns R$ 6.000, R$ 6.500…'), (6.2, 9.21, 'arrematado por R$ 5.597!')]),
       (43.96, 55.45, False, [(0, 4.7, 'E sábado tem leilão de PCX 0 km'), (5.5, 11.49, 'conto com o senhor pra concorrer de novo!')]),
       (56.25, 63.45, False, [(0, 3.0, 'Parabéns!'), (3.0, 7.2, 'O seu coração já é verde 💚'.replace(' 💚', ''))])]
def png(nome, fn):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im)); im.save(f'{T}/{nome}.png'); return f'{T}/{nome}.png'
def legenda(t):
    def f(im, d):
        fo = F('Black', 58); w = d.textlength(t, font=fo)
        while w > 980: fo = F('Black', fo.size - 2); w = d.textlength(t, font=fo)
        y = 1460; d.rounded_rectangle((W / 2 - w / 2 - 32, y - 52, W / 2 + w / 2 + 32, y + 52), 30, fill=VE + (235,)); d.text((W / 2, y), t, font=fo, fill=BR, anchor='mm')
    return f
def titulo(im, d):
    t = 'A LIGAÇÃO · EP. 01'; fo = F('Black', 46); w = d.textlength(t, font=fo); y = 300
    d.rounded_rectangle((W / 2 - w / 2 - 36, y - 46, W / 2 + w / 2 + 36, y + 46), 46, fill=(226, 52, 52)); d.text((W / 2, y), t, font=fo, fill=BR, anchor='mm')
    t2 = 'ligamos pra quem arrematou o MacBook'; fo2 = F('Black', 44); w2 = d.textlength(t2, font=fo2)
    d.rounded_rectangle((W / 2 - w2 / 2 - 30, 380, W / 2 + w2 / 2 + 30, 460), 36, fill=BR); d.text((W / 2, 420), t2, font=fo2, fill=VE, anchor='mm')
def arte_tela(im, d):   # cobre a tela da TV (nomes e %) com o "ARREMATADO" limpo
    d.rectangle((0, 0, W, H), fill=(12, 62, 38, 255))
    for i in range(36): yy = 150 + i * 52; d.line((0, yy, W, yy + 40), fill=(30, 108, 66, 255), width=2)
    x0, y0, x1, y1 = 120, 360, 960, 1300; d.rounded_rectangle((x0, y0, x1, y1), 50, fill=BR)
    d.rounded_rectangle((x0, y0, x1, y0 + 130), 50, fill=VE); d.rectangle((x0, y0 + 70, x1, y0 + 130), fill=VE); d.text((W / 2, y0 + 68), 'ARREMATADO!', font=F('Black', 76), fill=NEON, anchor='mm')
    mb = Image.open(f'{FOT}/macbook.src').convert('RGBA'); mb.thumbnail((620, 420)); im.alpha_composite(mb, (int(W / 2 - mb.width / 2), y0 + 170))
    d = ImageDraw.Draw(im); d.text((W / 2, y0 + 650), 'MacBook Neo 13"', font=F('Bold', 48), fill=VM, anchor='mm'); d.text((W / 2, y0 + 760), 'R$ 5.597', font=F('Black', 130), fill=VE, anchor='mm')
    d.text((W / 2, y0 + 870), '47 lances · ao vivo', font=F('Bold', 40), fill=VM, anchor='mm')
def card_final(im, d):
    d.rectangle((0, 0, W, H), fill=(12, 62, 38, 255))
    for i in range(36): yy = 150 + i * 52; d.line((0, yy, W, yy + 40), fill=(30, 108, 66, 255), width=2)
    d.text((W / 2, 600), 'SÁBADO TEM', font=F('Black', 96), fill=BR, anchor='mm'); d.text((W / 2, 720), 'PCX 0 KM', font=F('Black', 140), fill=NEON, anchor='mm')
    d.text((W / 2, 880), 'o próximo pode ser você', font=F('Black', 54), fill=BR, anchor='mm')
    t = 'segue pra ver a próxima ligação'; fo = F('Black', 44); w = d.textlength(t, font=fo); d.rounded_rectangle((W / 2 - w / 2 - 36, 1010, W / 2 + w / 2 + 36, 1100), 45, fill=BR); d.text((W / 2, 1055), t, font=fo, fill=VE, anchor='mm')
    lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((260, 260)); im.alpha_composite(lg, (int(W / 2 - lg.width / 2), 1200))
partes, ov, t0 = [], [], 0.0
for i, (a, b, cobre, legs) in enumerate(SEG):
    dur = b - a
    sh(f'ffmpeg -nostdin -v error -y -ss {a} -i {S}/v.mp4 -t {dur:.3f} -vf "scale=1080:1920,fps=30,format=yuv420p" -af "highpass=f=90,afftdn=nf=-25,afade=t=in:d=0.03,afade=t=out:st={dur - 0.05:.3f}:d=0.05" -c:v libx264 -crf 17 -c:a pcm_s16le -ar 48000 -ac 2 {T}/p{i}.mov')
    partes.append(f'{T}/p{i}.mov')
    if cobre: ov.append((png(f'tela{i}', arte_tela), t0, t0 + dur))
    for j, (la, lb, txt) in enumerate(legs): ov.append((png(f'l{i}_{j}', legenda(txt)), t0 + la, t0 + min(lb, dur)))
    t0 += dur
FIM = 2.6
sh(f'ffmpeg -nostdin -v error -y -f lavfi -i color=c=0x0C3E26:s=1080x1920:r=30 -f lavfi -i anullsrc=r=48000:cl=stereo -t {FIM} -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a pcm_s16le {T}/fim.mov')
partes.append(f'{T}/fim.mov'); ov.append((png('final', card_final), t0, t0 + FIM)); ov.append((png('titulo', titulo), 0, 3.2)); TT = t0 + FIM
open(f'{T}/l.txt', 'w').write(''.join(f"file '{p}'\n" for p in partes))
sh(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i {T}/l.txt -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a pcm_s16le {T}/base.mov')
sh(f'ffmpeg -nostdin -v error -y -i {T}/base.mov -vn -af "loudnorm=I=-16:TP=-1.5" -ar 48000 {T}/voz.wav')
sh(f'ffmpeg -nostdin -v error -y -i {T}/voz.wav -i "{MUS}" -filter_complex "[1:a]atrim=0:{TT:.2f},asetpts=N/SR/TB,volume=0.07,afade=t=out:st={TT - 0.8:.2f}:d=0.8[m];[0:a][m]amix=inputs=2:duration=first:normalize=0" -ar 48000 {T}/mix.wav')
ins = ''.join(f' -i {p}' for p, _, _ in ov); fc = ''; prev = '0:v'
for i, (p, a, b) in enumerate(ov):
    nxt = f'v{i}'; fc += f"[{prev}][{i + 1}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[{nxt}];"; prev = nxt
sh(f'ffmpeg -nostdin -v error -y -i {T}/base.mov{ins} -i {T}/mix.wav -filter_complex "{fc[:-1]}" -map "[{prev}]" -map {len(ov) + 1}:a -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {OUT}/A-LIGACAO-EP01-MacBook.mp4')
print('ok', round(TT, 1))
