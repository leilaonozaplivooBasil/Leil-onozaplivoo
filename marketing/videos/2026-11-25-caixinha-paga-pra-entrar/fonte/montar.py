# Resposta da caixinha "Precisa pagar pra entrar?" (Natália, gravado 18/11). Corta a 1ª chamada ("Quero link, me chama no direct")
# do vídeo 1 e entra a 2ª tomada ("Me chama aqui no direct, que eu te envio o link"). Legendas na marca. A palavra "carteira" falada
# não vai para a legenda (regra da casa).
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
S = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/caixa'; T = f'{S}/tmp'; os.makedirs(T, exist_ok=True)
MUS = f'{MK}/videos/2026-11-03-quem-posta-e-a-gente/fonte/trilha-A-tropical-house.mp3'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, VM, MENTA, BR, NEON = (10, 61, 38), (27, 122, 72), (214, 236, 221), (255, 255, 255), (63, 208, 126)
A_FIM, B_FIM = 15.35, 3.80; TT = A_FIM + B_FIM
def sh(c): subprocess.run(c, shell=True, check=True)
LEG = [(0.0, 2.96, 'Não paga nada pra entrar'), (2.96, 5.6, 'e o cadastro é por nossa conta'), (5.9, 7.9, 'leva menos de 1 minuto'),
       (8.2, 11.4, 'você só põe saldo e, quando quiser,'), (11.4, 12.3, 'dá o lance'), (12.4, 13.6, 'se não arrematar,'), (14.0, A_FIM, 'o valor não some'),
       (A_FIM, A_FIM + 1.75, 'me chama aqui no direct'), (A_FIM + 2.15, TT, 'que eu te envio o link')]
def png(nome, fn):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im)); im.save(f'{T}/{nome}.png'); return f'{T}/{nome}.png'
def legenda(t):
    def f(im, d):
        fo = F('Black', 62); w = d.textlength(t, font=fo)
        while w > 960: fo = F('Black', fo.size - 2); w = d.textlength(t, font=fo)
        y = 1430; d.rounded_rectangle((W / 2 - w / 2 - 34, y - 54, W / 2 + w / 2 + 34, y + 54), 30, fill=VE + (235,)); d.text((W / 2, y), t, font=fo, fill=BR, anchor='mm')
    return f
def pergunta(im, d):
    x0, y0, x1, y1 = 140, 180, 940, 490
    s = Image.new('RGBA', (W, H)); ImageDraw.Draw(s).rounded_rectangle((x0 + 6, y0 + 14, x1 + 6, y1 + 14), 44, fill=(0, 0, 0, 90)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((x0, y0, x1, y1), 44, fill=BR); d.rounded_rectangle((x0, y0, x1, y0 + 110), 44, fill=VE); d.rectangle((x0, y0 + 60, x1, y0 + 110), fill=VE)
    d.text((W / 2, y0 + 58), 'PERGUNTA DA CAIXINHA', font=F('Black', 40), fill=NEON, anchor='mm')
    d.text((W / 2, y0 + 180), 'Precisa pagar', font=F('Black', 66), fill=VE, anchor='mm'); d.text((W / 2, y0 + 255), 'pra entrar?', font=F('Black', 66), fill=VE, anchor='mm')
def arroba(im, d):
    t = '@leilaonozapoficial'; fo = F('Black', 44); w = d.textlength(t, font=fo); y = 300
    d.rounded_rectangle((W / 2 - w / 2 - 34, y - 44, W / 2 + w / 2 + 34, y + 44), 44, fill=BR); d.text((W / 2, y), t, font=fo, fill=VE, anchor='mm')
ov = [(png(f'leg{i}', legenda(t)), a, b) for i, (a, b, t) in enumerate(LEG)]
ov += [(png('perg', pergunta), 0.0, 3.4), (png('arroba', arroba), A_FIM, TT)]
# vídeo: A inteiro até o corte; B com zoom leve (esconde o pulo de tomada)
sh(f'ffmpeg -nostdin -v error -y -i {S}/v1.mov -t {A_FIM} -vf "scale=1080:1920,fps=30,format=yuv420p" -an -c:v libx264 -crf 16 {T}/A.mp4')
sh(f'ffmpeg -nostdin -v error -y -i {S}/v2.mov -t {B_FIM} -vf "scale=1166:2074,crop=1080:1920,fps=30,format=yuv420p" -an -c:v libx264 -crf 16 {T}/B.mp4')
sh(f'ffmpeg -nostdin -v error -y -i {S}/v1.mov -t {A_FIM} -vn -af "highpass=f=90,afftdn=nf=-25,afade=t=out:st={A_FIM - 0.04:.2f}:d=0.04" -ar 48000 -ac 2 {T}/a.wav')
sh(f'ffmpeg -nostdin -v error -y -i {S}/v2.mov -t {B_FIM} -vn -af "highpass=f=90,afftdn=nf=-25,afade=t=in:d=0.03,afade=t=out:st={B_FIM - 0.3:.2f}:d=0.3" -ar 48000 -ac 2 {T}/b.wav')
open(f'{T}/l.txt', 'w').write(f"file '{T}/A.mp4'\nfile '{T}/B.mp4'\n")
sh(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i {T}/l.txt -c copy {T}/AB.mp4')
sh(f'ffmpeg -nostdin -v error -y -i {T}/a.wav -i {T}/b.wav -filter_complex "[0][1]concat=n=2:v=0:a=1,loudnorm=I=-16:TP=-1.5" -ar 48000 {T}/voz.wav')
sh(f'ffmpeg -nostdin -v error -y -i {T}/voz.wav -i {MUS} -filter_complex "[1:a]atrim=0:{TT:.2f},asetpts=N/SR/TB,volume=0.07,afade=t=in:d=0.5,afade=t=out:st={TT - 0.8:.2f}:d=0.8[m];[0:a][m]amix=inputs=2:duration=first:normalize=0" -ar 48000 {T}/mix.wav')
ins = ''.join(f' -i {p}' for p, _, _ in ov); fc = ''; prev = '0:v'
for i, (p, a, b) in enumerate(ov):
    nxt = f'v{i}'; fc += f"[{prev}][{i + 1}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[{nxt}];"; prev = nxt
sh(f'ffmpeg -nostdin -v error -y -i {T}/AB.mp4{ins} -i {T}/mix.wav -filter_complex "{fc[:-1]}" -map "[{prev}]" -map {len(ov) + 1}:a -c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {OUT}/CAIXINHA-precisa-pagar-pra-entrar.mp4')
print('ok', TT)
