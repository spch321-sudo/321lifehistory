# -*- coding: utf-8 -*-
# 321生活文明史：python3 tools/build.py
import json,re,os,io,time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));CUV=os.environ.get('CUV321','/home/claude/cuv')
VER='2.0.'+time.strftime('%Y%m%d%H%M',time.gmtime(time.time()+8*3600))
def rd(p):return io.open(ROOT+'/'+p,encoding='utf-8').read()
def wr(p,s):
    p=ROOT+'/'+p;os.makedirs(os.path.dirname(p),exist_ok=True);io.open(p,'w',encoding='utf-8').write(s)
def lines(p):return [l.strip() for l in rd(p).split('\n') if l.strip() and not re.match(r'^#(?!#)',l)]
toc=json.load(io.open(CUV+'/toc.json',encoding='utf-8'));AB={}
for b in toc:AB[b['azh']]=b;AB[b['zh']]=b
SH={};VS={};BAD=[]
def verse(b,c,v):
    if b['shard'] not in SH:SH[b['shard']]=json.load(io.open(CUV+'/%s.json'%b['shard'],encoding='utf-8'))
    out=[];cur=None
    for para in SH[b['shard']][b['id']][c-1]:
        for i in range(1,len(para)-1,2):
            if para[i]!=0:cur=para[i]
            if cur==v:out.append(para[i+1])
    return re.sub(r'\s+','',re.sub('〔[^〕]*〕','',''.join(out)))
def ref(r):
    r=r.strip();m=re.match(r'^(\S+?) ?(\d+):(\d+)(?:-(\d+))?$',r)
    if r in VS:return r
    b=AB[m.group(1)];c,v1=int(m.group(2)),int(m.group(3));v2=int(m.group(4) or v1);t=[verse(b,c,v) for v in range(v1,v2+1)]
    if not all(t):BAD.append(r)
    x=''.join(t)
    if x.count('」')>x.count('「'):x=x.rstrip('」')
    if x.count('』')>x.count('『'):x=x.rstrip('』」')
    if x.count('「')>x.count('」') and x[0]=='「':x=x[1:]
    VS[r]=[b['zh']+' %d:%d%s'%(c,v1,'-%d'%v2 if v2!=v1 else ''),x];return r
sp=lambda l,n:(lambda p:p if len(p)==n else BAD.append('欄數 '+l[:24]) or p)([x.strip() for x in l.split('|')])
KS='食衣住行育樂'
def parse(base):
    eras=[dict(n=p[1],y=p[2],s=p[3]) for p in (sp(l,4) for l in lines(base+'eras.txt'))]
    life={k:[] for k in KS};cur=None
    for l in lines(base+'life.txt'):
        if l.startswith('## '):p=sp(l[3:],4);cur={'t':p[2],'s':p[3],'p':''};life[p[0]].append(cur);assert int(p[1])==len(life[p[0]])
        else:cur['p']+=l
    assert all(len(v)==8 for v in life.values())
    L={p[0]:dict(t=p[1],v=ref(p[2]),s=p[3],d=p[4]) for p in (sp(l,5) for l in lines(base+'lines.txt'))}
    P=[];ls=lines(base+'peoples.txt')
    for i in range(0,len(ls),9):
        p=sp(ls[i][1:],6);P.append(dict(id=p[0],n=p[1],ct=p[2],ll=[float(x) for x in p[3].split(',')],s=p[4],c=p[5],six=ls[i+1:i+7],g=ls[i+7],pray=ls[i+8]))
    M=[dict(h=p[0],n=p[1],w=p[3],ll=[float(x) for x in p[4].split(',')],d=p[5]) for p in (sp(l,6) for l in lines(base+'morning.txt'))]
    MD=[dict(k=p[0],t=p[1],a=p[2],b=p[3],c=p[4]) for p in (sp(l,5) for l in lines(base+'modern.txt'))]
    F=[dict(n=p[1],u=p[2],d=p[3],s=p[4],b=[[a.split('=')[0],float(a.split('=')[1])] for a in p[5].split(';') if a],bu=p[6].replace('歲',' 歲')) for p in (sp(l,7) for l in lines(base+'facts.txt'))]
    for f in F:
        for b in f['b']:
            if b[1]==int(b[1]):b[1]=int(b[1])
    G=[]
    for l in lines(base+'grace.txt'):
        if l.startswith('## '):p=sp(l[3:],3);G.append(dict(id=int(p[0]),t=p[1],s=p[2],b=[],ask=[],pray=''))
        elif l.startswith('V:'):G[-1]['b'].append(['v',ref(l[2:])])
        elif l.startswith('ASK:'):G[-1]['ask'].append(l[4:].strip())
        elif l.startswith('PRAY:'):G[-1]['pray']=l[5:].strip()
        else:G[-1]['b'].append(['p',l])
    Q=[sp(l,6) for l in lines(base+'quiz.txt')]
    cur=None
    for l in lines(base+'deep.txt'):
        if l.startswith('## '):p=l[3:].split('|');cur=life[p[0]][int(p[1])-1];cur['d']=[]
        else:cur['d'].append(l)
    assert all(len(c.get('d',[]))==3 for v in life.values() for c in v)
    X={p[0]:p for p in (sp(l,6) for l in lines(base+'more.txt'))}
    for p in P:x=X[p['id']];p.update(hi=x[1],mn=x[2],fe=x[3],say=x[4],ln=x[5])
    TR=[]
    for l in lines(base+'trips.txt'):
        if l.startswith('## '):
            p=sp(l[3:],4);TR.append(dict(id=p[0],t=p[1],s=p[2],r=[[a.split(',')[0],float(a.split(',')[1]),float(a.split(',')[2])] for a in p[3].split(';')],b=[],gr=''))
        elif l.startswith('GR:'):TR[-1]['gr']=l[3:].strip()
        else:TR[-1]['b'].append(l)
    RI=[]
    for l in lines(base+'rites.txt'):
        if l.startswith('## '):p=sp(l[3:],5);RI.append(dict(id=p[0],t=p[1],s=p[2],f=p[3].split(','),c=p[4],b=[],ask=[]))
        elif l.startswith('V:'):RI[-1]['b'].append(['v',ref(l[2:])])
        elif l.startswith('ASK:'):RI[-1]['ask'].append(l[4:].strip())
        else:RI[-1]['b'].append(['p',l])
    IS=[]
    for l in lines(base+'issues.txt'):
        if l.startswith('## '):p=sp(l[3:],3);IS.append(dict(id=p[0],t=p[1],s=p[2],a='',b='',v='',d=''))
        elif l.startswith('V:'):IS[-1]['v']=ref(l[2:])
        elif l.startswith('DO:'):IS[-1]['d']=l[3:].strip()
        elif not IS[-1]['a']:IS[-1]['a']=l
        else:IS[-1]['b']=l
    LE=[dict(id=p[0],t=p[1],s=p[7],l=p[2],ice=p[3],v=ref(p[4]),q=[p[5],p[6]],d=p[7]) for p in (sp(l,8) for l in lines(base+'lessons.txt'))]
    for r in('徒 17:26-27','詩 24:1'):ref(r)
    return dict(eras=eras,life=life,lines=L,peoples=P,morning=M,modern=MD,facts=F,grace=G,quiz=Q,trips=TR,rites=RI,issues=IS,lessons=LE,fig=json.load(open(ROOT+'/src/gen/fig.json')))
T=parse('src/');T['verses']=VS
def dump(o):return json.dumps(o,ensure_ascii=False,separators=(',',':'))
wr('data/text.json',dump(T))
tpl=rd('tools/index.html').replace('@@UPD@@',rd('tools/upd.js')).replace('@@VER@@',VER)
wr('index.html',tpl.replace('@@LANG@@','tc').replace('@@SWT@@','繁'));wr('sw.js',rd('tools/sw.js').replace('@@VER@@',VER));wr('version.json',json.dumps({'v':VER}))
man=dict(name='321生活文明史',short_name='321生活文明史',description='食衣住行育樂，看見上帝在萬國萬民的恩典',start_url='./index.html',scope='./',display='standalone',background_color='#9e2b33',theme_color='#9e2b33',lang='zh-TW',icons=[dict(src='icon-192.png',sizes='192x192',type='image/png',purpose='any'),dict(src='icon-512.png',sizes='512x512',type='image/png',purpose='any'),dict(src='icon-maskable-512.png',sizes='512x512',type='image/png',purpose='maskable')])
wr('manifest.json',dump(man))
from opencc import OpenCC
c1=OpenCC('tw2sp');c0=OpenCC('tw2s')
WORDS=[('祕鲁','秘鲁'),('瑪','玛')]
def sc(s):
    s=c1.convert(s)
    for a,b in WORDS:s=s.replace(a,b)
    return s
T2=json.loads(sc(dump({k:v for k,v in T.items() if k!='verses'})));T2['verses']={c1.convert(k):[c0.convert(x) for x in v] for k,v in VS.items()}
T2['lines']={k:v for k,v in T2['lines'].items()};wr('sc/data/text.json',dump(T2))
h=sc(tpl)
for a,b in [('lang="zh-TW"','lang="zh-CN"'),('href="favicon.png"','href="../favicon.png"'),('href="apple-touch-icon.png"','href="../apple-touch-icon.png"'),('href="spk.css','href="../spk.css'),('src="tts321.js','src="../tts321.js'),('src="bgm321.js','src="../bgm321.js'),("s.src='pron321.js","s.src='../pron321.js"),('content="img/cover-tc.jpg"','content="../img/cover-tc.jpg"'),('src="img/cover-tc.jpg"','src="../img/cover-tc.jpg"'),("'img/e'","'../img/e'"),('src="img/e','src="../img/e'),('@@LANG@@','sc'),('@@SWT@@','繁'),("icon:'icon-512.png'","icon:'../icon-512.png'"),("'version.json?t='","'../version.json?t='"),("register('sw.js',","register('../sw.js',"),("REF321.init({lang:'tc'})","REF321.init({lang:'sc'})"),("script:'tc'","script:'sc'"),("STD321='tw'","STD321='cn'"),("lang:'zh-TW'","lang:'zh-CN'"),("'data/map.json'","'../data/map.json'"),('family=Noto+Serif+TC','family=Noto+Serif+SC'),('"Noto Serif TC","Songti TC","PMingLiU"','"Noto Serif SC","Songti SC","SimSun"')]:
    if a not in h:print('!! 簡體樣板找不到',a)
    h=h.replace(a,b)
wr('sc/index.html',h)
m2=json.loads(sc(dump(man)));m2['lang']='zh-CN'
for ic in m2['icons']:ic['src']='../'+ic['src']
wr('sc/manifest.json',dump(m2))
exec(rd('tools/build_en.py'))
P=T['peoples'];M=T['morning'];G=T['grace'];Q=T['quiz'];life=T['life']
print('版本',VER,'民族',len(P),'早晨',len(M),'短文',len(G),'題庫',len(Q),'經文',len(VS),'字數',len(re.findall('[\u3400-\u9fff]',dump(T))))
if BAD:print('!!',BAD)
# 內文引號裡的經文片段核對（人工挑選）
