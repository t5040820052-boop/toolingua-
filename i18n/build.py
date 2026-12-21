import os,re,json,html,sys
BASE='/home/hatch/workspace/toolingua-repo/public'
LANGS=[('en',''),('zh-Hant','zh-hant'),('fr','fr'),('de','de'),('es','es'),('pt','pt'),('it','it'),('nl','nl'),('ja','ja'),('ko','ko'),('zh-Hans','zh-hans'),('ar','ar'),('hi','hi'),('ru','ru'),('id','id'),('tr','tr')]
TRANS={}
for code,path in LANGS:
    if code=='en': continue
    p=f'/tmp/i18n/{code}.json'
    if os.path.exists(p): TRANS[code]=json.load(open(p))
print('translations loaded',sorted(TRANS.keys()))
missing=[c for c,_ in LANGS if c!='en' and c not in TRANS]
if missing: print('MISSING',missing); sys.exit(1)
src=json.load(open('/tmp/i18n/source.json'))
TOOLS=sorted(src['tools'].keys())
# manual generic strings
HOME_TITLE={'en':'Free Online Calculators & Language Tools | Toolingua','zh-Hant':'免費線上計算器與語言工具 | Toolingua','fr':'Calculateurs en ligne gratuits et outils linguistiques | Toolingua','de':'Kostenlose Online-Rechner und Sprachwerkzeuge | Toolingua','es':'Calculadoras en línea gratuitas y herramientas de idiomas | Toolingua','pt':'Calculadoras online gratuitas e ferramentas de idiomas | Toolingua','it':'Calcolatrici online gratuite e strumenti linguistici | Toolingua','nl':'Gratis online rekenmachines en taaltools | Toolingua','ja':'無料オンライン計算機と言語ツール | Toolingua','ko':'무료 온라인 계산기와 언어 도구 | Toolingua','zh-Hans':'免费在线计算器与语言工具 | Toolingua','ar':'حاسبات مجانية عبر الإنترنت وأدوات لغوية | Toolingua','hi':'मुफ़्त ऑनलाइन कैलकुलेटर और भाषा उपकरण | Toolingua','ru':'Бесплатные онлайн-калькуляторы и языковые инструменты | Toolingua','id':'Kalkulator online gratis dan alat bahasa | Toolingua','tr':'Ücretsiz çevrimiçi hesap makineleri ve dil araçları | Toolingua'}
HOME_SUB={'en':'38 free tools: French learning, kitchen conversions, money, maths and calendars. No sign-up.','zh-Hant':'38 個免費工具：法文學習、廚房換算、理財、數學與曆法。免註冊。','fr':'38 outils gratuits : français, cuisine, argent, mathématiques et calendriers. Sans inscription.','de':'38 kostenlose Werkzeuge: Französisch, Küche, Geld, Mathematik und Kalender. Ohne Anmeldung.','es':'38 herramientas gratuitas: francés, cocina, dinero, matemáticas y calendarios. Sin registro.','pt':'38 ferramentas gratuitas: francês, cozinha, dinheiro, matemática e calendários. Sem cadastro.','it':'38 strumenti gratuiti: francese, cucina, denaro, matematica e calendari. Senza registrazione.','nl':'38 gratis tools: Frans, keuken, geld, wiskunde en kalenders. Zonder registratie.','ja':'無料ツール38種：フランス語、料理、お金、数学、カレンダー。登録不要。','ko':'무료 도구 38개: 프랑스어, 주방, 돈, 수학, 달력. 가입 불필요.','zh-Hans':'38 个免费工具：法语学习、厨房换算、理财、数学与历法。免注册。','ar':'38 أداة مجانية: الفرنسية والمطبخ والمال والرياضيات والتقاويم. دون تسجيل.','hi':'38 मुफ़्त उपकरण: फ्रेंच, रसोई, पैसा, गणित और कैलेंडर। बिना पंजीकरण।','ru':'38 бесплатных инструментов: французский, кухня, деньги, математика и календари. Без регистрации.','id':'38 alat gratis: bahasa Prancis, dapur, uang, matematika, dan kalender. Tanpa daftar.','tr':'38 ücretsiz araç: Fransızca, mutfak, para, matematik ve takvimler. Kayıt gerekmez.'}
MORE={'en':'More free tools','zh-Hant':'更多免費工具','fr':'Plus d’outils gratuits','de':'Weitere kostenlose Werkzeuge','es':'Más herramientas gratuitas','pt':'Mais ferramentas gratuitas','it':'Altri strumenti gratuiti','nl':'Meer gratis tools','ja':'その他の無料ツール','ko':'무료 도구 더 보기','zh-Hans':'更多免费工具','ar':'المزيد من الأدوات المجانية','hi':'और मुफ़्त उपकरण','ru':'Ещё бесплатные инструменты','id':'Alat gratis lainnya','tr':'Daha fazla ücretsiz araç'}
ALLCALC={'en':'All Calculators','zh-Hant':'全部計算器','fr':'Tous les calculateurs','de':'Alle Rechner','es':'Todas las calculadoras','pt':'Todas as calculadoras','it':'Tutte le calcolatrici','nl':'Alle rekenmachines','ja':'すべての計算機','ko':'모든 계산기','zh-Hans':'全部计算器','ar':'جميع الحاسبات','hi':'सभी कैलकुलेटर','ru':'Все калькуляторы','id':'Semua kalkulator','tr':'Tüm hesap makineleri'}
def url_for(code,slug=None):
    path=dict(LANGS)[code]
    if slug: return f"https://toolingua.com/{path+'/' if path else ''}{slug}/"
    return f"https://toolingua.com/{path+'/' if path else ''}"
def hreflangs(slug=None):
    out=[]
    for code,_ in LANGS:
        out.append(f'<link rel="alternate" hreflang="{code}" href="{url_for(code,slug)}" />')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{url_for("en",slug)}" />')
    return '\n'.join(out)
def tool_name(code,slug):
    if code=='en': return src['tools'][slug]['h1']
    return TRANS[code]['tools'][slug]['h1']
NAV_JS_TMPL='''<script>(function(){var CODE=__CODE__,SLUG=__SLUG__,MAP=__MAP__;
try{localStorage.setItem('fr-listening-lang',CODE);}catch(e){}
function wire(){try{if(typeof applyLang==='function')applyLang(CODE);}catch(e){} var sel=document.getElementById('langSel');if(!sel)return; sel.value=CODE;
 sel.addEventListener('change',function(ev){ev.stopImmediatePropagation();var c=sel.value;var p=MAP[c];
  var target=SLUG?('/'+(p?p+'/':'')+SLUG+'/'):('/'+(p?p+'/':'')+__PAGE__);
  try{localStorage.setItem('fr-listening-lang',c);}catch(e){}
  location.href=target;},true);}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',wire);else wire();
})();</script>'''
def nav_js(code,slug=None,page=''):
    mp={c:p for c,p in LANGS}
    return (NAV_JS_TMPL.replace('__CODE__',json.dumps(code)).replace('__SLUG__',json.dumps(slug))
            .replace('__MAP__',json.dumps(mp)).replace('__PAGE__',json.dumps(page)))

def expand_i18n(page):
    m=re.search(r'const I18N=(\{.*?\});\nlet curLang',page,re.S)
    if not m: return page
    d=json.loads(m.group(1))
    if len(d)>=16: return page
    en=d['en']
    for code,_ in LANGS:
        if code in d: continue
        ui=TRANS[code]['ui']
        d[code]={k:ui.get(v,v) for k,v in en.items()}
    # fallback note now inaccurate -> replace with MORE-like generic via ui translation of a known string if present
    new='const I18N='+json.dumps(d,ensure_ascii=False)+';\nlet curLang'
    return page[:m.start()]+new+page[m.end():]

def set_head(page,code,slug,title,meta):
    page=re.sub(r'<html lang="[^"]*" dir="[^"]*">',f'<html lang="{code}" dir="{"rtl" if code=="ar" else "ltr"}">',page,count=1)
    page=re.sub(r'<title>.*?</title>',f'<title>{html.escape(title)}</title>',page,count=1,flags=re.S)
    page=re.sub(r'(<meta name="description" content=").*?(" />)',lambda m:m.group(1)+html.escape(meta,quote=True)+m.group(2),page,count=1,flags=re.S)
    page=re.sub(r'(<meta property="og:title" content=").*?(" />)',lambda m:m.group(1)+html.escape(title,quote=True)+m.group(2),page,count=1,flags=re.S)
    page=re.sub(r'(<meta property="og:description" content=").*?(" />)',lambda m:m.group(1)+html.escape(meta,quote=True)+m.group(2),page,count=1,flags=re.S)
    # remove old canonical + hreflang lines, insert fresh
    page=re.sub(r'<link rel="canonical"[^>]*/>\n','',page)
    page=re.sub(r'<link rel="alternate" hreflang="[^"]*"[^>]*/>\n','',page)
    canon=f'<link rel="canonical" href="{url_for(code,slug)}" />\n'+hreflangs(slug)+'\n'
    page=page.replace('<script type="application/ld+json">',canon+'<script type="application/ld+json">',1)
    return page

def build_tool(slug):
    orig=open(f'{BASE}/{slug}/index.html').read()
    orig=expand_i18n(orig)
    for code,path in LANGS:
        page=orig
        if code=='en':
            t=src['tools'][slug]; title,meta,h1,sub,seo=t['title'],t['meta'],t['h1'],t['sub'],t['seo_html']
        else:
            t=TRANS[code]['tools'][slug]; title,meta,h1,sub,seo=t['title'],t['meta'],t['h1'],t['sub'],t['seo_html']
        page=set_head(page,code,slug,title,meta)
        page=re.sub(r'<h1[^>]*>.*?</h1>',f'<h1>{html.escape(h1)}</h1>',page,count=1,flags=re.S)
        page=re.sub(r'(<p class="sub"[^>]*>).*?(</p>)',lambda m:m.group(1)+html.escape(sub)+m.group(2),page,count=1,flags=re.S)
        page=re.sub(r'<section class="calc" lang="[^"]*">.*?</section>',
                    f'<section class="calc" lang="{code}">\n{seo}\n</section>',page,count=1,flags=re.S)
        page=re.sub(r'<p class="muted" data-i18n="fallbackNote"></p>','',page)
        # more-tools heading (batch1 plain, batch2/3 data-i18n)
        page=page.replace('<h2 style="text-align:center">More free calculators</h2>',
                          f'<h2 style="text-align:center">{html.escape(MORE[code])}</h2>')
        # nav links all tools, relative ../slug/ works for both root and /lang/slug/
        nav=''.join(f'<a href="../{s}/">{html.escape(tool_name(code,s))}</a>' for s in TOOLS if s!=slug)
        page=re.sub(r'(<nav class="toc" aria-label="More (?:tools|calculators)">).*?(</nav>)',
                    lambda m:m.group(1)+nav+m.group(2),page,count=1,flags=re.S)
        # footer privacy/about to root when localized
        if path:
            page=page.replace('href="../privacy.html"','href="../../privacy.html"')
            page=page.replace('href="../about.html"','href="../../about.html"')
        # remove old injected nav js if rerun
        page=re.sub(r'<script>\(function\(\)\{var CODE=.*?</script>\n','',page,flags=re.S)
        page=page.replace('</body>',nav_js(code,slug)+'\n</body>',1)
        out=f'{BASE}/{path}/{slug}' if path else f'{BASE}/{slug}'
        os.makedirs(out,exist_ok=True)
        open(f'{out}/index.html','w').write(page)
    print('tool',slug,'done')

for slug in TOOLS: build_tool(slug)

# localized calculators.html + home landing per language
calc_orig=open(f'{BASE}/calculators.html').read()
# update root calculators nav links to all tools
add=''.join(f'<a href="./{s}/">{html.escape(tool_name("en",s))}</a>' for s in TOOLS)
calc_orig=re.sub(r'(<nav class="toc" aria-label="Calculator pages">).*?(</nav>)',lambda m:m.group(1)+add+m.group(2),calc_orig,count=1,flags=re.S)
for code,path in LANGS:
    if not path: continue
    page=calc_orig
    page=set_head(page,code,None,ALLCALC[code]+' | Toolingua',HOME_SUB[code])
    # canonical/hreflang should point to calculators page: fix
    page=page.replace(f'href="{url_for(code)}"',f'href="{url_for(code)}calculators.html"')
    for c,_ in LANGS:
        page=page.replace(f'hreflang="{c}" href="{url_for(c)}"',f'hreflang="{c}" href="{url_for(c)}calculators.html"')
    page=page.replace(f'hreflang="x-default" href="{url_for("en")}"',f'hreflang="x-default" href="{url_for("en")}calculators.html"')
    # tool links ./slug/ from /lang/calculators.html -> /lang/slug/ correct already
    page=re.sub(r'<script>\(function\(\)\{var CODE=.*?</script>\n','',page,flags=re.S)
    page=page.replace('</body>',nav_js(code,None,'calculators.html')+'\n</body>',1)
    os.makedirs(f'{BASE}/{path}',exist_ok=True)
    open(f'{BASE}/{path}/calculators.html','w').write(page)
# root calculators hreflang + nav js
page=calc_orig
page=set_head(page,'en',None,'Free Online Calculators — French Numbers, Kitchen & Money Tools | Toolingua',
 'Free online calculators: French number pronunciation, TCF score conversion, recipe scaling, cups to grams, oven temperatures, compound interest and more.')
page=page.replace(f'href="{url_for("en")}"',f'href="{url_for("en")}calculators.html"')
for c,_ in LANGS:
    page=page.replace(f'hreflang="{c}" href="{url_for(c)}"',f'hreflang="{c}" href="{url_for(c)}calculators.html"')
page=page.replace(f'hreflang="x-default" href="{url_for("en")}"',f'hreflang="x-default" href="{url_for("en")}calculators.html"')
page=re.sub(r'<script>\(function\(\)\{var CODE=.*?</script>\n','',page,flags=re.S)
page=page.replace('</body>',nav_js('en',None,'calculators.html')+'\n</body>',1)
open(f'{BASE}/calculators.html','w').write(page)
print('calculators localized')

# home landing pages (localized) using roman page CSS
roman=open(f'{BASE}/roman-numeral-converter/index.html').read()
CSS=re.search(r'<style>(.*?)</style>',roman,re.S).group(1)
LANG_OPTS=[["zh-Hant","繁體中文"],["en","English"],["fr","Français"],["de","Deutsch"],["es","Español"],["pt","Português"],["it","Italiano"],["nl","Nederlands"],["ja","日本語"],["ko","한국어"],["zh-Hans","简体中文"],["ar","العربية"],["hi","हिन्दी"],["ru","Русский"],["id","Bahasa Indonesia"],["tr","Türkçe"]]
for code,path in LANGS:
    if not path: continue
    links=''.join(f'<a href="./{s}/">{html.escape(tool_name(code,s))}</a>' for s in TOOLS)
    opts=''.join(f'<option value="{c}"{" selected" if c==code else ""}>{n}</option>' for c,n in LANG_OPTS)
    page=f'''<!doctype html>
<html lang="{code}" dir="{'rtl' if code=='ar' else 'ltr'}">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="color-scheme" content="light dark" />
<link rel="icon" href="data:," />
<title>{html.escape(HOME_TITLE[code])}</title>
<meta name="description" content="{html.escape(HOME_SUB[code],quote=True)}" />
<meta property="og:type" content="website" />
<meta property="og:title" content="{html.escape(HOME_TITLE[code],quote=True)}" />
<meta property="og:description" content="{html.escape(HOME_SUB[code],quote=True)}" />
<link rel="canonical" href="{url_for(code)}" />
{hreflangs(None)}
<style>{CSS}</style></head>
<body>
<div class="wrap">
<header>
<h1>{html.escape(HOME_TITLE[code].split(' | ')[0])}</h1>
<p class="sub">{html.escape(HOME_SUB[code])}</p>
<div class="langbar"><select id="langSel" aria-label="Language">{opts}</select></div>
</header>
<nav class="toc" aria-label="Tools">{links}</nav>
<footer><a href="../">French Listening Practice</a> · <a href="./calculators.html">{html.escape(ALLCALC[code])}</a> · <a href="../privacy.html">Privacy</a> · <a href="../about.html">About</a></footer>
</div>
{nav_js(code,None,'')}
</body>
</html>
'''
    open(f'{BASE}/{path}/index.html','w').write(page)
print('home landings done')

# root homepage: add hreflang + tool links already there; update links count check
idx=open(f'{BASE}/index.html').read()
if 'hreflang="fr"' not in idx:
    idx=idx.replace('<link rel="canonical" href="https://toolingua.com/" />',
                    '<link rel="canonical" href="https://toolingua.com/" />\n'+hreflangs(None),1)
    if 'hreflang="fr"' not in idx:  # no canonical found, insert before </head>
        idx=idx.replace('</head>',hreflangs(None)+'\n</head>',1)
    open(f'{BASE}/index.html','w').write(idx)
print('root index hreflang', 'hreflang="fr"' in open(f'{BASE}/index.html').read())

# sitemaps: per language + index
for code,path in LANGS:
    urls=[url_for(code),url_for(code)+'calculators.html']+[url_for(code,s) for s in TOOLS]
    if code=='en': urls+=['https://toolingua.com/about.html','https://toolingua.com/privacy.html']
    body=''.join(f'  <url><loc>{u}</loc><lastmod>2026-12-21</lastmod></url>\n' for u in urls)
    sm=f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n'
    name=f'sitemap-{path or "en"}.xml'
    open(f'{BASE}/{name}','w').write(sm)
    print(name,len(urls))
index='<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for code,path in LANGS:
    index+=f'  <sitemap><loc>https://toolingua.com/sitemap-{path or "en"}.xml</loc><lastmod>2026-12-21</lastmod></sitemap>\n'
index+='</sitemapindex>\n'
open(f'{BASE}/sitemap.xml','w').write(index)
print('sitemap index written')
