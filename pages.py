# شجرة السنّة: one real page per hadith, made on GitHub from the data files. Usage: python3 pages.py OUT
import json,re,os,sys,glob,shutil,collections,html
SITE='https://islamicwisdom2001.github.io/sunnah/';AYA='https://islamicwisdom2001.github.io/aya/'
OUT=sys.argv[1] if len(sys.argv)>1 else '_site'
def P(n): return n if os.path.exists(n) else 'data/'+n
J=lambda n:json.load(open(P(n),encoding='utf8'))
AR=str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩');ad=lambda s:str(s).translate(AR);ar=lambda n:f'{n:,}'.replace(',','٬').translate(AR);esc=lambda s:html.escape(str(s),quote=True)
BN=['صحيح البخاري','صحيح مسلم','سنن أبي داود','جامع الترمذي','سنن النسائي','سنن ابن ماجه'];BG=['bukhari','muslim','abudawud','tirmidhi','nasai','ibnmajah']
SA=['ابن حجر العسقلاني (ت ٨٥٢ هـ)، «فتح الباري»','النووي (ت ٦٧٦ هـ)، «المنهاج شرح صحيح مسلم»','العظيم آبادي (ت ١٣٢٩ هـ)، «عون المعبود»','المباركفوري (ت ١٣٥٣ هـ)، «تحفة الأحوذي»','السندي (ت ١١٣٨ هـ)، «حاشيته على سنن النسائي»','السندي (ت ١١٣٨ هـ)، «حاشيته على سنن ابن ماجه»']
BAD=re.compile('ضعيف|موضوع|منكر|شاذ|باطل')
D=J('net.json');N=D['nar'];B={}
for b in range(6):
    B[b]=[];k=0
    while os.path.exists(P(f'b{b}-{k}.json')): B[b]+=J(f'b{b}-{k}.json');k+=1
    assert len(B[b])==len(D['num'][b])
# addresses: by number; a second hadith with the same number gets a letter; no number: its place in the book
SL={};
for b in B:
    seen=collections.Counter()
    for i,h in enumerate(B[b]):
        s=re.sub(r'[^0-9]+','-',h[0]).strip('-') if re.search('[0-9]',h[0]) else f'n{i+1}'
        seen[s]+=1;SL[b,i]=s if seen[s]==1 else f'{s}-{"abcdefghijklmnopqrstuvwxyz"[seen[s]-1]}'
    assert len({SL[b,i] for i in range(len(B[b]))})==len(B[b])
off=[0]
for b in range(6): off.append(off[-1]+len(B[b]))
BAB={}
for b,t,L in J('bab.json'):
    for s,c in L:
        for g in range(s,s+c): BAB[b,g-off[b]]=t
AV=J("av.json");AV["a"]=AV["a"] if isinstance(AV["a"],list) else {int(k):v for k,v in AV["a"].items()};STEP,IX=J('xi.json');SH=[]
for L in IX:
    p=0;S=set()
    for v in L: p+=v;S.add(p)
    SH.append(S)
XC={}
def sharh(b,h):
    m=re.match(r'\d+',h[0]);n=int(m[0]) if m else 0
    if n not in SH[b]: return None
    f=f'x{b}-{n//STEP[b]}.json'
    if f not in XC: XC[f]=J(f)
    return XC[f].get(str(n))
bare=lambda s:re.sub(r'\s+',' ',re.sub(r'[^\u0621-\u063a\u0641-\u064a ]',' ',re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',s))).strip()
def cut(s,n):
    if len(s)<=n: return s
    s=s[:n];return s[:s.rfind(' ')]+' …'
def matn(h):
    m=re.search(r'«([^»]{12,})',h[2]) or re.search(r'"\s*([^"]{12,})',h[2])
    t=bare(m[1]) if m else ''
    return t if len(t)>14 else bare(' '.join(h[2].split(' ')[h[3]:])) or bare(h[2])
CSS=''':root{--g:#1f5a3a;--k:#20362a;--s:#586b5b;--l:#dfe4d2}*{box-sizing:border-box}body{margin:0;background:#f7f6ee;color:var(--k);font:19px/1.9 "Segoe UI","Noto Naskh Arabic",Tahoma,sans-serif}a{color:var(--g);text-underline-offset:4px}header{background:var(--g);padding:14px 18px}header a{color:#fff;text-decoration:none;font-weight:700;font-size:22px;margin-inline-end:20px}header a+a{font-size:17px;font-weight:400}main{max-width:820px;margin:auto;padding:18px}h1{font-size:25px;line-height:1.6;margin:10px 0}h2{font-size:21px;margin:30px 0 8px;color:var(--g)}.p{background:#fff;border:1px solid var(--l);border-radius:14px;padding:20px}.t{font:25px/2.1 "Traditional Arabic","Amiri","Noto Naskh Arabic","Times New Roman",serif;margin:0}.i{color:#6f7f70}.s{color:var(--s);font-size:16px}.b{display:inline-block;background:#e6f0df;border-radius:8px;padding:2px 12px;margin:10px 0 0 8px;font-size:16px}.w{background:#f7ddd3}.go{display:inline-block;background:var(--g);color:#fff;text-decoration:none;border-radius:10px;padding:10px 20px;margin:16px 0}nav.pn{display:flex;justify-content:space-between;gap:12px;margin:30px 0}li{margin:6px 0}ol.c{padding-inline-start:26px}ul{padding-inline-start:22px}footer{max-width:820px;margin:auto;padding:10px 18px 50px;color:var(--s);font-size:16px;border-top:1px solid var(--l)}.g a{display:inline-block;padding:4px 10px}'''
SHR={'k':'شرح النووي، من كتابه الأذكار','r':'شرح النووي، من كتابه رياض الصالحين','u':'شرح المؤلف عبد الغني المقدسي، من كتابه عمدة الأحكام'}
def nn(x): return x[0]>5000
def lines(t,k):
    o='';pr=''
    for l in t.split('\n'):
        c=l[:1] if l[:1] in ('~','^','#','%') else ''
        if c=='#': o+=f'<h3>{esc(l[1:])}</h3>';pr=c;continue
        if c=='^' and pr!='^': o+=f'<h3>{SHR[k]}</h3>'
        o+=f'<p class="{"s" if c=="~" else "t"}">{esc(l[1:] if c else l)}</p>';pr=c
    return o
def page(path,title,desc,body,crumbs,noindex=False):
    up='../'*path.count('/');url=SITE+re.sub(r'(index)?\.html$','',path)
    ld=json.dumps({'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':k+1,'name':n,'item':SITE+u} for k,(n,u) in enumerate([('شجرة السنّة','')]+crumbs)]},ensure_ascii=False).replace('<','\\u003c')
    s=f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{esc(desc)}">'+('<meta name="robots" content="noindex,follow">' if noindex else '')+f'<link rel="canonical" href="{url}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}icon-512.png"><meta property="og:locale" content="ar"><link rel="icon" href="{up}icon-192.png"><link rel="stylesheet" href="{up}page.css"><script type="application/ld+json">{ld}</script></head><body><header><a href="{SITE}">شجرة السنّة</a><a href="{SITE}books">الكتب الستة</a></header><main>{body}</main><footer>النصوص منقولة من كتبها، وربطها عمل البرنامج، ولم يراجعه مختص. ارجع إلى الكتاب أو إلى أهل العلم قبل أن تنقل شيئًا أو تعمل به.</footer></body></html>'
    f=os.path.join(OUT,path);os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w',encoding='utf8').write(s)
    if not noindex: URL.append(url)
URL=[]
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True);open(OUT+'/page.css','w').write(CSS);thin=0
    lk=lambda b,i:f'{SITE}{BG[b]}/{SL[b,i]}'
    KT={b:[(s,i,(D['ch'][b][k+1][1] if k+1<len(D['ch'][b]) else len(B[b]))) for k,(s,i) in enumerate(D['ch'][b])] for b in B}
    for b in B:
        kof={}
        for k,(s,a,z) in enumerate(KT[b]):
            for i in range(a,z): kof[i]=k
        for i,h in enumerate(B[b]):
            no=ad(h[0]) if h[0] else '';m=matn(h);nm=f'{BN[b]} {no}'.strip();kt=D['sec'][b].get(str(h[1]),'');k=kof.get(i)
            w=h[2].split(' ');tx=(f'<span class="i">{esc(" ".join(w[:h[3]]))}</span> ' if h[3] else '')+esc(' '.join(w[h[3]:]))
            gr=''.join(f'<span class="b{" w" if BAD.search(g[1]) else ""}">{esc(g[0])}: {esc(g[1])}</span>' for g in h[6]) if b>1 else f'<span class="b">في {BN[b]}</span>'
            o=[f'<h1>{esc(nm)}: {esc(cut(m,90))}</h1><div class="p"><p class="s" style="margin:0">{esc(BN[b])}{"، "+esc(kt) if kt else ""}{"، رقم "+no if no else ""}</p><p class="t">{tx}</p>{gr}'+(f'<p class="s">{esc(ad(BAB[b,i]))}</p>' if (b,i) in BAB else '')+f'</div><a class="go" href="{SITE}#h-{b}-{i}">افتح شجرة السند وكل الطرق</a>']
            x=sharh(b,h)
            if x:
                t='\n'.join(x[1]);lg=len(t)>2200
                o.append('<h2>شرح الحديث</h2>'+''.join(f'<p>{esc(q)}</p>' for q in cut(t,2200).split('\n'))+f'<p class="s">{SA[b]}{"، ج "+ad(x[0].split("/")[0])+" ص "+ad(x[0].split("/")[1]) if "/" in (x[0] or "") else ""}.{" هذا أول الشرح، وبقيته في صفحة الحديث التفاعلية." if lg else ""}{" الكلام على أحاديث الباب كله." if len(x)>2 and x[2]==2 else ""}</p>')
            if h[4]:
                c=next((c for c in h[4] if c[0]&1),h[4][0]);L=[N[q][0] for q in reversed(c[1:])]
                if c[0]&1 and N[c[-1]][1]==1: L=['النبي ﷺ']+L
                o.append('<h2>كيف وصل إلينا؟</h2><p class="s">كل راوٍ يروي عن الذي فوقه.'+(f' هذا سند واحد من {ar(len(h[4]))}.' if len(h[4])>1 else '')+'</p><ol class="c">'+''.join(f'<li>{esc(ad(q))}</li>' for q in L)+f'<li>{esc(BN[b])}</li></ol>')
            R=[q for q in h[5] if q[2]<2][:12]
            if R: o.append('<h2>جاء أيضًا في</h2><ul>'+''.join(f'<li><a href="{lk(q[0],q[1])}">{BN[q[0]]} {ad(B[q[0]][q[1]][0] or "بلا رقم")}</a>{"، بمعناه عن صحابي آخر" if q[2]==1 else ""}</li>' for q in R)+'</ul>')
            A=AV['h'].get(f'{b}-{i}')
            if A: o.append('<h2>آيات لها صلة بهذا الحديث</h2><ul>'+''.join(f'<li><a href="{AYA}{AV["a"][q[0]][0]}/{AV["a"][q[0]][1]}">{esc(AV["a"][q[0]][2])} {ad(AV["a"][q[0]][1])}</a>: ﴿{esc(cut(AV["a"][q[0]][3],140))}﴾</li>' for q in A[:6])+'</ul>')
            o.append('<nav class="pn">'+(f'<a href="{SL[b,i-1]}">الحديث السابق</a>' if i else '<span></span>')+(f'<a href="k{k+1}">{esc(kt)}</a>' if k is not None else '')+(f'<a href="{SL[b,i+1]}">الحديث التالي</a>' if i+1<len(B[b]) else '<span></span>')+'</nav>')
            no_i=len(m.split())<7 and not x;thin+=no_i
            page(f'{BG[b]}/{SL[b,i]}.html',f'{cut(m,58)} | {nm}',f'{cut(m,120)} {nm}{": "+h[6][0][1]+" ("+h[6][0][0]+")" if b>1 and h[6] else ""}. النص بالتشكيل، والشرح، وسلسلة الرواة.',''.join(o),[(BN[b],BG[b]+'/'),(nm,f'{BG[b]}/{SL[b,i]}')],no_i)
        for k,(s,a,z) in enumerate(KT[b]):
            kt=D['sec'][b].get(str(s),'') or 'أحاديث';o=[f'<h1>{esc(kt)} من {BN[b]}</h1><p class="s">{ar(z-a)} حديثًا في هذا القسم.</p><ul>']
            o+=[f'<li><a href="{SL[b,i]}">{ad(B[b][i][0] or "بلا رقم")}</a>: {esc(cut(matn(B[b][i]),110))}</li>' for i in range(a,z)]
            page(f'{BG[b]}/k{k+1}.html',f'{kt} | {BN[b]}',f'أحاديث {kt} من {BN[b]} بالتشكيل، مع الشرح وسلسلة الرواة.',''.join(o)+'</ul>',[(BN[b],BG[b]+'/'),(kt,f'{BG[b]}/k{k+1}')])
        page(f'{BG[b]}/index.html',f'{BN[b]} كاملًا بالتشكيل | شجرة السنّة',f'{BN[b]}: {ar(len(B[b]))} حديثًا بالتشكيل، مع الشرح وسلسلة الرواة.',f'<h1>{BN[b]}</h1><ul>'+''.join(f'<li><a href="k{k+1}">{esc(D["sec"][b].get(str(s),"") or "أحاديث")}</a> ({ar(z-a)})</li>' for k,(s,a,z) in enumerate(KT[b]))+'</ul>',[(BN[b],BG[b]+'/')])
    LB=J('lib.json') if os.path.exists(P('lib.json')) else [];LG={'n':'nawawi40','u':'umda','t':'thulathiyat','m':'urjuza','a':'adab','k':'adhkar','r':'riyad','b':'bulugh'}
    for bk in LB:
        q=LG[bk['id']];L=J(f"lib-{bk['id']}.json");au=esc(bk['a'])+('' if bk['id']=='t' else f" (ت {bk['d']} هـ)")
        if bk['id']=='m':
            o=[f"<h1>{bk['t']}</h1><p class=\"s\">{au}. {bk['x']}</p>"];sec=-1
            for x in L:
                if x[1]!=sec: sec=x[1];o.append(f"<h2>{bk['c'][sec][0]}</h2>")
                u,v=x[2].split('\t');o.append(f'<p class="t" style="font-size:22px"><span class="s">{ar(x[0])}</span> {esc(u)} … {esc(v)}</p>')
            page(f'lib/{q}.html',f"{bk['t']} كاملة بالتشكيل | {bk['a']}",f"{bk['t']}: {bk['x']}",''.join(o)+f"<p class=\"s\">{bk['s']}</p>",[('الكتب','books'),(bk['t'],f'lib/{q}')]);continue
        lst=[f"<h1>{bk['t']}</h1><p class=\"s\">{au}. {bk['x']}</p>"];cur=None
        for j,x in enumerate(L):
            c=bk['c'][x[1]];kt='، '.join(v for v in c if v) if bk['id'] in 'uakrb' else ''
            pl=(re.sub(r'(^|\n)[~^#%][^\n]*',' ',x[2]).strip() or re.sub('[~^#%]','',x[2].replace('#فصل\n',''))).replace('\n',' ');w=pl.split(' ')[x[6]:];pl=' '.join(w);m=re.search(r'["«]([^"»]{12,})',pl);m=bare(m[1]) if m else bare(pl)
            if len(m)<15: m=bare(pl)
            nm=f"{bk['t']}، {cut(kt,60)}" if nn(x) else f"{bk['t']} {ar(x[0])}"
            if c!=cur and kt: lst.append(('</ul>' if cur else '')+f'<h2>{esc(kt)}</h2><ul>')
            elif cur is None: lst.append('<ul>')
            cur=c;lst.append(f'<li><a href="{q}/{x[0]}">{'فصل' if nn(x) else ar(x[0])}</a>: {esc(cut(m,110))}</li>')
            o=[f'<h1>{esc(nm)}: {esc(cut(m,90))}</h1><div class="p"><p class="s" style="margin:0">{esc(kt or bk["t"])}، {"من كلام النووي" if nn(x) else "الحديث "+ar(x[0])}</p>'+lines(x[2],bk['id'])+(f'<p class="s">{"قال النووي: " if bk["id"]=="n" else ""}{esc(ad(x[3]))}</p>' if x[3] else '')+f'</div><a class="go" href="{SITE}#lib-{bk["id"]}-{x[0]}">افتح شجرة السند</a>']
            if x[5]: o.append(f'<h2>ما قيل في سنده</h2><p>{esc(x[5])}</p><p class="s">{esc(bk["by"])}</p>')
            if bk['id']=='a' and len(x)>7:
                N_=[N[v][0] for v in reversed(x[7][1:])];N_=(['النبي ﷺ'] if x[7][0]&1 and N[x[7][-1]][1]==1 else [])+N_
                o.append('<h2>سند البخاري في هذا الكتاب</h2><ol class="c">'+''.join(f'<li>{esc(ad(v))}</li>' for v in N_)+'<li>الأدب المفرد</li></ol>')
            for b,i in x[4]:
                h=B[b][i];ch=x[7] if len(x)>7 and x[7] and bk['id']!='a' else next((v for v in h[4] if v[0]&1),h[4][0] if h[4] else None)
                gr=''.join(f'<span class="b{" w" if BAD.search(g[1]) else ""}">{esc(g[0])}: {esc(g[1])}</span>' for g in h[6]) if b>1 else ''
                o.append(f'<h2>في {BN[b]}</h2><p><a href="{lk(b,i)}">{BN[b]} {ad(h[0] or "بلا رقم")}</a>{gr}</p>')
                if ch:
                    N_=[N[v][0] for v in reversed(ch[1:])]
                    if ch[0]&1 and N[ch[-1]][1]==1: N_=['النبي ﷺ']+N_
                    o.append('<ol class="c">'+''.join(f'<li>{esc(ad(v))}</li>' for v in N_)+f'<li>{BN[b]}</li></ol>')
            o.append('<nav class="pn">'+(f'<a href="{L[j-1][0]}">الحديث السابق</a>' if j else '<span></span>')+f'<a href="../{q}">{bk["t"]}</a>'+(f'<a href="{L[j+1][0]}">الحديث التالي</a>' if j+1<len(L) else '<span></span>')+'</nav>')
            page(f'lib/{q}/{x[0]}.html',f'{cut(m,58)} | {nm}',f'{cut(m,120)} {nm}. النص، ومن رواه، وسلسلة رواته.',''.join(o).replace('href="../'+q+'"',f'href="{SITE}lib/{q}"'),[('الكتب','books'),(bk['t'],f'lib/{q}'),(nm,f'lib/{q}/{x[0]}')])
        page(f'lib/{q}.html',f"{bk['t']} كاملًا | {bk['a']}",f"{bk['t']}: {bk['x']}",''.join(lst)+f"</ul><p class=\"s\">{bk['s']}</p>",[('الكتب','books'),(bk['t'],f'lib/{q}')])
    if os.path.exists(P('dhikr.json')):
        G=J('dhikr.json');W=(('m','morning','أذكار الصباح'),('e','evening','أذكار المساء'),('p','prayer','أذكار بعد الصلاة'),('s','sleep','أذكار النوم'))
        for w,u,t in W:
            L_=[g for g in G if w in g['s']]
            page(f'daily/{u}.html',f'{t} مكتوبة بالتشكيل مع المصدر | شجرة السنّة',f'{t} من كتاب الأذكار للنووي، بالتشكيل، ومع كل ذكر عدده ومصدره.',f'<h1>{t}</h1><a class="go" href="{SITE}#dhikr-{w}">افتحها مع العدّاد</a>'+''.join(f'<div class="p">'+(f'<p class="s" style="margin:0">{esc(g["h"])}</p>' if g['h'] else '')+''.join(f'<p class="t">{esc(l)}</p>' for l in g['t'].split('\n'))+f'<p class="s">{("تُقال "+ar(g["n"])+(" مرات" if g["n"]<11 else " مرة")+". ") if g["n"]>1 else ""}{esc(g["x"])+". " if g["x"] else ""}<a href="{lk(g["b"],g["i"])}">{BN[g["b"]]} {ad(B[g["b"]][g["i"]][0])}</a>{"، "+esc(g["g"]) if g["g"] else ""}</p></div>' for g in L_)+'<ul>'+''.join(f'<li><a href="{SITE}daily/{b}">{c}</a></li>' for a,b,c in W if a!=w)+'</ul>',[('الأذكار','daily/morning'),(t,f'daily/{u}')])
    page('books.html','الكتب الستة | شجرة السنّة','البخاري ومسلم وأبو داود والترمذي والنسائي وابن ماجه، بالتشكيل مع الشرح وسلسلة الرواة.','<h1>الكتب الستة</h1><ul>'+''.join(f'<li><a href="{BG[b]}/">{BN[b]}</a> ({ar(len(B[b]))} حديثًا)</li>' for b in B)+'</ul>'+('<h2>المكتبة</h2><ul>'+''.join(f'<li><a href="lib/{LG[k["id"]]}">{k["t"]}</a>، {esc(k["a"])}</li>' for k in LB)+'</ul>' if LB else ''),[('الكتب الستة','books')])
    open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u}</loc></url>' for u in [SITE]+URL)+'</urlset>')
    print('pages',len(URL)+thin,'not for search',thin);assert len(URL)<50000
