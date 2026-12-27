#!/usr/bin/env python3
# Batch 6 (2026-12-27): log table + difference of squares, x16 languages.
# Reuses add_batch4.py framework + generator section with count/guard patches.
import re
_src = open('/home/hatch/workspace/toolingua-repo/i18n/add_batch4.py').read()
_src = _src.replace("TODAY = '2026-12-23'", "TODAY = '2026-12-27'")
exec(_src.split('TOOLS = []')[0])          # GEN, LABELS, T, conv_body, conv_js, SUB/META templates
exec(re.search(r"(def fld\(.*?\n\n)TOOLS\.append", _src, re.S).group(1))  # fld()

LABELS.update({
 'logNumber':{'en':'Number (x)','zh-Hant':'數字 x','fr':'Nombre (x)','de':'Zahl (x)','es':'Número (x)','pt':'Número (x)','it':'Numero (x)','nl':'Getal (x)','ja':'数値 x','ko':'숫자 x','zh-Hans':'数字 x','ar':'العدد (x)','hi':'संख्या (x)','ru':'Число (x)','id':'Angka (x)','tr':'Sayı (x)'},
 'logBase':{'en':'Base (b)','zh-Hant':'底數 b','fr':'Base (b)','de':'Basis (b)','es':'Base (b)','pt':'Base (b)','it':'Base (b)','nl':'Grondtal (b)','ja':'底 b','ko':'밑 b','zh-Hans':'底数 b','ar':'الأساس (b)','hi':'आधार (b)','ru':'Основание (b)','id':'Basis (b)','tr':'Taban (b)'},
 'valueA':{'en':'Value of a','zh-Hant':'a 的值','fr':'Valeur de a','de':'Wert von a','es':'Valor de a','pt':'Valor de a','it':'Valore di a','nl':'Waarde van a','ja':'a の値','ko':'a 값','zh-Hans':'a 的值','ar':'قيمة a','hi':'a का मान','ru':'Значение a','id':'Nilai a','tr':'a değeri'},
 'valueB':{'en':'Value of b','zh-Hant':'b 的值','fr':'Valeur de b','de':'Wert von b','es':'Valor de b','pt':'Valor de b','it':'Valore di b','nl':'Waarde van b','ja':'b の値','ko':'b 값','zh-Hans':'b 的值','ar':'قيمة b','hi':'b का मान','ru':'Значение b','id':'Nilai b','tr':'b değeri'},
})

TOOLS = []
def N(en,zh,fr,de,es,pt,it,nl,ja,ko,zhs,ar,hi,ru,id_,tr):
    return {'en':en,'zh-Hant':zh,'fr':fr,'de':de,'es':es,'pt':pt,'it':it,'nl':nl,'ja':ja,'ko':ko,
            'zh-Hans':zhs,'ar':ar,'hi':hi,'ru':ru,'id':id_,'tr':tr}

TOOLS.append(T('log-table-calculator',
 N('Log Table & Logarithm Calculator','log 對照表與對數計算','Table de logarithmes et calculateur log','Logarithmentafel und Log-Rechner','Tabla de logaritmos y calculadora log','Tabela de logaritmos e calculadora log','Tabella dei logaritmi e calcolatore log','Logaritmetabel en log-calculator','対数表とlog計算機','로그표와 로그 계산기','log 对照表与对数计算','جدول اللوغاريتمات وحاسبة log','लॉग तालिका और लॉग कैलकुलेटर','Таблица логарифмов и калькулятор log','Tabel logaritma & kalkulator log','Log tablosu ve log hesaplayıcı'),
 'Log Table 1 to 100 & Logarithm Calculator (log, ln, log2) | Toolingua','log 對照表 1–100 與對數計算機（log、ln、log2）| Toolingua',
 'Logarithm calculator with a log table from 1 to 100: log10, ln and log2 values.','對數計算機附 1–100 log 對照表：log10、ln、log2 一次看。',
 'Free log table and logarithm calculator: log10(100) = 2, ln(e) = 1, log2(8) = 3. Full log table 1 to 100 with log10, ln and log2.',
 '免費 log 對照表與對數計算機：log10(100) = 2、ln(e) = 1、log2(8) = 3。附 1–100 完整對照表（log10、ln、log2）。',
 'log_b(x) = ln(x) ÷ ln(b)','log10(100) = 2 · ln(10) ≈ 2.3026 · log2(8) = 3',
 '<h2>How to read a log table</h2><p>A logarithm answers “what power gives this number?”: log10(100) = 2 because 10² = 100. The natural log ln uses base e ≈ 2.71828, so ln(10) ≈ 2.3026; log2 is the base-2 log used in computing, so log2(8) = 3 and log2(1024) = 10. Any base converts with log_b(x) = ln(x) ÷ ln(b) — enter x and b above, or scan the table below for log10, ln and log2 of every integer from 1 to 100. Logarithms turn multiplication into addition, which is why decibels, pH and the Richter scale are logarithmic.</p>',
 '<h2>log 對照表怎麼看</h2><p>對數回答「幾次方等於這個數」：log10(100) = 2，因為 10² = 100。自然對數 ln 的底是 e ≈ 2.71828，所以 ln(10) ≈ 2.3026；log2 是電腦科學常用的以 2 為底，log2(8) = 3、log2(1024) = 10。任意底數可用 log_b(x) = ln(x) ÷ ln(b) 換算：在上方輸入 x 與 b，或直接查下表 1–100 每個整數的 log10、ln 與 log2。對數把乘法變加法，所以分貝、pH 值與芮氏地震規模都是對數尺度。</p>',
 '<section class="calc"><div class="grid">' + fld('logNumber','lgX',100) + fld('logBase','lgB',10)
 + '</div><div class="result"><b id="out"></b></div>'
 + '<div style="overflow-x:auto;margin-top:1rem"><table id="logTbl" style="border-collapse:collapse;width:100%;text-align:right;font-variant-numeric:tabular-nums"></table></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*1000000)/1000000):'—';}"
 "function render(){const x=parseFloat(lgX.value),b=parseFloat(lgB.value);"
 "if(!(x>0)||!(b>0)||b===1){O.textContent='x > 0, b > 0, b ≠ 1';return;}"
 "O.textContent='log_'+fmt(b)+'('+fmt(x)+') = '+fmt(Math.log(x)/Math.log(b))"
 "+' · log10 = '+fmt(Math.log10(x))+' · ln = '+fmt(Math.log(x))+' · log2 = '+fmt(Math.log2(x));}"
 "['lgX','lgB'].forEach(id=>document.getElementById(id).addEventListener('input',render));window.__onLang=render;render();"
 "(function(){let h='<tr><th style=\"text-align:right;padding:4px 8px\">x</th><th style=\"padding:4px 8px\">log10(x)</th><th style=\"padding:4px 8px\">ln(x)</th><th style=\"padding:4px 8px\">log2(x)</th></tr>';"
 "for(let i=1;i<=100;i++){const s=i%10===0?'font-weight:700':'';"
 "h+='<tr style=\"'+s+'\"><td style=\"padding:2px 8px\">'+i+'</td><td style=\"padding:2px 8px\">'+Math.log10(i).toFixed(4)+'</td><td style=\"padding:2px 8px\">'+Math.log(i).toFixed(4)+'</td><td style=\"padding:2px 8px\">'+Math.log2(i).toFixed(4)+'</td></tr>';}"
 "document.getElementById('logTbl').innerHTML=h;})();"))

TOOLS.append(T('difference-of-squares-calculator',
 N('Difference of Squares Calculator','平方差公式計算','Calculateur de différence de carrés','Differenz von Quadraten Rechner','Calculadora de diferencia de cuadrados','Calculadora de diferença de quadrados','Calcolatore differenza di quadrati','Verschil van kwadraten calculator','平方の差の計算機','제곱의 차 계산기','平方差公式计算','حاسبة فرق المربعين','वर्गों के अंतर का कैलकुलेटर','Калькулятор разности квадратов','Kalkulator selisih kuadrat','İki kare farkı hesaplayıcı'),
 'Difference of Squares Calculator — a² − b² = (a+b)(a−b) | Toolingua','平方差公式計算 — a² − b² = (a+b)(a−b) | Toolingua',
 'Factor and evaluate a² − b² with the difference of squares formula, step by step.','用平方差公式因式分解並計算 a² − b²，附步驟。',
 'Free difference of squares calculator: 101² − 99² = (101+99)(101−99) = 200 × 2 = 400. Factor a² − b² instantly with steps.',
 '免費平方差公式計算：101² − 99² = (101+99)(101−99) = 200 × 2 = 400。因式分解 a² − b² 附步驟。',
 'a² − b² = (a + b)(a − b)','101² − 99² = 200 × 2 = 400',
 '<h2>The difference of squares formula</h2><p>For any a and b, a² − b² = (a + b)(a − b). It turns hard subtractions into easy multiplications: 101² − 99² = (101 + 99)(101 − 99) = 200 × 2 = 400, and 52² − 48² = 100 × 4 = 400. It also factors expressions: x² − 25 = (x + 5)(x − 5), and 9x² − 16 = (3x + 4)(3x − 4). Working backwards, (a + b)(a − b) expands to a² − b² because the cross terms +ab and −ab cancel. Enter a and b above to see the factorization and the value.</p>',
 '<h2>平方差公式</h2><p>對任意 a、b，a² − b² = (a + b)(a − b)。它把難減的平方變成好算的乘法：101² − 99² = (101 + 99)(101 − 99) = 200 × 2 = 400；52² − 48² = 100 × 4 = 400。也能因式分解：x² − 25 = (x + 5)(x − 5)，9x² − 16 = (3x + 4)(3x − 4)。反過來展開 (a + b)(a − b)，中間的 +ab 與 −ab 互相抵消，就得到 a² − b²。在上方輸入 a、b 即可看到因式分解與結果。</p>',
 '<section class="calc"><div class="grid">' + fld('valueA','dsA',101) + fld('valueB','dsB',99)
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*1000000)/1000000):'—';}"
 "function render(){const a=parseFloat(dsA.value),b=parseFloat(dsB.value);"
 "O.textContent=fmt(a)+'² − '+fmt(b)+'² = ('+fmt(a)+' + '+fmt(b)+')('+fmt(a)+' − '+fmt(b)+') = '"
 "+fmt(a+b)+' × '+fmt(a-b)+' = '+fmt(a*a-b*b);}"
 "['dsA','dsB'].forEach(id=>document.getElementById(id).addEventListener('input',render));window.__onLang=render;render();"))

# ---- run the batch4 generator section with patches (68 -> 70 tools) ----
gen = _src.split('# localized unit labels')[1]
gen = '# localized unit labels' + gen
gen = gen.replace("idx = idx.replace('All free tools (39)', 'All free tools (51)')",
                  "idx = re.sub(r'All free tools \\(\\d+\\)', 'All free tools (%d)' % (len(ALL_SLUGS)+1), idx)")
gen = gen.replace("'cm-to-inches-converter'", "'log-table-calculator'")
gen = gen.replace("page = page.replace('38 ', '51 ').replace('38種', '51種').replace('38개', '51개')",
                  "page = re.sub(r'\\b\\d+ (?=outils|kostenlose|herramientas|ferramentas|strumenti|gratis|أداة|मुफ़्त|бесплатных|alat|ücretsiz|個免費|个免费)', '%d ' % (len(ALL_SLUGS)+1), page); page = re.sub(r'\\d+(種|개)', r'%d\\1' % (len(ALL_SLUGS)+1), page)")
gen = gen.replace("""idx = idx.replace('<a href="./loan-calculator/">Loan Calculator</a></div></details>',
                      '<a href="./loan-calculator/">Loan Calculator</a>' + add + '</div></details>')""",
"""idx = idx.replace('</div></details>', add + '</div></details>', 1)""")
exec(gen)
