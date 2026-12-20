# -*- coding: utf-8 -*-
"""教材レビューページ(index.html)を、CSVフォルダから作り直すスクリプト。
使い方: python3 tools/build.py <CSVフォルダ> [--date YYYY.MM.DD]
CSVのファイル名は「#番号_ジャンル.csv」（授業開きは「…授業開き…csv」）。
"""
import csv,io,json,os,re,sys,glob,datetime,hashlib
from collections import Counter
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE)
cfg=json.load(open(os.path.join(HERE,'config.json'),encoding='utf-8'))
EC={'m0edebf977344':'331190866/6af89dd8b59e9dfbde76c62b61d9c439','n4669901964a2':'246128001/rectangle_large_type_2_8fa5c102bbb104740838936e3c9f7399','n1799b3ec08f6':'247532002/rectangle_large_type_2_a0e630d4b0273925b1141ab442558b94','n251ffadd995a':'247535322/rectangle_large_type_2_2c6c418229a0a04d85b35bb1371f91de','nfff9ae26b3c9':'247537815/rectangle_large_type_2_b5d66b6f21af5fd82a9df474ebc156aa','n2ce56bfc2418':'180962670/rectangle_large_type_2_f60b3c83f33e584397385aa2785a5ab0','n3bdcafe89371':'125470025/rectangle_large_type_2_4838989c80d5caaa8bdc1a00ffcd8b30','na560a71bf28e':'241150366/rectangle_large_type_2_7edeedffa10f90c56b0e0c5337f8728d','na9614683bd06':'129243956/rectangle_large_type_2_822c73c1eae9a35deacc5fe38ab3f128','nda883512d0bb':'264125718/rectangle_large_type_2_7c76dbf59b1049d93be75292284c2733','nac0db9bb7001':'237604189/rectangle_large_type_2_c517106e997ca979829ef26a9806b34d','n33cac35f8407':'263902546/rectangle_large_type_2_93e33ad6f8a90beb36d88cc91f4d769c','nbabdcc682eb9':'263902361/rectangle_large_type_2_6998e79671d4cc73b08d1c1039863643','nc126d1697489':'137781982/rectangle_large_type_2_14f941525f09e918133698a28290e533','neceac2d44931':'282399997/rectangle_large_type_2_71f117f297c94e941b5894aee219f89f','n0ca13057cde8':'139257345/rectangle_large_type_2_db9eb65c54282a63e9e575a4cde15a37','na6f49529237c':'247881546/rectangle_large_type_2_0fe803e4442fdb080470f3f38ce5675a','n6717cb5c4fa7':'255445340/rectangle_large_type_2_484e0ed0092f05994924101a5fc5867e','n7bfcaf837056':'215196303/rectangle_large_type_2_4fb69b3dbd7f370a7edf42a7dcb7867a','nafaada765ab6':'215196184/rectangle_large_type_2_82bb671a77d8039e3ec2f7546d6323ce','nb6c652596f1d':'215196124/rectangle_large_type_2_39d6f08236f525d125d2aca5193664b8','n2f295d72dc9f':'215196014/rectangle_large_type_2_a04d6c2cf16872e19debaa4211d98be5','n1ae861a73356':'215195983/rectangle_large_type_2_fc275e5aa85384de19e7bf3fe50f63f0','nf24db170c141':'215195766/rectangle_large_type_2_8b206fc4fe4503932b708e2d5443e9cb','n93bc8dcb7da2':'215195710/rectangle_large_type_2_8760240d46ceb0564aaea85e4a18765e','ncdfbc5f114ab':'215196959/rectangle_large_type_2_b7c9d779ec1168de4dd222bd942de321','n0039b25b1929':'226149223/rectangle_large_type_2_bc8e923f7cb8d8be28faf163835fb8ff','n95449c1c1328':'238656876/rectangle_large_type_2_66f3234f51661ccbc44a10ee91a8e8a7','n417abe94c7a2':'260795057/rectangle_large_type_2_7ec146e501b6a716021ade6694e1709e','n8a3e2e99c57f':'295953175/rectangle_large_type_2_dce48a4d416bb43ffd85a2d24d8dee0e','nde971aa580e4':'266328448/rectangle_large_type_2_318272031c2cf40cca652c477bd2031a','nf8d7fdbbbac1':'280785783/rectangle_large_type_2_5f6abae7a3014a77f01a9cef8aeb3efd','n81ff9350ddbf':'284749046/rectangle_large_type_2_dadf7cec09e3fdd9aead91c253ac813e','nd568b84d579f':'307131774/rectangle_large_type_2_a73f6f49c043f39f206780b4ee5f5286','nf62f2a51ac78':'316624788/rectangle_large_type_2_2b26083212e0fb70be27b354e0d652b5','nb274b1189a90':'325083328/rectangle_large_type_2_5403db6130a867c36bf6ead8c85ff3d9','n4a4307f9a087':'329492213/rectangle_large_type_2_20fdb9fccb87d9df42893388d08bac97','n454a1e8aa34c':'333010425/rectangle_large_type_2_ff174ed2161845c7cf534ea3cefc1841','ne80783d54806':'337191805/rectangle_large_type_2_55418a1a382e7a0e055032e3d42fc4b0'}
def img(url,w=640):
    k=url.rstrip('/').split('/')[-1]
    return f'https://assets.st-note.com/production/uploads/images/{EC[k]}.png?fit=bounds&quality=85&width={w}'
def key_of(fn):
    b=os.path.basename(fn)
    if '授業開き' in b: return '授業開き'
    m=re.match(r'#?(\d+)',b)
    return m.group(1).zfill(2) if m else None
def read(fn):
    t=open(fn,'rb').read()
    try: t=t.decode('utf-8-sig')
    except UnicodeDecodeError: t=t.decode('cp932',errors='replace')
    return list(csv.reader(io.StringIO(t)))[1:]
csvdir=sys.argv[1]
files={}
for f in glob.glob(os.path.join(csvdir,'*.csv')):
    k=key_of(f)
    if k: files[k]=f
IGN=set(cfg['ignore_ids']);report={'held':[],'missing':[],'unknown':[],'suspicious':[]}
# 小学校の選び忘れ補正用（同一IDの多数派）
cnt={}
for f in files.values():
    for x in read(f):
        if len(x)>=8 and x[7].strip() and x[1] not in IGN: cnt.setdefault(x[1],Counter())[x[6]]+=1
MAJ={}
for u,c in cnt.items():
    o=[(n,s) for s,n in c.items() if s!='小学校']
    if c.get('小学校') and o:
        n,s=max(o)
        if n>=c['小学校']: MAJ[u]=s
def sw(t,L): return any(t.startswith(p) for p in L)
latest=''
st_path=os.path.join(HERE,'state.json')
st=json.load(open(st_path)) if os.path.exists(st_path) else {'total':0,'updated':'','seen':[],'held_seen':[]}
SEEN=set(st.get('seen',[]));HSEEN=set(st.get('held_seen',[]));NEWSEEN=set();NEWH=set()
def h(*a): return hashlib.sha1('|'.join(a).encode()).hexdigest()[:12]
report['new']=[]
def load(k,title):
    global latest
    out=[];seen={}
    for x in read(files[k]):
        if len(x)<8: continue
        txt=x[7].replace('\r\n','\n').replace('?','')
        for c in cfg['cut']: txt=txt.replace(c,'')
        txt=txt.strip()
        if x[1] in IGN:
            if sw(txt,cfg['approved']): pass
            else:
                if len(txt)>=10:
                    hh=h(title,txt);NEWH.add(hh)
                    if hh not in HSEEN: report['held'].append((title,x[6],txt))
                continue
        if not txt or txt in cfg['junk'] or len(txt)<=1: continue
        if x[1] in cfg['fix_by_id']: x[6]=cfg['fix_by_id'][x[1]]
        if sw(txt,cfg['fix_text_chu']): x[6]='中学校'
        if sw(txt,cfg['fix_text_sho']): x[6]='小学校'
        if sw(txt,cfg['fix_text_ko']): x[6]='高等学校'
        if x[6]=='小学校' and x[1] in MAJ: x[6]=MAJ[x[1]]
        hh=h(title,txt);NEWSEEN.add(hh)
        if hh not in SEEN:
            report['new'].append((title,x[6],txt[:40]))
            if x[6]=='小学校' and re.search(r'中学|中[1-3１-３]|定期テスト|高校受験|生徒',txt): report['suspicious'].append((title,txt[:60]))
        if len(x)>10: latest=max(latest,x[10])
        kk=(x[1],txt)
        if kk in seen:
            if x[6]=='中学校': out[seen[kk]]['s']=x[6]
            continue
        seen[kk]=len(out);out.append({'s':x[6],'r':txt,'d':(x[10][:10].replace('/','-') if len(x)>10 else '')})
    return out
items=[];known=set()
for it in cfg['items']:
    it=json.loads(json.dumps(it));known.add(it['csv'])
    if it['csv'] not in files: report['missing'].append(it['title']);it['reviews']=[]
    else: it['reviews']=load(it['csv'],it['title'])
    it['thumb']=img(it['url'])
    for p in it.get('parts',[]): p['thumb']=img(p['url'],400)
    del it['csv'];items.append(it)
report['unknown']=[os.path.basename(f) for k,f in files.items() if k not in known]
others=[]
for o in cfg['others']:
    o=dict(o);o['thumb']=img(o['url'],400);others.append(o)
total=sum(len(i['reviews']) for i in items)
date=None
if '--date' in sys.argv: date=sys.argv[sys.argv.index('--date')+1]
elif total!=st['total']: date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y.%m.%d')
else: date=st['updated']
html=open(os.path.join(HERE,'template.html'),encoding='utf-8').read()
html=html.replace('__DATA__',json.dumps(items,ensure_ascii=False).replace('</','<\\/')).replace('__OTHERS__',json.dumps(others,ensure_ascii=False))
html=re.sub(r'<p class="note">.*?</p>\n?','',html)
html=re.sub(r'<meta name="claude:[^>]*>\n?','',html)
html=re.sub(r'addEventListener\("claude:export".*?\n','',html)
html=re.sub(r'（最終更新：[0-9.]+）','（最終更新：'+date+'）',html)
html=html.replace('<title>やしろの教材レビュー</title>','<title>やしろの教材レビュー</title>\n<meta name="description" content="社会科教材クリエイター・やしろのnote教材に寄せられた先生方のレビュー一覧です。">\n<meta property="og:title" content="やしろの教材レビュー"><meta property="og:description" content="社会科教材クリエイター・やしろのnote教材に寄せられた先生方のレビュー一覧です。"><meta property="og:type" content="website"><meta name="twitter:card" content="summary">',1)
open(os.path.join(ROOT,'index.html'),'w',encoding='utf-8').write(html)
json.dump({'total':total,'updated':date,'seen':sorted(NEWSEEN),'held_seen':sorted(NEWH|HSEEN)},open(st_path,'w'))
print(json.dumps({'total':total,'prev_total':st['total'],'updated':date,'latest_review':latest,'per_item':{i['title']:len(i['reviews']) for i in items},'new_count':len(report['new']),**report},ensure_ascii=False,indent=1))
