# Capa do vídeo "já tem dono" — tudo dentro da faixa segura da grade (y 300–1620)
import subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from selo_hoje import adesivo
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SP='/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad'; MK='/home/user/Leil-onozaplivoo/marketing'
F=lambda p,t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf',t)
W,H=1080,1920; VE,VM,MENTA,BR,NEON,VERM=(10,61,38),(27,122,72),(214,236,221),(255,255,255),(63,208,126),(226,52,52)
subprocess.run(f'ffmpeg -v error -y -ss 3.6 -i {SP}/iphone3630/sdr.mp4 -frames:v 1 {SP}/jtd/capa_base.png',shell=True,check=True)
im=Image.open(f'{SP}/jtd/capa_base.png').convert('RGBA')
g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
for y in range(H):
    a=int(200*max(0,1-y/300)) if y<300 else int(230*min(1,max(0,(y-680)/320))); gd.line([(0,y),(W,y)],fill=VE+(min(a,215),))
im.alpha_composite(g); d=ImageDraw.Draw(im)
LOGO=Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); LOGO.thumbnail((210,82)); im.alpha_composite(LOGO,(W-LOGO.width-60,300))
d.text((W/2,870),'ESSES JÁ',font=F('Black',104),fill=BR,anchor='mm')
d.text((W/2,975),'TÊM DONO',font=F('Black',116),fill=NEON,anchor='mm')
adesivo(im,W/2,1285,225,-5); d=ImageDraw.Draw(im)
box=(130,1500,W-130,1610); d.rounded_rectangle(box,40,fill=BR)
d.text((W/2,1555),'LEILÃO DE iPHONE',font=F('Black',66),fill=VE,anchor='mm')
im.convert('RGB').save('../ja-tem-dono/CAPA-ja-tem-dono.jpg',quality=92)
