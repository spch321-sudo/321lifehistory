# 主視覺（src/art/cover-tc.jpg、cover-en.jpg）→ 封面與各圖示：python3 tools/icons.py
from PIL import Image
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';L=Image.LANCZOS
for k in('tc','en'):
    im=Image.open(R+'src/art/cover-%s.jpg'%k).convert('RGB');im.resize((1000,1000),L).save(R+'img/cover-%s.jpg'%k,quality=86)
for k,x in(('tc',''),('en','-en')):
    im=Image.open(R+'src/art/cover-%s.jpg'%k).convert('RGB')
    for n,z in(('icon-512',512),('icon-192',192),('apple-touch-icon',180),('favicon',64)):im.resize((z,z),L).save(R+n+x+'.png')
    m=Image.new('RGB',(512,512),'#0b1a3a');m.paste(im.resize((410,410),L),(51,51));m.save(R+'icon-maskable-512'+x+'.png')
