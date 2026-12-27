# 英文版：由 build.py 最後 exec。譯文在 src/en/*.txt，與中文來源逐行對齊；經文用 World English Bible（公有領域）
WEB=os.environ.get('WEB321','/home/claude/web')
def _en():
    if not os.path.exists(WEB+'/law.json'):print('!! 找不到英文聖經（WEB），略過英文版');return
    CJK=re.compile('[\u3400-\u9fff]')
    for f in('eras','life','lines','peoples','morning','modern','facts','quiz','grace','deep','more','trips','rites','issues','lessons'):
        a,b=lines('src/%s.txt'%f),lines('src/en/%s.txt'%f)
        if len(a)!=len(b):print('!! 英文行數',f,len(a),len(b));return
        for i,(x,y) in enumerate(zip(a,b)):
            if x.count('|')!=y.count('|'):print('!! 英文欄數',f,i+1,y[:40])
            if y[:2]!='V:' and f not in('more','lessons') and y[:2]!='##' and CJK.search(y[4:]) and not re.match(r'^.\|[^|]*\|\S+ \d+:[\d-]+\|',y):print('!! 英文有中文',f,i+1,y[:40])
    E=parse('src/en/');wb={}
    for sh in('law','hist','poet','proph','nt'):wb.update(json.load(io.open(WEB+'/%s.json'%sh,encoding='utf-8')))
    def wv(bid,c,v):
        cur=None;out=[]
        for para in wb[bid][c-1]:
            for i in range(1,len(para)-1,2):
                if para[i]:cur=para[i]
                if cur==v:out.append(para[i+1])
        return re.sub(r'\s+',' ',re.sub(r'\s*\[[^\]]*\]','',' '.join(out))).strip()
    E['verses']={}
    for k in VS:
        m=re.match(r'^(\S+?) ?(\d+):(\d+)(?:-(\d+))?$',k);bk=AB[m.group(1)];c,a=int(m.group(2)),int(m.group(3));z=int(m.group(4) or a)
        t=' '.join(wv(bk['id'],c,x) for x in range(a,z+1))
        if not t:print('!! WEB 取不到',k)
        if t.count('”')>t.count('“'):t=t.rstrip('”')
        E['verses'][k]=['%s %d:%s'%({'Psalms':'Psalm'}.get(bk['en'],bk['en']),c,m.group(3) if a==z else '%d-%d'%(a,z)),t]
    wr('en/data/text.json',dump(E))
    h=tpl;h=re.sub(r"function sysP\(\)\{return '.*?'\}\n",lambda m:"function sysP(){return %s}\n"%json.dumps(rd('src/en/sys.txt').strip()),h)
    fix=[('lang="zh-TW"','lang="en"'),('href="favicon.png"','href="../favicon-en.png"'),('href="apple-touch-icon.png"','href="../apple-touch-icon-en.png"'),('href="spk.css','href="../spk.css'),('src="tts321.js','src="../tts321.js'),('src="bgm321.js','src="../bgm321.js'),('content="img/cover-tc.jpg"','content="../img/cover-en.jpg"'),('src="img/cover-tc.jpg"','src="../img/cover-en.jpg"'),("'img/e'","'../img/e'"),('src="img/e','src="../img/e'),('@@LANG@@','en'),('@@SWT@@','EN'),("icon:'icon-512.png'","icon:'../icon-512-en.png'"),("'version.json?t='","'../version.json?t='"),("register('sw.js',","register('../sw.js',"),("REF321.init({lang:'tc'})","REF321.init({lang:'en'})"),("script:'tc'","script:null,chunk:{punct:'.!?\\n',min:220,max:520}"),("lang:'zh-TW'","lang:'en-US'"),("'data/map.json'","'../data/map.json'"),('family=Noto+Serif+TC','family=Noto+Serif'),('"Noto Serif TC","Songti TC","PMingLiU"','"Noto Serif",Georgia'),
     ("xc:'zh-CN-Xiaochen:DragonHDLatestNeural',tw:'zh-TW-YunJheNeural',cn:'zh-CN-Yunfan:DragonHDLatestNeural'","xc:'en-US-AvaMultilingualNeural',tw:'en-US-AndrewMultilingualNeural',cn:'en-GB-SoniaNeural'"),
     ("SHORT='321生活文明史'","SHORT='Human Civilization'"),("{'食':'食','衣':'衣','住':'住','行':'行','育':'育','樂':'樂'}","{'食':'Food','衣':'Clothing','住':'Home','行':'Travel','育':'Learning','樂':'Joy'}"),("kn(k)+'：'","kn(k)+': '"),("kn(k)+'，'","kn(k)+', '"),('/* 長河 */',".ln .k{font-size:15px!important}#top b{font-size:17px}.cmp .m{line-height:1.7!important}\n/* 長河 */"),("'　來自'","'  from '"),("e.n+'　'+e.y","e.n+' · '+e.y"),('　',' ')]
    for a,b in fix:
        if a not in h:print('!! 英文樣板找不到',a)
        h=h.replace(a,b)
    ui=[l.split('\t') for l in rd('src/en/ui.tsv').split('\n') if '\t' in l]
    for a,b in sorted(ui,key=lambda x:-len(x[0])):
        a2=a.replace('　',' ')
        if a2 not in h:print('!! 介面字串找不到',a[:30]);continue
        h=h.replace(a2,b.replace("'","’") if "\\'" not in b and not b.startswith("'") else b)
    # 只留程式內部用的鍵
    left=re.sub(r"/\*.*?\*/|<!--.*?-->|//[^\n]*",'',h,flags=re.S)
    left=re.sub(r"'(?:食|衣|住|行|育|樂|徒 17:26-27|詩 24:1|繁體中文|简体中文|三二一|line-[^']*)'",'',left);left=re.sub(r"/\[「」.*?/g|/line-\[樂乐\]/|/\[\^。.*?/g|'。！？；'|picDraw.*?\n",'',left)
    for m in re.finditer(r"[^'\n]{0,24}[\u3000-\u303f\u3400-\u9fff\uff00-\uffef][^'\n]{0,24}",left):print('?? 殘留',m.group(0))
    wr('en/index.html',h)
    m=json.loads(dump(man));m.update(name='321 The History of Human Civilization',short_name='Human Civilization',description='Food, clothing, home, travel, learning and joy: the grace of God among all nations',lang='en')
    for ic in m['icons']:ic['src']='../'+ic['src'].replace('.png','-en.png')
    wr('en/manifest.json',dump(m))
_en()
