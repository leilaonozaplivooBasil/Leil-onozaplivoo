# Capa do vídeo "já tem dono" — tudo dentro da faixa segura da grade (y 300–1620)
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SP='/tmp/claude-0/-home-user/0ed67ded-c847-5a23-a4f2-d97436f79693/scratchpad'; MK='/home/user/Leil-onozaplivoo/marketing'
F=lambda p,t: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{p}.otf',t)
W,H=1080,1920; VE,VM,MENTA,BR,NEON,VERM=(10,61,38),(27,122,72),(214,236,221),(255,255,255),(63,208,126),(226,52,52)
subprocess.run(f'ffmpeg -v error -y -ss 3.6 -i {SP}/iphone3630/sdr.mp4 -frames:v 1 {SP}/jtd/capa_base.png',shell=True,check=True)
im=Image.open(f'{SP}/jtd/capa_base.png').convert('RGBA')
g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
for y in range(H):
    a=int(200*max(0,1-y/300)) if y<300 else int(225*min(1,max(0,(y-850)/350))); gd.line([(0,y),(W,y)],fill=VE+(min(a,215),))
im.alpha_composite(g); d=ImageDraw.Draw(im)
LOGO=Image.open(f'{MK}/marca/logo-horizontal-transparente.png').convert('RGBA'); LOGO.thumbnail((230,90)); im.alpha_composite(LOGO,(W//2-LOGO.width//2,990))
d.text((W/2,1150),'ESSES JÁ',font=F('Black',120),fill=BR,anchor='mm')
d.text((W/2,1268),'TÊM DONO',font=F('Black',130),fill=NEON,anchor='mm')
box=(150,1380,W-150,1530); d.rounded_rectangle(box,40,fill=BR)
d.rounded_rectangle((W/2-150,1355,W/2+150,1405),25,fill=VERM); d.text((W/2,1380),'● HOJE · 20H',font=F('Black',32),fill=BR,anchor='mm')
d.text((W/2,1465),'LEILÃO DE iPHONE',font=F('Black',66),fill=VE,anchor='mm')
im.convert('RGB').save('../ja-tem-dono/CAPA-ja-tem-dono.jpg',quality=92)
