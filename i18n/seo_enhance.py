#!/usr/bin/env python3
"""Idempotent legitimate SEO enhancements for toolingua.com static pages.
Adds: robots/OG/Twitter/theme-color/favicon meta, BreadcrumbList/WebSite/
Organization/ItemList JSON-LD, same-language related-tool internal links,
root homepage hreflang fix, favicon.svg, og-image.svg, llms.txt, IndexNow key.
No keyword stuffing, no cloaking: related links and schema match visible pages.
"""
import os, re, json, html, hashlib

ROOT = os.path.join(os.path.dirname(__file__), "..", "public")
BASE = "https://toolingua.com"
LANGS = [("en",""),("zh-Hant","zh-hant"),("fr","fr"),("de","de"),("es","es"),
 ("pt","pt"),("it","it"),("nl","nl"),("ja","ja"),("ko","ko"),("zh-Hans","zh-hans"),
 ("ar","ar"),("hi","hi"),("ru","ru"),("id","id"),("tr","tr")]
LOCALE = {"en":"en_US","zh-Hant":"zh_TW","fr":"fr_FR","de":"de_DE","es":"es_ES",
 "pt":"pt_PT","it":"it_IT","nl":"nl_NL","ja":"ja_JP","ko":"ko_KR","zh-Hans":"zh_CN",
 "ar":"ar_AR","hi":"hi_IN","ru":"ru_RU","id":"id_ID","tr":"tr_TR"}
RELATED_LABEL = {"en":"Related free tools","zh-Hant":"相關免費工具","fr":"Outils gratuits associés",
 "de":"Ähnliche kostenlose Tools","es":"Herramientas gratuitas relacionadas",
 "pt":"Ferramentas gratuitas relacionadas","it":"Strumenti gratuiti correlati",
 "nl":"Gerelateerde gratis tools","ja":"関連する無料ツール","ko":"관련 무료 도구",
 "zh-Hans":"相关免费工具","ar":"أدوات مجانية ذات صلة","hi":"संबंधित मुफ़्त टूल",
 "ru":"Похожие бесплатные инструменты","id":"Alat gratis terkait","tr":"İlgili ücretsiz araçlar"}
CALC_LABEL = {"en":"All calculators","zh-Hant":"全部計算器","fr":"Tous les calculateurs",
 "de":"Alle Rechner","es":"Todas las calculadoras","pt":"Todas as calculadoras",
 "it":"Tutti i calcolatori","nl":"Alle rekenmachines","ja":"すべての計算ツール",
 "ko":"모든 계산기","zh-Hans":"全部计算器","ar":"جميع الحاسبات","hi":"सभी कैलकुलेटर",
 "ru":"Все калькуляторы","id":"Semua kalkulator","tr":"Tüm hesaplayıcılar"}
# Category groups for genuinely related internal linking
GROUPS = [
 ["french-number-converter","french-verb-conjugator","french-date-pronunciation","tcf-score-converter","delf-reading-practice","number-to-words"],
 ["recipe-scaler","cup-to-grams","oven-temperature-converter","bakers-percentage-calculator"],
 ["compound-interest-calculator","loan-calculator","dividend-yield-calculator","stock-average-down-calculator","kelly-criterion-calculator","financial-statement-red-flag-checker","percentage-calculator","discount-calculator","tip-calculator","sales-tax-tip-calculator"],
 ["herons-formula-calculator","pythagorean-theorem-calculator","quadratic-formula-calculator","circle-calculator","trapezoid-area-calculator","sphere-calculator","sequence-calculator","combination-permutation-calculator","gcd-lcm-calculator","prime-number-checker","fraction-calculator","standard-deviation-calculator","log-table-calculator","difference-of-squares-calculator","golden-ratio-calculator"],
 ["cm-to-inches-converter","kg-to-lbs-converter","miles-to-km-converter","liters-to-gallons-converter","celsius-to-fahrenheit-converter","unit-converter","angle-converter","energy-converter","pressure-converter","data-storage-converter","horsepower-to-kw-converter","speed-distance-time-calculator","time-duration-converter"],
 ["age-calculator","chinese-age-calculator","lunar-calendar-converter","chinese-zodiac-calculator","julian-calendar-converter","date-difference-calculator","due-date-calculator"],
 ["bmi-calculator","calorie-calculator","dog-age-calculator","heat-index-calculator","plant-care-guide"],
 ["word-counter","case-converter","password-generator","roman-numeral-converter"],
 ["shoe-size-converter","ring-size-converter","screen-ppi-calculator","aspect-ratio-calculator","illuminance-converter","fuel-cost-calculator","electricity-cost-calculator"],
]
GROUP_OF = {}
for g in GROUPS:
    for s in g: GROUP_OF[s] = g

def read(p):
    with open(p, encoding="utf-8", errors="ignore") as f: return f.read()
def write(p, s):
    with open(p, "w", encoding="utf-8") as f: f.write(s)

def title_of(path):
    m = re.search(r"<title>(.*?)</title>", read(path), re.S)
    t = html.unescape(m.group(1)).strip() if m else ""
    return t.split("|")[0].split("—")[0].strip() or t

# collect tool titles per language dir
lang_dirs = {code: prefix for code, prefix in LANGS}
tools = sorted({s for g in GROUPS for s in g if os.path.isdir(os.path.join(ROOT, s))})

changed = 0
for dirpath, _, files in os.walk(ROOT):
    for fn in files:
        if not fn.endswith(".html"): continue
        path = os.path.join(dirpath, fn)
        rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
        s = orig = read(path)
        if 'rel="canonical"' not in s:  # 404 etc.
            continue
        canon = re.search(r'rel="canonical" href="([^"]+)"', s).group(1)
        title_m = re.search(r"<title>(.*?)</title>", s, re.S)
        title = title_m.group(1).strip() if title_m else "Toolingua"
        desc_m = re.search(r'name="description" content="([^"]*)"', s)
        desc = desc_m.group(1) if desc_m else ""
        lang_m = re.search(r'<html lang="([^"]+)"', s)
        lang = lang_m.group(1) if lang_m else "en"
        if lang not in LOCALE: lang = "en"

        # root homepage: replace ?lang= hreflang duplicates with real language URLs
        if rel == "index.html":
            s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="https://toolingua\.com/\?lang=[^"]+" />\n', "", s)
            if 'hreflang="de"' not in s:
                links = "".join(
                    f'<link rel="alternate" hreflang="{c}" href="{BASE}/{p+"/" if p else ""}" />\n'
                    for c, p in LANGS)
                s = s.replace('<link rel="alternate" hreflang="x-default"',
                              links + '<link rel="alternate" hreflang="x-default"', 1)

        # favicon
        s = s.replace('<link rel="icon" href="data:," />',
                      '<link rel="icon" type="image/svg+xml" href="/favicon.svg" />')
        add = []
        if 'name="robots"' not in s:
            add.append('<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1" />')
        if 'name="theme-color"' not in s:
            add.append('<meta name="theme-color" content="#1d4ed8" />')
        if 'property="og:url"' not in s:
            add.append(f'<meta property="og:url" content="{canon}" />')
        if 'property="og:site_name"' not in s:
            add.append('<meta property="og:site_name" content="Toolingua" />')
        if 'property="og:locale"' not in s:
            add.append(f'<meta property="og:locale" content="{LOCALE[lang]}" />')
        if 'property="og:image"' not in s:
            add.append(f'<meta property="og:image" content="{BASE}/og-image.svg" />')
        if 'name="twitter:title"' not in s:
            add.append(f'<meta name="twitter:title" content="{title}" />')
            add.append(f'<meta name="twitter:description" content="{desc}" />')
            add.append(f'<meta name="twitter:image" content="{BASE}/og-image.svg" />')
        if add:
            s = s.replace("</title>", "</title>\n" + "\n".join(add), 1)

        # structured data
        prefix = lang_dirs.get(lang, "")
        home_url = f"{BASE}/{prefix+'/' if prefix else ''}"
        calc_url = f"{BASE}/{prefix+'/' if prefix else ''}calculators.html"
        slug = rel.split("/")[-2] if rel.endswith("/index.html") and "/" in rel else None
        is_home = rel == "index.html" or rel.split("/")[0] in {p for _,p in LANGS if p} and rel.count("/")==1
        is_calc = rel.endswith("calculators.html")
        schemas = []
        if is_home and '"@type":"WebSite"' not in s and '"@type": "WebSite"' not in s:
            schemas.append({"@context":"https://schema.org","@type":"WebSite","name":"Toolingua",
                "url":home_url,"inLanguage":lang,
                "publisher":{"@type":"Organization","name":"Toolingua","url":BASE+"/",
                             "logo":BASE+"/favicon.svg"}})
        if (slug in GROUP_OF or is_calc) and "BreadcrumbList" not in s:
            items = [{"@type":"ListItem","position":1,"name":"Toolingua","item":home_url},
                     {"@type":"ListItem","position":2,"name":CALC_LABEL[lang],"item":calc_url}]
            if slug:
                items.append({"@type":"ListItem","position":3,
                              "name":html.unescape(title).split("|")[0].strip(),"item":canon})
            schemas.append({"@context":"https://schema.org","@type":"BreadcrumbList",
                            "itemListElement":items})
        if is_calc and "ItemList" not in s:
            hrefs = re.findall(r'href="\./([a-z0-9-]+)/"', s)
            seen, elems = set(), []
            for h in hrefs:
                if h in seen: continue
                seen.add(h)
                elems.append({"@type":"ListItem","position":len(elems)+1,
                              "name":h.replace("-"," ").title(),
                              "url":f"{BASE}/{prefix+'/' if prefix else ''}{h}/"})
            if elems:
                schemas.append({"@context":"https://schema.org","@type":"ItemList",
                                "name":html.unescape(title).split("|")[0].strip(),
                                "numberOfItems":len(elems),"itemListElement":elems})
        if schemas:
            block = "".join('<script type="application/ld+json">'
                            + json.dumps(x, ensure_ascii=False, separators=(",",":"))
                            + "</script>\n" for x in schemas)
            s = s.replace("</head>", block + "</head>", 1)

        # related-tool internal links (visible, same language, genuinely related)
        if slug in GROUP_OF and "seo-related-tools" not in s:
            related = [x for x in GROUP_OF[slug] if x != slug][:8]
            lis = []
            for r in related:
                rp = os.path.join(ROOT, prefix, r, "index.html") if prefix else os.path.join(ROOT, r, "index.html")
                if not os.path.exists(rp):
                    rp = os.path.join(ROOT, r, "index.html")
                    href = f"/{r}/"
                else:
                    href = f"/{prefix+'/' if prefix else ''}{r}/"
                if os.path.exists(rp):
                    lis.append(f'<li><a href="{href}">{html.escape(title_of(rp))}</a></li>')
            if lis:
                nav = ('<!-- seo-related-tools -->\n<nav aria-label="'
                       + html.escape(RELATED_LABEL[lang])
                       + '" style="max-width:720px;margin:24px auto;padding:0 16px 32px;'
                         'font-family:system-ui,sans-serif">'
                       + f'<h2 style="font-size:18px">{html.escape(RELATED_LABEL[lang])}</h2>'
                       + '<ul style="line-height:1.9;padding-left:20px">'
                       + "".join(lis)
                       + f'<li><a href="{calc_url}">{html.escape(CALC_LABEL[lang])}</a></li>'
                       + "</ul></nav>\n")
                s = s.replace("</body>", nav + "</body>", 1)

        if s != orig:
            write(path, s); changed += 1

# static assets
write(os.path.join(ROOT, "favicon.svg"),
 '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
 '<rect width="64" height="64" rx="14" fill="#1d4ed8"/>'
 '<text x="32" y="44" font-family="Arial,sans-serif" font-size="36" font-weight="700" '
 'fill="#fff" text-anchor="middle">T</text></svg>\n')
write(os.path.join(ROOT, "og-image.svg"),
 '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">'
 '<rect width="1200" height="630" fill="#1d4ed8"/>'
 '<text x="600" y="290" font-family="Arial,sans-serif" font-size="110" font-weight="700" '
 'fill="#fff" text-anchor="middle">Toolingua</text>'
 '<text x="600" y="390" font-family="Arial,sans-serif" font-size="44" fill="#dbe7fb" '
 'text-anchor="middle">Free online calculators &amp; language tools</text></svg>\n')

top = ["french-number-converter","french-verb-conjugator","delf-reading-practice",
 "tcf-score-converter","sales-tax-tip-calculator","plant-care-guide","bmi-calculator",
 "compound-interest-calculator","loan-calculator","percentage-calculator",
 "log-table-calculator","difference-of-squares-calculator","financial-statement-red-flag-checker"]
llms = ["# Toolingua", "",
 "> Free online calculators, converters and French language learning tools in 16 languages. No sign-up; calculations run in the browser.", "",
 "## Main pages", f"- [All calculators]({BASE}/calculators.html)",
 f"- [About]({BASE}/about.html)", "", "## Popular tools"]
for t in top:
    p = os.path.join(ROOT, t, "index.html")
    if os.path.exists(p):
        llms.append(f"- [{title_of(p)}]({BASE}/{t}/)")
llms += ["", "## Languages", ", ".join(c for c, _ in LANGS), ""]
write(os.path.join(ROOT, "llms.txt"), "\n".join(llms))

# IndexNow key (official Bing/Yandex submission protocol)
key = hashlib.sha256(b"toolingua-indexnow-2026").hexdigest()[:32]
write(os.path.join(ROOT, key + ".txt"), key + "\n")
print(f"changed={changed} tools={len(tools)} indexnow_key_file={key}.txt")
