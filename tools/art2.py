# 由 /tmp/s1-8.png 產生 img/e1-8.jpg、封面與圖示（先跑 art.py，再用 rsvg-convert 轉 1600x900）
from PIL import Image,ImageDraw,ImageFont
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));L=Image.LANCZOS
S=[Image.open('/tmp/s%d.png'%i).convert('RGB') for i in range(1,9)]
for i,m in enumerate(S,1):m.save(R+'/img/e%d.jpg'%i,quality=84)
# 圖示：日出、帳棚與今天的城
ic=Image.new('RGB',(1024,1024))
a=S[0].resize((1820,1024),L).crop((560,0,1072,1024));b=S[7].resize((1820,1024),L).crop((250,0,762,1024));ic.paste(a,(0,0));ic.paste(b,(512,0))
d=ImageDraw.Draw(ic)
import glob
F=[f for f in glob.glob('/usr/share/fonts/**/*',recursive=True) if 'Serif' in f and 'CJK' in f and ('Bold' in f or 'Black' in f)] or [f for f in glob.glob('/usr/share/fonts/**/*',recursive=True) if 'CJK' in f and 'Bold' in f]
print(F[:2])
def font(z):
    for ix in range(0,8):
        try:
            f=ImageFont.truetype(F[0],z,index=ix)
            if 'TC' in f.getname()[0]:return f
        except Exception:pass
    return ImageFont.truetype(F[0],z)
d.rectangle((0,0,1024,300),fill='#9e2b33');d.rectangle((0,300,1024,316),fill='#f2b632')
f=font(196);w=d.textlength('生活史',font=f);d.text(((1024-w)/2,26),'生活史',font=f,fill='#fff')
for n,z in(('icon-512.png',512),('icon-192.png',192),('apple-touch-icon.png',180),('favicon.png',64)):ic.resize((z,z),L).save(R+'/'+n)
m=Image.new('RGB',(1024,1024),'#9e2b33');m.paste(ic.resize((820,820),L),(102,102));m.resize((512,512),L).save(R+'/icon-maskable-512.png')
# 封面 16:9：四個時代的窄條相連
def cover(t1,t2,out):
    c=Image.new('RGB',(1600,900));x=0
    for i,(cx) in zip((0,2,3,7),(960,1000,1190,640)):
        c.paste(S[i].crop((cx-200,0,cx+200,900)),(x,0));x+=400
    d=ImageDraw.Draw(c);d.rectangle((0,0,1600,250),fill='#9e2b33');d.rectangle((0,250,1600,262),fill='#f2b632')
    f=font(118);w=d.textlength(t1,font=f);d.text(((1600-w)/2,24),t1,font=f,fill='#fff');f=font(44);w=d.textlength(t2,font=f);d.text(((1600-w)/2,176),t2,font=f,fill='#ffe3a0');c.save(R+'/img/'+out,quality=86)
cover('321生活文明史','看見上帝在萬國萬民的恩典','cover-tc.jpg');cover('321生活文明史','看见上帝在万国万民的恩典','cover-sc.jpg')
