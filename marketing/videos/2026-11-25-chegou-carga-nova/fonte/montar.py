# Vídeo curto "Chegou carga nova no galpão": cenas aceleradas e em câmera lenta (rampa de velocidade), voz do galpão (v6 + v7).
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(AQ); MK = '/home/user/Leil-onozaplivoo/marketing'
G = '/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad/galpao'; T = f'{G}/tmpcn'; os.makedirs(T, exist_ok=True)
MUS = f'{MK}/videos/2026-11-03-quem-posta-e-a-gente/fonte/trilha-C-house-brasileiro.mp3'
F = lambda p, t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf', t)
W, H = 1080, 1920; VE, VM, BR, NEON = (10, 61, 38), (27, 122, 72), (255, 255, 255), (63, 208, 126)
def sh(c): subprocess.run(c, shell=True, check=True)
v = lambda n: f'{G}/v{n}.mp4'
# (arquivo, início, fim, velocidade)  >1 = acelerado · <1 = câmera lenta
P = [(v(6), 0.0, 6.0, 3), (v(6), 6.6, 8.4, 0.5), (v(7), 0.0, 9.0, 3), (v(7), 19.5, 25.5, 2), (v(7), 9.0, 10.8, 0.5),
     (v(9), 0.0, 9.0, 3), (v(6), 13.7, 16.7, 1.5), (v(7), 27.0, 28.6, 0.5), (v(6), 27.0, 33.0, 3)]
outs, t0, lentos = [], 0.0, []
for i, (arq, a, b, vel) in enumerate(P):
    dur = (b - a) / vel; z0 = 1.0 if vel >= 1 else 1.12
    if vel < 1: lentos.append(t0)
    vf = f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,setpts=PTS/{vel},minterpolate=fps=30:mi_mode=blend," if vel < 1 else f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,setpts=PTS/{vel},fps=30,"
    vf += f"scale=w='trunc(1080*({z0}+0.08*t/{dur:.3f})/2)*2':h=-2:eval=frame,crop=1080:1920,eq=brightness=0.03:saturation=1.12:contrast=1.04,format=yuv420p"
    o = f'{T}/p{i}.mp4'; sh(f'ffmpeg -nostdin -v error -y -ss {a} -t {b - a:.3f} -i {arq} -an -vf "{vf}" -t {dur:.3f} -c:v libx264 -preset veryfast -crf 17 {o}'); outs.append(o); t0 += dur
TT = t0 + 2.6
sh(f'ffmpeg -nostdin -v error -y -f lavfi -i color=c=0x0C3E26:s=1080x1920:r=30 -t 2.6 -c:v libx264 -crf 17 -pix_fmt yuv420p {T}/fim.mp4'); outs.append(f'{T}/fim.mp4')
open(f'{T}/l.txt', 'w').write(''.join(f"file '{o}'\n" for o in outs)); sh(f'ffmpeg -nostdin -v error -y -f concat -safe 0 -i {T}/l.txt -c copy {T}/base.mp4')
# voz: "Leilão no Zap, a mercadoria chegando aí…" (v6) + "aguardem, chegando a mercadoria pra vocês…" (v7)
sh(f'ffmpeg -nostdin -v error -y -ss 0 -t 13.6 -i {v(6)} -ss 14.8 -t 6.5 -i {v(7)} -filter_complex "[0:a]highpass=f=90,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5,afade=t=out:st=13.4:d=0.2[a];[1:a]highpass=f=90,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.1,afade=t=out:st=6.2:d=0.3[b];[a][b]concat=n=2:v=0:a=1,apad" -t {TT:.2f} -ar 48000 -ac 2 {T}/voz.wav')
sh(f'ffmpeg -nostdin -v error -y -i {T}/voz.wav -ss 6 -i "{MUS}" -filter_complex "[0:a]asplit=2[v][sc];[1:a]atrim=0:{TT:.2f},asetpts=N/SR/TB,volume=0.6,afade=t=in:d=0.3,afade=t=out:st={TT - 1:.2f}:d=1[m];[m][sc]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=400[md];[v][md]amix=inputs=2:duration=first:normalize=0" -ar 48000 {T}/mix.wav')
def png(nome, fn):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im)); im.save(f'{T}/{nome}.png'); return f'{T}/{nome}.png'
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
def emoji(e, s_):
    im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((70, 70), e, font=EMO, embedded_color=True, anchor='mm'); im = im.crop(im.getbbox()); return im.resize((s_, int(s_ * im.height / im.width)), Image.LANCZOS)
def topo(im, d):
    d.rounded_rectangle((W / 2 - 300, 270, W / 2 + 300, 350), 40, fill=(226, 52, 52)); d.text((W / 2, 310), '● DIRETO DO GALPÃO', font=F('Black', 40), fill=BR, anchor='mm')
    for i, (s, c) in enumerate([('CHEGOU', BR), ('CARGA NOVA!', NEON)]):
        d.text((W / 2 + 5, 450 + i * 120 + 7), s, font=F('Black', 116), fill=(4, 30, 18), anchor='mm'); d.text((W / 2, 450 + i * 120), s, font=F('Black', 116), fill=c, anchor='mm')
    im.alpha_composite(emoji('📦', 96), (W // 2 + 230, 236))
def leg(t):
    def f(im, d):
        fo = F('Black', 56); w = d.textlength(t, font=fo)
        while w > 980: fo = F('Black', fo.size - 2); w = d.textlength(t, font=fo)
        d.rounded_rectangle((W / 2 - w / 2 - 32, 1410, W / 2 + w / 2 + 32, 1510), 30, fill=BR + (240,)); d.text((W / 2, 1460), t, font=fo, fill=VE, anchor='mm')
    return f
def lento(im, d):
    d.rounded_rectangle((W - 330, 1560, W - 60, 1630), 35, fill=VE + (230,)); d.text((W - 195, 1595), 'câmera lenta', font=F('Black', 34), fill=NEON, anchor='mm')
def final(im, d):
    d.rectangle((0, 0, W, H), fill=(12, 62, 38, 255))
    for i in range(36): yy = 150 + i * 52; d.line((0, yy, W, yy + 40), fill=(30, 108, 66, 255), width=2)
    d.text((W / 2, 680), 'FICA DE OLHO', font=F('Black', 104), fill=BR, anchor='mm'); d.text((W / 2, 800), 'NOS PRÓXIMOS LEILÕES', font=F('Black', 76), fill=NEON, anchor='mm')
    t = 'segue o @leilaonozapoficial'; fo = F('Black', 46); w = d.textlength(t, font=fo); d.rounded_rectangle((W / 2 - w / 2 - 36, 920, W / 2 + w / 2 + 36, 1010), 45, fill=BR); d.text((W / 2, 965), t, font=fo, fill=VE, anchor='mm')
    lg = Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); lg.thumbnail((280, 280)); im.alpha_composite(lg, (int(W / 2 - lg.width / 2), 1100))
ov = [(png('topo', topo), 0, 3.5), (png('l1', leg('Leilão no Zap: a mercadoria chegando!')), 0.3, 6.5), (png('l2', leg('final de ano chegando… rô, rô, rô! 🎅'.replace(' 🎅', ''))), 6.5, 13.6)]
ov += [(png('l3', leg('aguardem: chegando a mercadoria pra vocês!')), 13.8, 20.1)] + [(png(f'lt{k}', lento), s, s + 3.0) for k, s in enumerate(lentos)] + [(png('fim', final), t0, TT)]
ins = ''.join(f' -i {p}' for p, _, _ in ov); fc = ''; prev = '0:v'
for i, (p, a, b) in enumerate(ov):
    nxt = f'o{i}'; fc += f"[{prev}][{i + 1}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[{nxt}];"; prev = nxt
sh(f'ffmpeg -nostdin -v error -y -i {T}/base.mp4{ins} -i {T}/mix.wav -filter_complex "{fc[:-1]}" -map "[{prev}]" -map {len(ov) + 1}:a -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart {OUT}/CHEGOU-CARGA-NOVA.mp4')
print('ok', round(TT, 1), [round(x, 1) for x in lentos])
