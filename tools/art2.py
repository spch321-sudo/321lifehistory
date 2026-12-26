# 由 /tmp/s1-8.png 產生 img/e1-8.jpg、封面與圖示（先跑 art.py，再用 rsvg-convert 轉 1600x900）
from PIL import Image,ImageDraw,ImageFont
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));L=Image.LANCZOS
S=[Image.open('/tmp/s%d.png'%i).convert('RGB') for i in range(1,9)]
for i,m in enumerate(S,1):m.save(R+'/img/e%d.jpg'%i,quality=84)
# 封面與圖示見 icons.py
