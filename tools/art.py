# -*- coding: utf-8 -*-
# 主視覺：python3 tools/art.py → img/river.svg（八個時代相連的長河，每格 960x540）、img/line-*.svg、icon
import io,os,math,random
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W,H=960,540
random.seed(321)
D=[];O=[]
def grad(id,stops,x1=0,y1=0,x2=0,y2=1):
    D.append('<linearGradient id="%s" x1="%s" y1="%s" x2="%s" y2="%s">%s</linearGradient>'%(id,x1,y1,x2,y2,''.join('<stop offset="%s" stop-color="%s"%s/>'%(o,c,'' if a==1 else ' stop-opacity="%s"'%a) for o,c,a in [(s+(1,))[:3] for s in stops])))
    return 'url(#%s)'%id
def p(d,f,x=''):return '<path d="%s" fill="%s" %s/>'%(d,f,x)
def r(x,y,w,h,f,rx=0,x2=''):return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"%s %s/>'%(x,y,w,h,f,' rx="%s"'%rx if rx else '',x2)
def c(x,y,q,f,x2=''):return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" %s/>'%(x,y,q,f,x2)
def e(x,y,a,b,f,x2=''):return '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" %s/>'%(x,y,a,b,f,x2)
def l(d,s,w=2,x=''):return '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" %s/>'%(d,s,w,x)
def g(x,y,s,inner,fl=0):return '<g transform="translate(%.1f %.1f) scale(%s %s)">%s</g>'%(x,y,-s if fl else s,s,inner)
def shade(col,k):
    v=[int(col[i:i+2],16) for i in (1,3,5)];t=255 if k>0 else 0;k=abs(k)
    return '#%02x%02x%02x'%tuple(int(a+(t-a)*k) for a in v)
SK=['#f3cfae','#e0ac7e','#c68a5b','#9a6240','#6f4329']
# 人物：腳底在 (0,0)，身高約 100
def man(robe,skin=1,hair='#2a1d18',hat='',trim='#f2b632',pose='',child=0,face=1):
    s=SK[skin];dk=shade(robe,-.22);lt=shade(robe,.16)
    o=e(0,1,24,4,'#000','opacity=".16"')
    o+=p('M-9 0 q-1 -5 4 -6 h5 v6z','#4a3024')+p('M1 0 v-6 h6 q5 1 4 6z','#4a3024')
    o+=p('M-10 -66 C-15 -40 -17 -18 -18 -5 Q0 1 18 -5 C17 -18 15 -40 10 -66 Q0 -72 -10 -66z',robe)
    o+=p('M3 -69 Q9 -68 10 -66 C15 -40 17 -18 18 -5 Q12 -2 6 -2 C9 -26 8 -50 3 -69z',dk)
    o+=l('M-17 -10 Q0 -4 17 -10',trim,2.6)
    o+=p('M-12.6 -42 Q0 -37 12.8 -42 L13.2 -37.5 Q0 -32.5 -13.2 -37.5z',trim)
    if pose=='up':
        o+=l('M-9 -62 L-22 -74 L-19 -90',lt,8)+c(-19,-92,4,s)+l('M9 -62 L22 -74 L19 -90',dk,8)+c(19,-92,4,s)
    elif pose=='give':
        o+=l('M-9 -61 L-17 -46 L-14 -36',lt,8)+c(-13,-34,4,s)+l('M8 -61 L20 -52 L31 -53',dk,8)+c(34,-53,4,s)
    elif pose=='carry':
        o+=l('M-8 -61 L-14 -47 L4 -45',lt,8)+l('M8 -61 L15 -48 L2 -44',dk,8)
    else:
        o+=l('M-9 -61 Q-17 -48 -14 -36',lt,8)+c(-14,-34,4,s)+l('M9 -61 Q17 -48 14 -36',dk,8)+c(14,-34,4,s)
    o+=r(-3.6,-75,7.2,9,shade(s,-.12),3)
    o+=e(0,-85,10.4,12,hair) if hat!='bald' else ''
    o+=e(0,-83,9.2,11,s)
    if face:
        o+=c(-3.4,-83,1.2,'#2b1b14')+c(3.4,-83,1.2,'#2b1b14')+l('M-3 -77.6 Q0 -75 3 -77.6','#a24a3c',1.3)+e(-5.8,-79.6,1.9,1.2,'#e2705a','opacity=".45"')+e(5.8,-79.6,1.9,1.2,'#e2705a','opacity=".45"')
        o+=l('M-5 -86.4 q1.6 -1.2 3 -.2 M2 -86.6 q1.6 -1 3 .2',hair,1)
    o+=p('M-10 -84 C-11 -97 11 -97 10 -84 C7 -91 -4 -92 -10 -84z',hair)
    if hat=='scarf':o+=p('M-12 -80 C-14 -101 14 -101 12 -80 C14 -70 12 -64 9 -62 C11 -74 10 -86 0 -90 C-10 -86 -11 -74 -9 -62 C-13 -64 -14 -72 -12 -80z',trim)
    if hat=='kef':o+=p('M-12 -84 C-13 -100 13 -100 12 -84 L15 -62 L9 -64 L9.5 -86 Q0 -91 -9.5 -86 L-9 -64 L-15 -62z','#fbf3e2')+r(-11,-92,22,3.4,'#8c2f2b',1.5)
    if hat=='cone':o+=p('M-21 -87 L0 -103 L21 -87 Q0 -82 -21 -87z','#e3bd74')+p('M0 -103 L21 -87 Q10 -84.500 3 -84.4z','#c79a4c')
    if hat=='long':o+=p('M-10.500 -88 C-15 -76 -13 -64 -11 -58 L-7 -60 C-10 -72 -9 -82 -8 -88z',hair)+p('M10.500 -88 C15 -76 13 -64 11 -58 L7 -60 C10 -72 9 -82 8 -88z',hair)
    if hat=='bun':o+=c(0,-99,5,hair)+l('M-7 -99 L7 -99',trim,1.6)
    if hat=='tri':o+=p('M-17 -91 Q0 -84 17 -91 Q8 -103 0 -102 Q-8 -103 -17 -91z','#33282b')
    if hat=='cap':o+=p('M-11 -88 Q-10 -100 1 -99 Q11 -98 11 -89 L17 -87 L-11 -87z','#4d5560')
    if hat=='top':o+=r(-9,-110,18,20,'#23252d',1)+r(-14,-91.500,28,3.4,'#23252d',1.5)
    if hat=='turban':o+=p('M-12 -87 Q-14 -104 0 -104 Q14 -104 12 -87 Q0 -94 -12 -87z','#f7ead0')+l('M-11 -91 Q0 -101 11 -91 M-8 -98 Q2 -103 9 -97','#d8bf93',1.4)+c(0,-97,2.2,trim)
    if hat=='wreath':o+=l('M-10 -89 Q0 -96 10 -89','#5d8b3a',3)
    if hat=='mob':o+=p('M-13 -85 C-15 -102 15 -102 13 -85 Q0 -92 -13 -85z','#fffaf0')
    if hat=='gat':o+=e(0,-93,21,4,'#24232b')+r(-8.5,-112,17,19,'#24232b',2)+l('M-9 -90 Q-10 -72 0 -70 Q10 -72 9 -90','#24232b',1)
    if hat=='peci':o+=p('M-11.500 -88 L-10 -102 H10 L11.500 -88 Q0 -94 -11.500 -88z',trim if trim in('#1d1d28','#22314f') else '#22222c')
    if hat=='point':o+=p('M-12 -88 Q0 -120 12 -88 Q0 -94 -12 -88z',robe)+p('M-13 -86 Q0 -97 13 -86 L12 -92 Q0 -100 -12 -92z','#6b4a30')+c(0,-107,2.6,trim)
    if hat=='band':o+=l('M-10 -90 Q0 -96 10 -90',trim,4)+p('M4 -94 Q2 -112 12 -118 Q14 -104 8 -93z','#fff')+p('M8 -94 Q10 -108 19 -110 Q17 -100 10 -92z','#c8402b')
    if hat=='feather':o+=l('M-10 -90 Q0 -95 10 -90','#3a2a22',3)+p('M-3 -95 Q-9 -112 -2 -120 Q5 -110 0 -95z','#2b2b30')+p('M-3 -112 Q-3 -119 -2 -120 Q3 -116 1.5 -111z','#fff')
    if hat=='hood':o+='<path d="M-12 -72 C-19 -104 19 -104 12 -72" fill="none" stroke="#efe6d6" stroke-width="7" stroke-linecap="round"/>'+'<path d="M-15 -72 C-23 -110 23 -110 15 -72" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round"/>'%robe
    if hat=='chullo':o+=p('M-12 -86 Q-10 -108 0 -110 Q10 -108 12 -86 Q0 -92 -12 -86z',robe)+l('M-11 -92 Q0 -98 11 -92',trim,3)+l('M-9 -99 Q0 -104 9 -99','#2f8f93',2.4)+c(0,-111,3,trim)+l('M-11 -86 V-70 M11 -86 V-70',trim,2.4)
    if hat=='som':o+=e(0,-93,26,5,'#e0b45c')+p('M-9 -94 Q-7 -112 0 -112 Q7 -112 9 -94z','#cf9d45')+l('M-25 -93 Q0 -86 25 -93',trim,2)+l('M-9 -96 H9','#c2185b',2.4)
    if hat=='wrap':o+=p('M-12 -87 Q-16 -106 -4 -108 Q4 -116 14 -106 Q18 -98 12 -87 Q0 -94 -12 -87z',trim)+l('M-11 -94 Q2 -104 13 -98',shade(robe,-.1),2.4)
    if hat=='kipa':o+=p('M-7 -94 Q0 -101 7 -94 Q0 -96 -7 -94z',trim)
    if hat=='flower':o+=c(8,-93,4.500,'#f7f3ea')+c(12,-90,3.500,'#e86a8a')+c(8,-93,1.6,'#f2b632')
    if hat=='wide':o+=e(0,-92,19,4,'#c7533c')+p('M-9 -93 Q-8 -104 0 -104 Q8 -104 9 -93z','#c7533c')+r(-9,-95.500,18,3,'#f7e0c0')
    return o
def hills(y,amp,col,x0,x1,seed,step=120,op=1):
    random.seed(seed);d='M%d %d'%(x0,H);x=x0;d+=' L%d %.0f'%(x0,y);
    while x<x1:
        nx=min(x+step,x1);d+=' Q%.0f %.0f %.0f %.0f'%((x+nx)/2,y-amp*random.uniform(.3,1.5),nx,y+amp*random.uniform(-.2,.3));x=nx
    return p(d+' L%d %d z'%(x1,H),col,'opacity="%s"'%op if op!=1 else '')
def palm(s=1):
    o=p('M-4 0 Q2 -46 0 -88 L6 -88 Q9 -44 6 0z','#8a5a35')
    for a,cx in [(-62,'#3f7d3a'),(-30,'#4d9144'),(4,'#5aa24c'),(34,'#4d9144'),(64,'#3f7d3a'),(-88,'#356d33'),(88,'#356d33')]:
        o+='<g transform="translate(3 -88) rotate(%d)">%s</g>'%(a,p('M0 0 Q10 -22 2 -48 Q-12 -24 0 0z',cx))
    return o+c(-1,-84,4,'#b5651d')+c(8,-83,4,'#c67a2a')
def tree(c1='#4f8a45',c2='#3b7038'):
    return p('M-4 0 L-3 -34 L4 -34 L5 0z','#6e4a30')+c(0,-52,24,c2)+c(-13,-44,16,c2)+c(-6,-60,18,c1)+c(11,-50,15,c1)
def cypress():return p('M-3 0 h6 v-12 h-6z','#5b4030')+p('M0 -96 Q15 -40 9 -10 Q0 -5 -9 -10 Q-15 -40 0 -96z','#2f5d3d')+p('M0 -96 Q15 -40 9 -10 Q4 -7 2 -7 Q8 -50 0 -96z','#234a30')
def goat(col='#f5ead8'):
    d=shade(col,-.2);return e(0,1,20,3,'#000','opacity=".14"')+''.join(r(x,-13,3.4,13,d) for x in(-13,-7,6,11))+e(0,-20,18,10,col)+p('M14 -24 Q20 -36 27 -34 Q34 -30 32 -26 L22 -20z',col)+l('M23 -34 Q20 -43 14 -41','#7a5a3c',2.4)+c(26,-31,1.2,'#222')+p('M-17 -24 l-6 -5 l3 9z',col)
def camel(load='#a8322a'):
    b='#c9935a';d='#a87443';o=e(6,1,44,4,'#000','opacity=".15"')
    o+=''.join(p('M%d -34 L%d 0 h5 L%d -34z'%(x,x+1,x+9),k) for x,k in((-28,d),(-18,b),(14,d),(24,b)))
    o+=p('M-34 -40 Q-34 -60 -14 -62 Q-4 -86 10 -62 Q32 -62 36 -44 Q46 -46 48 -66 Q48 -84 58 -86 L72 -82 Q74 -76 66 -75 L58 -74 Q60 -50 46 -36 Q30 -28 0 -30 Q-32 -28 -34 -40z',b)
    o+=p('M-34 -40 Q0 -30 36 -44 Q30 -28 0 -30 Q-32 -28 -34 -40z',d)
    o+=p('M-18 -64 L14 -66 L20 -42 L-20 -40z',load)+l('M-17 -58 L17 -60 M-19 -48 L19 -50','#f2b632',2.4)+r(-25,-60,12,20,'#6a4a33',5)+r(14,-62,12,20,'#6a4a33',5)
    return o+c(63,-81,1.4,'#221')+l('M-34 -46 q-6 8 -4 16',d,2.4)
def house(w,h,wall,roof,win='#fbe3a2',st='gable'):
    d=shade(wall,-.18);o=r(0,-h,w,h,wall)+r(w*.72,-h,w*.28,h,d)
    if st=='gable':o+=p('M-5 %f L%f %f L%f %f z'%(-h,w/2,-h-w*.55,w+5,-h),roof)+p('M%f %f L%f %f L%f %f z'%(w/2,-h-w*.55,w+5,-h,w*.72,-h),shade(roof,-.2))
    if st=='step':
        o+=p('M0 %f v-9 h%f v-9 h%f v-9 h%f v9 h%f v9 h%f v9z'%(-h,w*.18,w*.18,w*.28,w*.18,w*.18),roof)
    n=int(h//26)
    for i in range(n):
        for k in(.14,.42,.7):o+=r(w*k,-h+10+i*26,w*.17,13,win,1)
    return o
def cloud(x,y,s,op=.7):return g(x,y,s,'<g opacity="%s">'%op+e(0,0,54,12,'#fff')+c(-18,-9,16,'#fff')+c(8,-14,21,'#fff')+c(30,-6,13,'#fff')+'</g>')
# ---- 天空 ----
TW=W*8
sky=grad('sky',[(0,'#5a3b6e'),(.05,'#c4625f'),(.12,'#f3a45f'),(.24,'#fbd58a'),(.36,'#a9dcd6'),(.5,'#5fb7cf'),(.62,'#8fc1cf'),(.7,'#e2a765'),(.79,'#e9966f'),(.88,'#7c6aa6'),(1,'#22306b')],0,0,1,0)
fade=grad('fade',[(0,'#fff',0),(.55,'#fff6e0',.28),(.8,'#fff6e0',.6)])
O.append(r(0,0,TW,H,sky)+r(0,0,TW,H,fade))
# 日出
D.append('<radialGradient id="sun"><stop offset="0" stop-color="#fffbe6"/><stop offset=".25" stop-color="#ffe59a"/><stop offset="1" stop-color="#ffd35c" stop-opacity="0"/></radialGradient>')
O.append(c(700,300,250,'url(#sun)')+c(700,300,48,'#fff6cf'))
for i in range(26):
    O.append(c(TW-760+random.random()*750,random.random()*170+14,random.choice([1.2,1.7,2.3]),'#fff3c9','opacity=".9"'))
O.append(c(TW-150,92,30,'#fff2c4')+c(TW-138,84,27,'#3a4583'))
for x,y,s in[(1250,90,1.1),(1800,130,.8),(2450,80,1.2),(3050,120,1),(3650,84,1.3),(4300,110,1.1),(4750,70,.8),(6000,84,1.2),(6500,120,.9)]:O.append(cloud(x,y,s))
# 遠山
far=grad('far',[(0,'#8a5a80'),(.12,'#d58a66'),(.25,'#dcb478'),(.38,'#86bdb4'),(.5,'#6fb0bd'),(.62,'#9db9ae'),(.75,'#c98f70'),(.88,'#6d6399'),(1,'#33437d')],0,0,1,0)
mid=grad('mid',[(0,'#5e4060'),(.1,'#a9643f'),(.25,'#c59a54'),(.38,'#5b9a80'),(.5,'#4b9185'),(.62,'#6f9a6b'),(.75,'#9a6a55'),(.88,'#4c4c84'),(1,'#25356c')],0,0,1,0)
O.append(hills(345,95,far,0,TW,5,240)+hills(385,48,mid,0,TW,9,190))
gnd=grad('gnd',[(0,'#6b4a34'),(.08,'#a8683a'),(.2,'#d2a256'),(.32,'#7fa554'),(.45,'#8fb35e'),(.6,'#7aa35a'),(.74,'#8c8a5c'),(.88,'#5b6b7a'),(1,'#33456f')],0,0,1,0)
O.append(hills(420,14,gnd,0,TW,14,240))
def S(n,inner):O.append('<g transform="translate(%d 0)">%s</g>'%((n-1)*W,inner))
# 1 先民
def tent(w,h,a,b):return e(0,2,w*.62,6,'#000','opacity=".18"')+p('M%f 0 L0 %f L%f 0z'%(-w/2,-h,w/2),a)+p('M0 %f L%f 0 H%f z'%(-h,w/2,w*.12),b)+p('M%f 0 L-2 %f L%f 0z'%(-w*.16,-h*.62,w*.12),'#3b2622')+l('M-7 %f L0 %f L8 %f'%(-h-12,-h,-h-12),'#5c3b28',3)+l('M%f %f L%f %f'%(-w*.33,-h*.34,w*.33,-h*.34),'#e8b04a',3)
s=g(200,432,1,tent(210,140,'#b8643c','#8a4329'))+g(395,418,1,tent(130,88,'#cf8a50','#9d5b34'))
fire=e(0,3,60,10,'#ffb347','opacity=".35"')+l('M-20 0 L16 -9 M20 0 L-16 -9','#4a2c1d',7)+p('M-15 -4 Q-20 -26 -4 -40 Q-4 -28 4 -24 Q8 -44 2 -56 Q24 -38 15 -4z','#f26b2a')+p('M-8 -4 Q-9 -20 1 -28 Q9 -16 8 -4z','#ffd75e')
s+=g(520,462,1.15,fire)+g(445,472,1.02,man('#a4552f',2,hat='long',pose='give'))+g(604,470,1.1,man('#7b5836',2,hair='#e8dfd3',trim='#e9c27a',pose='give'),1)+g(662,480,.72,man('#c47a3a',2,pose='up'))+g(384,480,.64,man('#d19a55',2,hat='long'))
s+=g(790,452,1,goat())+g(842,462,.92,goat('#8d6243'),1)+g(748,466,.72,goat('#ead8bd'))+g(900,470,1,man('#5d6f4a',2,hat='kef',trim='#c8a04a'))+l('M918 474 V372 q6 -14 14 -4','#5b3a24',4)
s+=''.join(l('M%d 482 q2 -22 %d -34'%(x,random.randint(-6,8)),'#e0b23c',2.4)+e(x+2,446,3,8,'#f0c75a') for x in range(40,150,11))
S(1,s)
# 2 大河
stone=grad('st',[(0,'#f1cf8d'),(1,'#d59f55')])
s=p('M60 425 L220 236 L380 425z','#e5b463')+p('M220 236 L380 425 L262 425z','#bd8440')+p('M330 428 L440 300 L550 428z','#edc478')+p('M440 300 L550 428 L470 428z','#c78f4b')
z=''
for i,(w,h) in enumerate([(300,40),(230,36),(164,32),(100,30)]):
    y=-sum(q for _,q in[(300,40),(230,36),(164,32),(100,30)][:i]);z+=r(-w/2,y-h,w,h,'#c97f45')+r(w*.2,y-h,w*.3,h,'#a8622f')+''.join(r(k,y-h,7,h,'#b56d39') for k in range(int(-w/2)+16,int(w/2)-10,26))+r(-w/2-3,y-h-4,w+6,6,'#e6ab66')
z+=p('M-22 0 L-9 -138 H9 L22 0z','#edc182')+''.join(l('M%f %f H%f'%(-20+k*.095,-k,20-k*.095),'#b77b45',2) for k in range(8,136,11))
s+=g(735,428,1,z)+g(620,440,1.15,palm())+g(560,446,.85,palm())+g(925,440,1.1,palm())+g(36,446,1.05,palm())
s+=g(250,470,1.05,man('#fbf3e0',3,trim='#2a7f86',pose='carry'))+e(251,426,15,8,'#b5743c')+c(245,421,5,'#e9b96d')+c(253,419,5,'#e0a853')+c(259,422,5,'#e9b96d')
s+=g(330,474,1.02,man('#f6ead0',2,hat='long',trim='#c8402b',pose='give'))+g(400,474,1.02,man('#3b7f8a',3,trim='#f2b632',pose='give'),1)+r(358,436,16,20,'#c98d56',2)+''.join(l('M361 %d h10'%y,'#7a4a28',1.5) for y in(441,446,451))
s+=g(480,480,.66,man('#e9a23b',3,pose='up'))
s+=g(850,474,1.05,man('#a8322a',2,hat='kef'))
S(2,s)
# 3 帝國
col='';mar='#f7eedd';ms='#d8c7a6'
col+=p('M-150 0 h300 v-10 h-300z',ms)+p('M-142 -10 h284 v-10 h-284z',mar)
for x in range(-126,130,42):col+=r(x-8,-118,16,98,mar)+r(x+3,-118,5,98,ms)+r(x-12,-124,24,7,mar)+r(x-12,-24,24,5,mar)
col+=r(-146,-140,292,17,mar)+r(-146,-127,292,4,ms)+p('M-154 -140 L0 -190 L154 -140z','#eddfc3')+p('M-124 -143 L0 -183 L124 -143z','#c97b4a')+c(0,-157,9,'#f2d9a0')
aq=''.join(p('M%d 0 v-96 h62 v96 h-13 v-48 a18 18 0 0 0 -36 0 v48z'%x,'#d9b98a')+p('M%d -100 h62 v-40 h-62z M%d -100 v-14 a9 9 0 0 1 18 0 v14z M%d -100 v-14 a9 9 0 0 1 18 0 v14z'%(x,x+8,x+36),'#cfab78','fill-rule="evenodd"') for x in range(0,310,62))+r(-4,-147,318,8,'#e6cda3')
s=g(620,424,1,aq)+g(230,428,1.05,col)+g(52,436,1.15,cypress())+g(420,436,1.05,cypress())+g(455,440,.8,cypress())
road=p('M470 540 Q560 470 700 440 L760 440 Q690 476 650 540z','#cbb592')+''.join(l('M%d %d q14 -5 26 0'%(random.randint(530,660),y),'#a48f6e',2) for y in range(462,536,9))
s+=road+g(560,488,1.1,man('#f6efe0',1,trim='#8c2f2b',hat='wreath',pose='give'))+g(645,480,1.04,man('#8a5a35',2,hair='#4a3a30',hat='kef',trim='#d9b27a',pose='give'),1)+r(596,424,16,11,'#f9ecc9',2)
s+=g(330,486,1.02,man('#6d2c74',2,hat='scarf',trim='#e3b5e6',pose='carry'))+p('M316 442 h30 v12 h-30z','#7b2a86')+l('M316 448 h30','#b97ac0',1.6)
s+=g(400,490,.68,man('#e2a34a',1,pose='up'))+g(830,486,1.06,man('#b7352d',1,hat='bun',trim='#2b3a55',pose='carry'))+r(818,436,26,13,'#e8c98a',2)+''.join(l('M%d 437 v11'%x,'#a07a3c',1) for x in range(821,844,4))+g(902,490,.98,man('#34547a',1,hat='bun',trim='#e9d9ae'))
s+=p('M120 496 q-12 -10 -7 -26 q-4 -8 4 -11 h16 q8 3 4 11 q5 16 -7 26z','#b5562f')+l('M110 474 q14 5 28 0','#f3d5a0',2)+p('M150 498 q-10 -9 -6 -22 q-3 -6 4 -9 h12 q7 3 4 9 q4 13 -6 22z','#c9703d')
S(3,s)
# 4 絲路
pag='';y=0
for i in range(6):
    w=118-i*14;pag+=r(-w*.34,y-34,w*.68,34,'#b8382e')+r(w*.12,y-34,w*.22,34,'#8f2822')+''.join(r(k*w*.2-4,y-25,8,17,'#fbd98a',1) for k in(-1,0,1))+p('M%f %f Q%f %f %f %f H%f Q%f %f %f %f z'%(-w*.62,y-32,-w*.4,y-36,-w*.33,y-46,w*.33,w*.4,y-36,w*.62,y-32),'#2f6b66')+l('M%f %f Q%f %f %f %f'%(-w*.62,y-32,0,y-37,w*.62,y-32),'#e7b84e',2.4);y-=46
pag+=l('M0 %d V%d'%(y,y-34),'#e7b84e',4)+c(0,y-14,6,'#e7b84e')+c(0,y-34,4,'#e7b84e')
tq='#1f9aa0'
mos=r(-104,-96,208,96,'#e9cf9e')+r(56,-96,48,96,'#cfae78')+p('M-52 0 v-88 h104 v88z','#2a7f9a')+p('M-32 0 v-46 q0 -30 32 -40 q32 10 32 40 v46z','#f3deb0')+p('M-20 0 v-38 q0 -20 20 -28 q20 8 20 28 v38z','#5b4632')+r(-30,-122,60,28,'#e3c48d')+p('M-38 -120 C-50 -168 -14 -182 0 -206 C14 -182 50 -168 38 -120z',tq)+p('M0 -206 C14 -182 50 -168 38 -120 H14 C26 -160 12 -184 0 -206z','#157278')+''.join(l('M%d -121 Q%d -168 0 -200'%(k,k*1.15),'#8fdadb',1.6) for k in(-24,-9,9,24))
for x in(-126,126):mos+=r(x-9,-168,18,168,'#e2c38b')+r(x+2,-168,7,168,'#c4a067')+r(x-13,-174,26,8,tq)+p('M%d -174 q0 -16 11 -24 q11 8 11 24z'%(x-11),tq)+''.join(l('M%d %d l16 8'%(x-8,-160+k*20),'#1f9aa0',2.4) for k in range(7))
s=g(200,430,1.05,pag)+g(680,430,1,mos)+g(66,444,1.1,tree())+g(330,444,1,tree('#6aa653','#4d8a43'))+g(905,440,1,palm())
s+=g(560,494,1.02,camel('#a8322a'))+g(425,488,.96,camel('#2f5f9c'))+l('M465 416 Q488 432 508 440','#6a4a33',2)
s+=g(668,496,1.08,man('#25706f',2,hat='turban',trim='#f2b632',pose='give'))+g(748,494,1.08,man('#c23b52',1,hat='bun',trim='#ffe0a0',pose='give'),1)+p('M698 436 q12 -8 22 0 l-3 9 h-16z','#e8f1ef')+l('M704 430 q3 -5 0 -9 M712 430 q3 -5 0 -9','#fff',1.8,'opacity=".8"')
s+=g(290,496,1.02,man('#4461a0',1,hat='bun',trim='#dfe6f5'))+g(242,500,.68,man('#e0803a',1,hat='bun',pose='up'))+l('M230 440 q-18 -60 -8 -96','#7a5230',1.2)+p('M222 344 l-15 -20 l17 -17 l14 20z','#e24a3b')+p('M224 307 l14 20 l-16 17z','#f2b632')+l('M207 324 q-14 8 -10 22','#e24a3b',2)
S(4,s)
# 5 航海
sea=grad('sea',[(0,'#3f9fb4'),(1,'#1f6f8d')])
ship=p('M-120 -8 L-134 -54 H-96 V-38 H78 L112 -56 L150 -60 Q128 -14 96 0 H-104z','#7a4527')+p('M-126 -26 Q0 -10 132 -34 Q118 -10 96 0 H-104 L-120 -8z','#5c3019')+l('M-132 -48 H-97 M-97 -34 H80','#e4a94a',3)+''.join(r(x,-27,9,8,'#2d1a10',1) for x in range(-86,80,26))
for x,h in((-72,150),(-2,196),(66,156)):
    ship+=l('M%d -36 V-%d'%(x,h+34),'#4b2c19',5)
    for k in range(3 if x==-2 else 2):
        w=46-k*9+(8 if x==-2 else 0);yy=-60-k*54;ship+=p('M%d %d Q%d %d %d %d Q%d %d %d %d Q%d %d %d %d z'%(x-w,yy,x-w+16,yy-24,x-w+4,yy-48,x+8,yy-56,x+w-4,yy-48,x+w+18,yy-22,x+w,yy,),'#fdf4de')+p('M%d %d Q%d %d %d %d L%d %d Q%d %d %d %d z'%(x+w*.4,yy-52,x+w*.7,yy-52,x+w-4,yy-48,x+w,yy,x+w*.8,yy+1,x+w*.45,yy),'#e0cda6')
    ship+=p('M%d -%d q16 -8 30 0 v10 q-14 -8 -30 0z'%(x,h+34),'#c8402b')
s=r(0,430,560,110,sea)+''.join(l('M%d %d q14 -7 28 0 t28 0'%(random.randint(0,470),y),'#bfe6ea',2,'opacity=".55"') for y in range(444,500,7) for _ in(0,1))+g(230,462,1.05,ship)
mill=p('M-30 0 L-19 -104 H19 L30 0z','#b9694a')+p('M8 -104 H19 L30 0 H12z','#94492f')+p('M-23 -104 Q0 -136 23 -104z','#44505e')+r(-7,-26,14,26,'#4a2c1d',2)+r(-6,-76,12,14,'#fbe3a2',1)
mill+='<g transform="translate(0 -108) rotate(24)">'+''.join('<g transform="rotate(%d)">%s</g>'%(a,l('M0 0 V-88','#5d3b25',4)+r(2,-88,19,66,'#fbf1dc')+''.join(l('M2 %d h19'%k,'#b99e72',1.2) for k in range(-80,-22,11))) for a in(0,90,180,270))+'</g>'+c(0,-108,6,'#3a2417')
s+=p('M520 432 H960 V540 H560 Q590 480 520 432z','#7aa257')+g(610,440,1.05,mill)
for i,(w,h,a,b,t) in enumerate([(56,108,'#c8583f','#8c3327','step'),(50,126,'#e3b063','#a8552f','step'),(58,98,'#5f8f95','#33565e','gable'),(50,118,'#d98b6a','#7a3a2c','step')]):s+=g(700+i*60,440,1,house(w,h,a,b,st=t))
s+=g(660,502,1.08,man('#2b3f63',0,hair='#8a5a2c',hat='tri',trim='#e9c46a',pose='give'))+g(738,500,1.06,man('#a4333d',0,hair='#6b3d1c',hat='mob',trim='#fff2d8',pose='carry'))+p('M724 440 l14 -5 l14 5 v13 l-14 -4 l-14 4z','#fffaf0')+l('M738 436 v13','#b99a68',1.4)
s+=g(812,504,.72,man('#dca43f',0,hair='#b5742f',pose='up'))+g(884,500,1.05,man('#3e7a55',4,trim='#f2c14e',hat='scarf'))+p('M575 512 h48 v-20 h-48z','#a66a38')+p('M575 492 h48 l-6 -9 h-36z','#c98a4f')+c(588,484,6,'#d6402f')+c(600,482,6,'#e8a02c')+c(612,484,6,'#d6402f')
S(5,s)
# 6 工業
def smoke(x,y):return ''.join(c(x+k*22,y-k*17-random.random()*8,11+k*5.5,'#fff','opacity="%.2f"'%(.6-k*.075)) for k in range(6))
fac=r(0,-104,250,104,'#a5513b')+r(170,-104,80,104,'#833b2b')+''.join(p('M%d -104 v-32 l50 32z'%x,'#6f7f86') for x in(0,50,100,150,200))+''.join(r(x,-84+k*38,20,24,'#ffdf8a',1) for x in range(12,240,31) for k in(0,1))
s=smoke(96,190)+smoke(196,214)+p('M82 424 L90 196 H112 L120 424z','#8c4230')+r(86,190,30,10,'#5c2a1e')+p('M182 424 L190 220 H212 L220 424z','#9a4b36')+r(186,214,30,10,'#5c2a1e')+g(20,430,1,fac)
for i in range(6):s+=g(300+i*52,434,1,house(50,72+(i%2)*10,['#b9694a','#c98662','#a85a44'][i%3],'#4c4550'))
rail=r(300,470,660,6,'#4b3b34')+''.join(r(x,474,12,8,'#6b4c38') for x in range(302,960,24))
eng=r(0,-60,104,36,'#1f5b4a',8)+r(0,-60,104,10,'#3a8a70',5)+r(-50,-84,54,62,'#a8322a',3)+r(-58,-92,70,10,'#2b2a30',3)+r(-40,-74,30,22,'#ffe6a0',2)+p('M74 -60 l-5 -34 h22 l-5 34z','#2b2a30')+r(66,-98,28,8,'#e3ad3e',2)+c(42,-62,10,'#e3ad3e')+r(-54,-24,166,8,'#2b2a30')+p('M112 -24 l20 22 h-24z','#a8322a')+''.join(c(x,-12,q,'#2b2a30')+c(x,-12,q*.62,'#c8402b')+c(x,-12,3,'#f2d28a') for x,q in((-32,15),(6,15),(44,15),(78,11),(98,11)))+l('M-32 -8 H44','#f2d28a',3.4)+c(106,-42,7,'#fff3b8')
car=''.join(r(-176-k*122,-76,112,54,['#c98b2e','#3d5f8f'][k],5)+r(-180-k*122,-84,120,10,'#3a3036',4)+''.join(r(-168-k*122+j*26,-66,18,20,'#fff0be',2) for j in range(4))+''.join(c(-156-k*122+j*70,-12,11,'#2b2a30')+c(-156-k*122+j*70,-12,5,'#b9a27a') for j in(0,1)) for k in(0,1))
s+=rail+g(770,472,1.02,car+eng)+smoke(836,356)
s+=g(150,508,1.08,man('#2f3542',0,hair='#54341f',hat='top',trim='#8f99a8'))+g(214,508,1.06,man('#7a3f74',0,hair='#6b3d1c',hat='wide',trim='#f3d8ea'))+g(276,512,.7,man('#8a7a5c',1,hat='cap',trim='#5d5340',pose='carry'))+g(82,510,1,man('#6d7a4f',3,hat='cap',trim='#c9b98a'))
s+=l('M360 510 V404','#2b2a30',5)+p('M349 404 l4 -24 h14 l4 24z','#ffe28a')+p('M347 380 h26 l-13 -13z','#2b2a30')+c(360,392,34,'#ffe28a','opacity=".22"')
S(6,s)
# 7 二十世紀
def tower(x,w,h,col,wn='#ffe39a',crown=1):
    o=r(x,430-h,w,h,col)+r(x+w*.68,430-h,w*.32,h,shade(col,-.2))
    if crown:o+=r(x+w*.16,430-h-24,w*.68,24,col)+r(x+w*.32,430-h-44,w*.36,20,shade(col,.12))+l('M%f %f V%f'%(x+w/2,430-h-44,430-h-86),shade(col,.3),3.4)
    for yy in range(int(430-h+12),420,17):
        for xx in range(int(x+7),int(x+w-8),13):
            if random.random()<.78:o+=r(xx,yy,6,9,wn if random.random()<.7 else shade(col,.25))
    return o
s=tower(70,82,176,'#8d5f78')+tower(210,96,262,'#6d6a94')+tower(325,72,150,'#a86c6a',crown=0)+tower(420,86,214,'#7f5f8c')+tower(530,64,128,'#a5767c',crown=0)
s+=tower(160,48,110,'#b57f74',crown=0)
pl=p('M-96 0 Q-90 -17 -40 -18 H70 Q100 -14 106 0 Q92 13 40 13 H-50 Q-90 12 -96 0z','#fdfbf3')+p('M-96 0 Q-90 12 -50 13 H40 Q92 13 106 0 z','#cfd6e4')+p('M-92 -6 L-116 -46 H-94 L-62 -14z','#c8402b')+p('M4 4 L-38 50 H-14 L44 4z','#e6eaf2')+p('M10 -14 L-10 -42 H6 L40 -14z','#bfc9da')+''.join(c(x,-5,3.4,'#3a5a88') for x in range(-52,72,13))+p('M80 -11 q13 2 17 7 h-19z','#3a5a88')
s+='<g transform="translate(700 128) rotate(-9)">%s</g>'%pl+l('M480 176 Q560 166 588 150','#fff',4,'opacity=".6"')
s+=r(0,470,960,34,'#5b5560')+''.join(r(x,485,34,4,'#f5dc9a') for x in range(8,960,66))
def auto(col):return e(0,2,72,5,'#000','opacity=".22"')+p('M-70 -8 Q-74 -30 -52 -33 L-30 -36 Q-18 -60 4 -60 H18 Q40 -58 48 -36 Q72 -34 72 -16 V-8z',col)+p('M-70 -8 Q-72 -20 -66 -22 H72 V-8z',shade(col,-.18))+p('M-22 -37 Q-14 -53 2 -53 V-37z M8 -37 V-53 H18 Q32 -52 39 -37z','#e3f3f6')+''.join(c(x,-7,13,'#26232a')+c(x,-7,6,'#e9e4d6') for x in(-40,42))+c(69,-24,4.500,'#fff3b8')+l('M-68 -21 H70','#fff3dc',2)
s+=g(190,492,1,auto('#d6452f'))+g(430,494,1,auto('#2f8f93'),1)
sh=r(0,-92,190,92,'#efe2c8')+r(0,-92,190,20,'#c8402b')+''.join(r(k*19,-72,19,14,'#c8402b' if k%2 else '#fff8ea') for k in range(10))+r(12,-50,72,36,'#cfeaf0',2)+r(100,-52,30,52,'#7a4a30',2)+r(140,-50,38,36,'#cfeaf0',2)+r(24,-42,24,18,'#3a3340',2)+r(27,-39,18,12,'#9ad0ef')+l('M36 -42 l-7 -10 M36 -42 l7 -10','#3a3340',2)
s+=g(735,440,1.05,sh)
s+=g(622,516,1.08,man('#e9b93c',0,hair='#5a351c',hat='long',trim='#fff',pose='give'))+g(702,516,1.1,man('#3a5a9a',4,hat='cap',trim='#e9e4d6',pose='give'),1)+c(662,456,11,'#e0762c')+l('M651 456 h22 M662 445 v22','#6d3312',1.4)
s+=g(880,518,1.05,man('#e07a94',1,hat='bun',trim='#fff'))+g(832,520,.7,man('#4aa06a',1,pose='up'))+g(56,520,1.04,man('#8a4fa0',3,hat='scarf',trim='#f6c453'))
S(7,s)
# 8 今天
def glass(x,w,h,col,shape=0):
    y=430-h;o=p({0:'M%d 430 V%d H%d V430z'%(x,y,x+w),1:'M%d 430 V%d Q%d %d %d %d V430z'%(x,y+36,x+w//2,y-22,x+w,y+10),2:'M%d 430 L%d %d L%d %d L%d 430z'%(x,x+w//5,y,x+w*3//5,y-26,x+w)}[shape],col)
    for yy in range(y+(44 if shape else 14),420,15):
        for xx in range(x+8+(w//5 if shape==2 else 0),x+w-12-(w//3 if shape==2 else 0),12):
            if random.random()<.62:o+=r(xx,yy,8,7,random.choice(['#ffe08a','#ffd06a','#bfe9f2','#fff3cf']),1,'opacity="%.2f"'%random.uniform(.55,1))
    return o
s=glass(20,80,170,'#35508c')+glass(118,74,250,'#2b6d91',1)+glass(212,66,190,'#4a4f93')+glass(296,88,306,'#27578c',2)+glass(402,72,206,'#3a6f8f',1)+glass(492,60,150,'#4d5a9b')
for x,k in((640,1),(742,.8),(860,1.12)):
    s+=g(x,430,k,p('M-3.500 0 L-2 -164 H2 L3.500 0z','#eef2fa')+'<g transform="translate(0 -164) rotate(%d)">'%(x%70)+''.join('<g transform="rotate(%d)">%s</g>'%(a,p('M-2 0 Q-7 -28 0 -74 Q4 -28 2 0z','#fff')) for a in(0,120,240))+'</g>'+c(0,-164,5,'#cfd8ea'))
s+=r(0,400,960,9,'#8b97b8')+''.join(r(x,409,12,34,'#76839f') for x in range(40,960,110))
tr=p('M-300 -2 V-46 H196 Q262 -40 296 -8 Q298 -2 288 -2z','#fbfdff')+p('M-300 -2 V-14 H291 Q299 -2 288 -2z','#0f9a94')+p('M206 -41 Q240 -36 262 -24 H214z','#27406b')+''.join(r(x,-37,24,14,'#27406b',3) for x in range(-288,190,34))+l('M-300 -18 H280','#f2b632',2.6)
s+=g(560,401,1,tr)
s+=g(66,508,1.1,man('#c8402b',2,hat='scarf',trim='#f7d98b'))+g(132,510,1.1,man('#2f7fa8',4,trim='#f7d98b',pose='give'))+g(212,512,1.08,man('#f0b63a',1,hat='long',trim='#c8402b',pose='give'),1)+g(172,516,.68,man('#5fae6a',3,pose='up'))
s+=p('M330 520 h230 l-14 -14 h-202z','#b98352')+r(330,520,230,8,'#8f5f38')+r(350,528,10,12,'#7a4d2c')+r(530,528,10,12,'#7a4d2c')
s+=''.join(e(x,506,15,4,'#fff')+q for x,q in((372,c(366,500,5,'#d6402f')+c(376,499,5,'#e8a02c')),(414,p('M402 505 q12 -16 24 0z','#f6ecd4')),(456,e(456,501,11,5,'#c98a4f')),(500,c(495,500,5,'#5fae6a')+c(505,500,5,'#5fae6a')),(534,p('M526 505 v-12 h15 v12z','#6b3a22'))))
s+=g(322,520,1.1,man('#7a3f8c',1,hat='bun',trim='#ffd9ec',pose='give'))+g(406,500,1.0,man('#1f8a7a',4,hat='turban',trim='#f2b632'))+g(486,500,1.0,man('#e0662a',0,hair='#a8672c',hat='long',trim='#fff2d8'))+g(572,520,1.1,man('#32528f',2,hat='kef',trim='#f2b632',pose='give'),1)
s+=g(690,512,1.1,man('#b3202c',4,hat='bald',hair='#1d1512',trim='#4fc3d9',pose='up'))+g(756,510,1.08,man('#e9e4d6',1,hat='cone',trim='#3e9a6a'))+g(826,512,1.08,man('#2a6fb5',1,hat='cap',trim='#e8542f'))+g(896,514,.7,man('#f08aa8',0,hair='#c98a3c',pose='up'))
S(8,s)
# 恩典的金線
d='M0 536 '
x=0
while x<TW:
    d+='Q%d %d %d %d '%(x+120,518,x+240,532);x+=240
    d+='Q%d %d %d %d '%(x+120,545,x+240,530);x+=240
gold=grad('au',[(0,'#fff0a8'),(.5,'#ffd24a'),(1,'#fff3b8')],0,0,1,0)
O.append(l(d,'#ffd24a',16,'opacity=".28"')+l(d,gold,5))
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d"><defs>%s</defs>%s</svg>'%(TW,H,''.join(D),''.join(O))
io.open(R+'/img/river.svg','w').write(svg)
for n in range(8):
    io.open('/tmp/s%d.svg'%(n+1),'w').write(svg.replace('viewBox="0 0 %d %d"'%(TW,H),'viewBox="%d 0 %d %d" width="960" height="540"'%(n*W,W,H)))
print(len(svg)//1024,'KB')

# 三十個民族的人物
PP=[('cn','#c8352b',1,'bun','#f2c84b',''),('tw','#2f6fae',1,'flower','#f7e2a6','give'),('ab','#a8322a',2,'band','#f2f0e6','up'),('jp','#d06a86',0,'bun','#f6e7c8',''),('kr','#8fb8d8',1,'gat','#e8578a',''),
('mn','#2a6fb5',1,'point','#f2b632',''),('vn','#f0f0ea',1,'cone','#5a8f2e',''),('th','#d28a00',2,'flower','#7a2a6e','carry'),('ph','#f4ecd8',2,'wide','#c99a4a',''),('id','#8a4b22',2,'peci','#e8b85a',''),
('my','#00897b',2,'peci','#f2d27a','give'),('in','#e08a00',3,'turban','#c2185b','carry'),('ir','#1f8a8a',1,'scarf','#b84a62',''),('tr','#a8323f',1,'cap','#f0d9a8','give'),('ar','#f3ead8',2,'kef','#b5651d','give'),
('il','#e9edf5',1,'kipa','#2c5aa0','carry'),('eg','#fbf3e0',2,'turban','#1f8a8a',''),('et','#fbfaf4',3,'scarf','#2e8b57','give'),('gh','#d4a017',4,'wrap','#1f7a44',''),('ke','#c0282f',4,'bald','#49b3d6','up'),
('gr','#eef3f8',1,'wreath','#2a7fc0',''),('it','#2f7d4f',1,'','#f2ead8','give'),('de','#6d5a3a',0,'cap','#c8402b',''),('gb','#32407b',0,'top','#c8a24a',''),('se','#1f5fbf',0,'point','#d9342b',''),
('us','#3b5ba5',4,'wide','#f0e6d2',''),('mx','#c2185b',2,'som','#3fae7a','up'),('pe','#a0522d',2,'chullo','#f2b632',''),('iu','#3f8fb0',1,'hood','#f4ead6',''),('nz','#5b3a26',2,'feather','#e9dfc8',''),
('ha','#a3264a',1,'long','#f2d27a','give'),('kz','#1a7f9c',1,'point','#f2d27a',''),('np','#c8402b',2,'peci','#f0d9a8','carry'),('pk','#f0f0e6',2,'scarf','#2d6a3e',''),('ng','#3b5aa8',4,'wrap','#f2b632','up'),('za','#b5562f',4,'band','#f2d27a',''),
('fr','#2f3f7a',0,'peci','#f3ead8','give'),('es','#c2352b',1,'flower','#22222c','up'),('ru','#f3ead8',0,'mob','#c8352b','carry'),('br','#1c9a4f',3,'','#f2d02a','up'),('gt','#6f2c91',2,'long','#f28a32','carry'),('to','#a61e2e',3,'flower','#d9b27a','')]
import json
HAIR={'fr':'#7a4a28','ru':'#b5803c','de':'#a8672c','se':'#c99a4a','gb':'#6b3d1c'}
fig={k:'<svg viewBox="-34 -122 68 128" aria-hidden="true">'+man(robe,sk,HAIR.get(k,'#2a1d18'),hat,tr,pose)+'</svg>' for k,robe,sk,hat,tr,pose in PP}
if not os.path.isdir(R+'/src/gen'):os.makedirs(R+'/src/gen')
json.dump(fig,io.open(R+'/src/gen/fig.json','w'))
io.open('/tmp/pp.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="700" viewBox="0 0 800 470"><rect width="800" height="470" fill="#f3efe9"/>'+''.join(g(45+(i%15)*51,140+(i//15)*150,1,man(a[1],a[2],HAIR.get(a[0],'#2a1d18'),a[3],a[4],a[5])) for i,a in enumerate(PP))+'</svg>')
