#!/usr/bin/env python3
# Batch 4 (2026-12-23): add 12 calculator/converter tools x 16 languages.
# Generates public/<lang>/<slug>/index.html following the existing page pattern,
# updates homepage tool list (39 -> 51), calculators pages, language landings,
# sitemaps, and i18n/*.json tool entries. Does NOT touch existing tool pages or DELF.
import os, re, json, html

ROOT = '/home/hatch/workspace/toolingua-repo'
BASE = ROOT + '/public'
LANGS = [('en',''),('zh-Hant','zh-hant'),('fr','fr'),('de','de'),('es','es'),('pt','pt'),
         ('it','it'),('nl','nl'),('ja','ja'),('ko','ko'),('zh-Hans','zh-hans'),('ar','ar'),
         ('hi','hi'),('ru','ru'),('id','id'),('tr','tr')]
LANG_OPTS = [["zh-Hant","繁體中文"],["en","English"],["fr","Français"],["de","Deutsch"],["es","Español"],
             ["pt","Português"],["it","Italiano"],["nl","Nederlands"],["ja","日本語"],["ko","한국어"],
             ["zh-Hans","简体中文"],["ar","العربية"],["hi","हिन्दी"],["ru","Русский"],["id","Bahasa Indonesia"],["tr","Türkçe"]]
TODAY = '2026-12-23'

# generic UI strings per language: backPractice, moreTools, howItWorks, freeNote
GEN = {
 'en':      ("French Listening Practice","More free tools","How it works","Free to use, no sign-up. The calculation runs entirely in your browser."),
 'zh-Hant': ("法文聽力練習","更多免費工具","計算方式","免費使用、免註冊，計算完全在你的瀏覽器內完成。"),
 'fr':      ("Entraînement à la compréhension orale du français","Plus d’outils gratuits","Comment ça marche","Gratuit, sans inscription. Le calcul se fait entièrement dans votre navigateur."),
 'de':      ("Französisch-Hörverständnis üben","Weitere kostenlose Werkzeuge","So funktioniert es","Kostenlos, ohne Anmeldung. Die Berechnung läuft vollständig in Ihrem Browser."),
 'es':      ("Práctica de comprensión auditiva en francés","Más herramientas gratuitas","Cómo funciona","Gratis, sin registro. El cálculo se realiza por completo en tu navegador."),
 'pt':      ("Prática de compreensão oral em francês","Mais ferramentas gratuitas","Como funciona","Grátis, sem cadastro. O cálculo é feito inteiramente no seu navegador."),
 'it':      ("Esercizi di ascolto in francese","Altri strumenti gratuiti","Come funziona","Gratuito, senza registrazione. Il calcolo avviene interamente nel tuo browser."),
 'nl':      ("Frans luisteren oefenen","Meer gratis tools","Hoe het werkt","Gratis, zonder registratie. De berekening gebeurt volledig in je browser."),
 'ja':      ("フランス語リスニング練習","その他の無料ツール","計算方法","無料・登録不要。計算はすべてブラウザ内で行われます。"),
 'ko':      ("프랑스어 듣기 연습","무료 도구 더 보기","계산 방법","무료, 가입 불필요. 계산은 모두 브라우저 안에서 이루어집니다."),
 'zh-Hans': ("法语听力练习","更多免费工具","计算方法","免费使用、免注册，计算完全在你的浏览器内完成。"),
 'ar':      ("تدريب الاستماع للفرنسية","المزيد من الأدوات المجانية","كيف يعمل","مجاني، دون تسجيل. يتم الحساب بالكامل في متصفحك."),
 'hi':      ("फ्रेंच सुनने का अभ्यास","और मुफ़्त उपकरण","यह कैसे काम करता है","मुफ़्त, बिना पंजीकरण। गणना पूरी तरह आपके ब्राउज़र में होती है।"),
 'ru':      ("Практика аудирования на французском","Ещё бесплатные инструменты","Как это работает","Бесплатно, без регистрации. Расчёт выполняется полностью в вашем браузере."),
 'id':      ("Latihan Mendengarkan Bahasa Prancis","Alat gratis lainnya","Cara kerja","Gratis, tanpa daftar. Perhitungan dilakukan sepenuhnya di browser Anda."),
 'tr':      ("Fransızca Dinleme Pratiği","Daha fazla ücretsiz araç","Nasıl çalışır","Ücretsiz, kayıt gerekmez. Hesaplama tamamen tarayıcınızda yapılır."),
}

# shared field labels: key -> {lang: text}; missing langs fall back to en
LABELS = {
 'bill':   {'en':'Bill amount','zh-Hant':'帳單金額','fr':'Montant de l’addition','de':'Rechnungsbetrag','es':'Importe de la cuenta','pt':'Valor da conta','it':'Importo del conto','nl':'Rekeningbedrag','ja':'合計金額','ko':'계산서 금액','zh-Hans':'账单金额','ar':'مبلغ الفاتورة','hi':'बिल राशि','ru':'Сумма счёта','id':'Jumlah tagihan','tr':'Hesap tutarı'},
 'tipPct': {'en':'Tip (%)','zh-Hant':'小費 (%)','fr':'Pourboire (%)','de':'Trinkgeld (%)','es':'Propina (%)','pt':'Gorjeta (%)','it':'Mancia (%)','nl':'Fooi (%)','ja':'チップ（%）','ko':'팁(%)','zh-Hans':'小费 (%)','ar':'الإكرامية (%)','hi':'टिप (%)','ru':'Чаевые (%)','id':'Tip (%)','tr':'Bahşiş (%)'},
 'people': {'en':'Number of people','zh-Hant':'人數','fr':'Nombre de personnes','de':'Anzahl der Personen','es':'Número de personas','pt':'Número de pessoas','it':'Numero di persone','nl':'Aantal personen','ja':'人数','ko':'인원수','zh-Hans':'人数','ar':'عدد الأشخاص','hi':'लोगों की संख्या','ru':'Количество человек','id':'Jumlah orang','tr':'Kişi sayısı'},
 'price':  {'en':'Original price','zh-Hant':'原價','fr':'Prix d’origine','de':'Originalpreis','es':'Precio original','pt':'Preço original','it':'Prezzo originale','nl':'Oorspronkelijke prijs','ja':'元の価格','ko':'원래 가격','zh-Hans':'原价','ar':'السعر الأصلي','hi':'मूल कीमत','ru':'Исходная цена','id':'Harga asli','tr':'Orijinal fiyat'},
 'offPct': {'en':'Discount (%)','zh-Hant':'折扣 (%)','fr':'Remise (%)','de':'Rabatt (%)','es':'Descuento (%)','pt':'Desconto (%)','it':'Sconto (%)','nl':'Korting (%)','ja':'割引率（%）','ko':'할인율(%)','zh-Hans':'折扣 (%)','ar':'الخصم (%)','hi':'छूट (%)','ru':'Скидка (%)','id':'Diskon (%)','tr':'İndirim (%)'},
 'taxPct': {'en':'Sales tax (%)','zh-Hant':'稅率 (%)','fr':'Taxe (%)','de':'Steuer (%)','es':'Impuesto (%)','pt':'Imposto (%)','it':'Imposta (%)','nl':'Belasting (%)','ja':'税率（%）','ko':'세율(%)','zh-Hans':'税率 (%)','ar':'الضريبة (%)','hi':'कर (%)','ru':'Налог (%)','id':'Pajak (%)','tr':'Vergi (%)'},
 'startDate':{'en':'Start date','zh-Hant':'開始日期','fr':'Date de début','de':'Startdatum','es':'Fecha de inicio','pt':'Data inicial','it':'Data di inizio','nl':'Startdatum','ja':'開始日','ko':'시작 날짜','zh-Hans':'开始日期','ar':'تاريخ البدء','hi':'प्रारंभ तिथि','ru':'Дата начала','id':'Tanggal mulai','tr':'Başlangıç tarihi'},
 'endDate':{'en':'End date','zh-Hant':'結束日期','fr':'Date de fin','de':'Enddatum','es':'Fecha de fin','pt':'Data final','it':'Data di fine','nl':'Einddatum','ja':'終了日','ko':'종료 날짜','zh-Hans':'结束日期','ar':'تاريخ الانتهاء','hi':'समाप्ति तिथि','ru':'Дата окончания','id':'Tanggal akhir','tr':'Bitiş tarihi'},
 'hours':  {'en':'Hours','zh-Hant':'小時','fr':'Heures','de':'Stunden','es':'Horas','pt':'Horas','it':'Ore','nl':'Uren','ja':'時間','ko':'시간','zh-Hans':'小时','ar':'ساعات','hi':'घंटे','ru':'Часы','id':'Jam','tr':'Saat'},
 'minutes':{'en':'Minutes','zh-Hant':'分鐘','fr':'Minutes','de':'Minuten','es':'Minutos','pt':'Minutos','it':'Minuti','nl':'Minuten','ja':'分','ko':'분','zh-Hans':'分钟','ar':'دقائق','hi':'मिनट','ru':'Минуты','id':'Menit','tr':'Dakika'},
 'seconds':{'en':'Seconds','zh-Hant':'秒','fr':'Secondes','de':'Sekunden','es':'Segundos','pt':'Segundos','it':'Secondi','nl':'Seconden','ja':'秒','ko':'초','zh-Hans':'秒','ar':'ثوانٍ','hi':'सेकंड','ru':'Секунды','id':'Detik','tr':'Saniye'},
 'sex':    {'en':'Sex','zh-Hant':'性別','fr':'Sexe','de':'Geschlecht','es':'Sexo','pt':'Sexo','it':'Sesso','nl':'Geslacht','ja':'性別','ko':'성별','zh-Hans':'性别','ar':'الجنس','hi':'लिंग','ru':'Пол','id':'Jenis kelamin','tr':'Cinsiyet'},
 'male':   {'en':'Male','zh-Hant':'男','fr':'Homme','de':'Mann','es':'Hombre','pt':'Homem','it':'Uomo','nl':'Man','ja':'男性','ko':'남성','zh-Hans':'男','ar':'ذكر','hi':'पुरुष','ru':'Мужчина','id':'Pria','tr':'Erkek'},
 'female': {'en':'Female','zh-Hant':'女','fr':'Femme','de':'Frau','es':'Mujer','pt':'Mulher','it':'Donna','nl':'Vrouw','ja':'女性','ko':'여성','zh-Hans':'女','ar':'أنثى','hi':'महिला','ru':'Женщина','id':'Wanita','tr':'Kadın'},
 'age':    {'en':'Age (years)','zh-Hant':'年齡（歲）','fr':'Âge (ans)','de':'Alter (Jahre)','es':'Edad (años)','pt':'Idade (anos)','it':'Età (anni)','nl':'Leeftijd (jaar)','ja':'年齢（歳）','ko':'나이(세)','zh-Hans':'年龄（岁）','ar':'العمر (سنوات)','hi':'आयु (वर्ष)','ru':'Возраст (лет)','id':'Usia (tahun)','tr':'Yaş (yıl)'},
 'weightKg':{'en':'Weight (kg)','zh-Hant':'體重（公斤）','fr':'Poids (kg)','de':'Gewicht (kg)','es':'Peso (kg)','pt':'Peso (kg)','it':'Peso (kg)','nl':'Gewicht (kg)','ja':'体重（kg）','ko':'체중(kg)','zh-Hans':'体重（公斤）','ar':'الوزن (كجم)','hi':'वजन (किग्रा)','ru':'Вес (кг)','id':'Berat (kg)','tr':'Kilo (kg)'},
 'heightCm':{'en':'Height (cm)','zh-Hant':'身高（公分）','fr':'Taille (cm)','de':'Größe (cm)','es':'Altura (cm)','pt':'Altura (cm)','it':'Altezza (cm)','nl':'Lengte (cm)','ja':'身長（cm）','ko':'키(cm)','zh-Hans':'身高（厘米）','ar':'الطول (سم)','hi':'ऊंचाई (सेमी)','ru':'Рост (см)','id':'Tinggi (cm)','tr':'Boy (cm)'},
 'activity':{'en':'Activity level','zh-Hant':'活動量','fr':'Niveau d’activité','de':'Aktivitätslevel','es':'Nivel de actividad','pt':'Nível de atividade','it':'Livello di attività','nl':'Activiteitsniveau','ja':'活動レベル','ko':'활동 수준','zh-Hans':'活动量','ar':'مستوى النشاط','hi':'गतिविधि स्तर','ru':'Уровень активности','id':'Tingkat aktivitas','tr':'Aktivite düzeyi'},
 'act1':   {'en':'Sedentary (desk job)','zh-Hant':'久坐（辦公室）','fr':'Sédentaire','de':'Sitzend','es':'Sedentario','pt':'Sedentário','it':'Sedentario','nl':'Zittend','ja':'座り仕事中心','ko':'앉아서 일함','zh-Hans':'久坐（办公室）','ar':'قليل الحركة','hi':'बैठा हुआ काम','ru':'Малоподвижный','id':'Duduk terus','tr':'Hareketsiz'},
 'act2':   {'en':'Light (1–3 days/week)','zh-Hant':'輕度（每週 1–3 天）','fr':'Léger (1–3 j/sem)','de':'Leicht (1–3 Tage/Woche)','es':'Ligero (1–3 días/sem)','pt':'Leve (1–3 dias/sem)','it':'Leggero (1–3 giorni/sett)','nl':'Licht (1–3 dagen/week)','ja':'軽い（週1–3日）','ko':'가벼움(주 1–3일)','zh-Hans':'轻度（每周 1–3 天）','ar':'خفيف (1–3 أيام/أسبوع)','hi':'हल्का (1–3 दिन/सप्ताह)','ru':'Лёгкий (1–3 дня/нед)','id':'Ringan (1–3 hari/minggu)','tr':'Hafif (haftada 1–3 gün)'},
 'act3':   {'en':'Moderate (3–5 days/week)','zh-Hant':'中度（每週 3–5 天）','fr':'Modéré (3–5 j/sem)','de':'Mäßig (3–5 Tage/Woche)','es':'Moderado (3–5 días/sem)','pt':'Moderado (3–5 dias/sem)','it':'Moderato (3–5 giorni/sett)','nl':'Matig (3–5 dagen/week)','ja':'中程度（週3–5日）','ko':'보통(주 3–5일)','zh-Hans':'中度（每周 3–5 天）','ar':'متوسط (3–5 أيام/أسبوع)','hi':'मध्यम (3–5 दिन/सप्ताह)','ru':'Умеренный (3–5 дней/нед)','id':'Sedang (3–5 hari/minggu)','tr':'Orta (haftada 3–5 gün)'},
 'act4':   {'en':'Active (6–7 days/week)','zh-Hant':'高度（每週 6–7 天）','fr':'Actif (6–7 j/sem)','de':'Aktiv (6–7 Tage/Woche)','es':'Activo (6–7 días/sem)','pt':'Ativo (6–7 dias/sem)','it':'Attivo (6–7 giorni/sett)','nl':'Actief (6–7 dagen/week)','ja':'活発（週6–7日）','ko':'활동적(주 6–7일)','zh-Hans':'高度（每周 6–7 天）','ar':'نشط (6–7 أيام/أسبوع)','hi':'सक्रिय (6–7 दिन/सप्ताह)','ru':'Активный (6–7 дней/нед)','id':'Aktif (6–7 hari/minggu)','tr':'Aktif (haftada 6–7 gün)'},
 'act5':   {'en':'Athlete / physical job','zh-Hant':'運動員／體力工作','fr':'Athlète / travail physique','de':'Sportler / körperliche Arbeit','es':'Atleta / trabajo físico','pt':'Atleta / trabalho físico','it':'Atleta / lavoro fisico','nl':'Atleet / fysiek werk','ja':'アスリート／肉体労働','ko':'운동선수/육체노동','zh-Hans':'运动员／体力工作','ar':'رياضي / عمل بدني','hi':'खिलाड़ी / शारीरिक काम','ru':'Спортсмен / физическая работа','id':'Atlet / kerja fisik','tr':'Sporcu / fiziksel iş'},
 'distanceKm':{'en':'Distance (km)','zh-Hant':'距離（公里）','fr':'Distance (km)','de':'Strecke (km)','es':'Distancia (km)','pt':'Distância (km)','it':'Distanza (km)','nl':'Afstand (km)','ja':'距離（km）','ko':'거리(km)','zh-Hans':'距离（公里）','ar':'المسافة (كم)','hi':'दूरी (किमी)','ru':'Расстояние (км)','id':'Jarak (km)','tr':'Mesafe (km)'},
 'consumption':{'en':'Fuel use (L/100 km)','zh-Hant':'油耗（公升/100 公里）','fr':'Consommation (L/100 km)','de':'Verbrauch (L/100 km)','es':'Consumo (L/100 km)','pt':'Consumo (L/100 km)','it':'Consumo (L/100 km)','nl':'Verbruik (L/100 km)','ja':'燃費（L/100km）','ko':'연비(L/100km)','zh-Hans':'油耗（升/100 公里）','ar':'الاستهلاك (لتر/100 كم)','hi':'ईंधन खपत (लीटर/100 किमी)','ru':'Расход (л/100 км)','id':'Konsumsi (L/100 km)','tr':'Tüketim (L/100 km)'},
 'fuelPrice':{'en':'Fuel price (per liter)','zh-Hant':'油價（每公升）','fr':'Prix du carburant (par litre)','de':'Kraftstoffpreis (pro Liter)','es':'Precio del combustible (por litro)','pt':'Preço do combustível (por litro)','it':'Prezzo carburante (al litro)','nl':'Brandstofprijs (per liter)','ja':'燃料価格（1Lあたり）','ko':'연료 가격(리터당)','zh-Hans':'油价（每升）','ar':'سعر الوقود (للتر)','hi':'ईंधन कीमत (प्रति लीटर)','ru':'Цена топлива (за литр)','id':'Harga bahan bakar (per liter)','tr':'Yakıt fiyatı (litre başına)'},
 'watts':  {'en':'Power (watts)','zh-Hant':'功率（瓦特）','fr':'Puissance (watts)','de':'Leistung (Watt)','es':'Potencia (vatios)','pt':'Potência (watts)','it':'Potenza (watt)','nl':'Vermogen (watt)','ja':'消費電力（W）','ko':'전력(와트)','zh-Hans':'功率（瓦特）','ar':'القدرة (واط)','hi':'शक्ति (वाट)','ru':'Мощность (ватт)','id':'Daya (watt)','tr':'Güç (watt)'},
 'hoursDay':{'en':'Hours per day','zh-Hant':'每天使用時數','fr':'Heures par jour','de':'Stunden pro Tag','es':'Horas al día','pt':'Horas por dia','it':'Ore al giorno','nl':'Uren per dag','ja':'1日の使用時間','ko':'하루 사용 시간','zh-Hans':'每天使用时数','ar':'ساعات في اليوم','hi':'प्रति दिन घंटे','ru':'Часов в день','id':'Jam per hari','tr':'Günde saat'},
 'daysUse':{'en':'Days of use','zh-Hant':'使用天數','fr':'Jours d’utilisation','de':'Nutzungstage','es':'Días de uso','pt':'Dias de uso','it':'Giorni di utilizzo','nl':'Gebruiks dagen','ja':'使用日数','ko':'사용 일수','zh-Hans':'使用天数','ar':'أيام الاستخدام','hi':'उपयोग के दिन','ru':'Дней использования','id':'Hari pemakaian','tr':'Kullanım günü'},
 'kwhPrice':{'en':'Electricity price (per kWh)','zh-Hant':'電價（每度/kWh）','fr':'Prix de l’électricité (par kWh)','de':'Strompreis (pro kWh)','es':'Precio de la electricidad (por kWh)','pt':'Preço da eletricidade (por kWh)','it':'Prezzo elettricità (per kWh)','nl':'Elektriciteitsprijs (per kWh)','ja':'電気料金（1kWhあたり）','ko':'전기 요금(kWh당)','zh-Hans':'电价（每度/kWh）','ar':'سعر الكهرباء (لكل كيلوواط ساعة)','hi':'बिजली कीमत (प्रति kWh)','ru':'Цена электричества (за кВт·ч)','id':'Harga listrik (per kWh)','tr':'Elektrik fiyatı (kWh başına)'},
}
def lab(key, code):
    d = LABELS[key]
    return d.get(code, d['en'])

# sub/meta templates for languages other than en/zh-Hant: {h1} {ex}
SUB_TMPL = {
 'fr':"{h1} gratuit en ligne, résultat instantané, sans inscription.",
 'de':"{h1} kostenlos online, sofortiges Ergebnis, ohne Anmeldung.",
 'es':"{h1} gratis en línea, resultado instantáneo, sin registro.",
 'pt':"{h1} grátis online, resultado instantâneo, sem cadastro.",
 'it':"{h1} gratuito online, risultato immediato, senza registrazione.",
 'nl':"{h1} gratis online, direct resultaat, zonder registratie.",
 'ja':"{h1}：無料オンライン、即時結果、登録不要。",
 'ko':"{h1}: 무료 온라인, 즉시 결과, 가입 불필요.",
 'zh-Hans':"{h1}：免费在线计算，即时出结果，免注册。",
 'ar':"{h1}: مجاني عبر الإنترنت، نتيجة فورية، دون تسجيل.",
 'hi':"{h1}: मुफ़्त ऑनलाइन, तुरंत परिणाम, बिना पंजीकरण।",
 'ru':"{h1}: бесплатно онлайн, мгновенный результат, без регистрации.",
 'id':"{h1}: gratis online, hasil instan, tanpa daftar.",
 'tr':"{h1}: ücretsiz çevrimiçi, anında sonuç, kayıt gerekmez.",
}
META_TMPL = {
 'fr':"{h1} gratuit en ligne. {ex} Résultat instantané, sans inscription.",
 'de':"{h1} kostenlos online. {ex} Sofortiges Ergebnis, ohne Anmeldung.",
 'es':"{h1} gratis en línea. {ex} Resultado instantáneo, sin registro.",
 'pt':"{h1} grátis online. {ex} Resultado instantâneo, sem cadastro.",
 'it':"{h1} gratuito online. {ex} Risultato immediato, senza registrazione.",
 'nl':"{h1} gratis online. {ex} Direct resultaat, zonder registratie.",
 'ja':"{h1}（無料オンライン）。{ex} 即時結果、登録不要。",
 'ko':"{h1}(무료 온라인). {ex} 즉시 결과, 가입 불필요.",
 'zh-Hans':"{h1}（免费在线）。{ex} 即时出结果，免注册。",
 'ar':"{h1} مجانًا عبر الإنترنت. {ex} نتيجة فورية، دون تسجيل.",
 'hi':"{h1} मुफ़्त ऑनलाइन। {ex} तुरंत परिणाम, बिना पंजीकरण।",
 'ru':"{h1} бесплатно онлайн. {ex} Мгновенный результат, без регистрации.",
 'id':"{h1} gratis online. {ex} Hasil instan, tanpa daftar.",
 'tr':"{h1} ücretsiz çevrimiçi. {ex} Anında sonuç, kayıt gerekmez.",
}

def T(slug, names, title_en, title_zh, sub_en, sub_zh, meta_en, meta_zh, formula, example, seo_en, seo_zh, body, js):
    return dict(slug=slug, names=names, title_en=title_en, title_zh=title_zh, sub_en=sub_en, sub_zh=sub_zh,
                meta_en=meta_en, meta_zh=meta_zh, formula=formula, example=example,
                seo_en=seo_en, seo_zh=seo_zh, body=body, js=js)

def conv_body(id1, lab1, val1, id2, lab2, val2, extra=''):
    return (f'<section class="calc"><div class="grid">'
            f'<label class="f"><span>{lab1}</span><input type="number" id="{id1}" value="{val1}" step="any"></label>'
            f'<label class="f"><span>{lab2}</span><input type="number" id="{id2}" value="{val2}" step="any"></label></div>'
            f'<div class="result"><b id="out"></b></div>{extra}</section>')

def conv_js(id1, id2, fwd, back, render):
    return (f"const A=document.getElementById('{id1}'),B=document.getElementById('{id2}'),O=document.getElementById('out');"
            f"function fmt(n){{return isFinite(n)?String(Math.round(n*10000)/10000):'—';}}"
            f"function render(){{{render}}}"
            f"A.addEventListener('input',()=>{{const v=parseFloat(A.value);B.value=isFinite(v)?Math.round(({fwd})*10000)/10000:'';render();}});"
            f"B.addEventListener('input',()=>{{const v=parseFloat(B.value);A.value=isFinite(v)?Math.round(({back})*10000)/10000:'';render();}});"
            f"window.__onLang=render;render();")

TOOLS = []

TOOLS.append(T('cm-to-inches-converter',
 {'en':'CM to Inches Converter','zh-Hant':'公分英吋換算','fr':'Convertisseur cm en pouces','de':'cm in Zoll Umrechner','es':'Convertidor de cm a pulgadas','pt':'Conversor de cm para polegadas','it':'Convertitore cm in pollici','nl':'Cm naar inch omrekenen','ja':'cmからインチへの変換','ko':'cm에서 인치로 변환','zh-Hans':'厘米英寸换算','ar':'تحويل سم إلى بوصة','hi':'सेमी से इंच कनवर्टर','ru':'Конвертер см в дюймы','id':'Konverter cm ke inci','tr':'Cm inç çevirici'},
 'CM to Inches Converter — Centimeters to Inches & Feet | Toolingua','公分英吋換算 — cm 轉 inch 與英尺 | Toolingua',
 'Convert centimeters to inches and feet instantly, both directions.','公分與英吋雙向即時換算，附英尺英吋表示。',
 'Free cm to inches converter: 100 cm = 39.37 inches. Convert centimeters to inches and feet, or inches back to cm, instantly.',
 '免費公分英吋換算：100 cm = 39.37 英吋。公分轉英吋、英尺，或英吋轉回公分，即時計算。',
 'inches = cm ÷ 2.54','100 cm = 39.37 in',
 '<h2>How to convert cm to inches</h2><p>One inch is exactly 2.54 centimeters, so divide centimeters by 2.54: 100 cm ÷ 2.54 ≈ 39.37 inches, which is 3 feet 3.37 inches. To go the other way, multiply inches by 2.54. A common shortcut is that 30 cm is roughly one foot (12 inches = 30.48 cm).</p><h3>Where you will use it</h3><p>Screen sizes, clothing measurements, height (170 cm ≈ 5 ft 7 in) and furniture dimensions are the usual cases. This converter works in both directions as you type.</p>',
 '<h2>公分如何換算英吋</h2><p>1 英吋精確等於 2.54 公分，所以公分除以 2.54 就是英吋：100 cm ÷ 2.54 ≈ 39.37 英吋，也就是 3 英尺 3.37 英吋。反過來英吋乘以 2.54 就是公分。快速估算：30 公分約等於 1 英尺（12 英吋 = 30.48 公分）。</p><h3>常見用途</h3><p>螢幕尺寸、衣服尺寸、身高（170 cm 約 5 英尺 7 英吋）與家具尺寸最常用。本工具輸入任一邊即時雙向換算。</p>',
 conv_body('cm','Centimeters (cm)',100,'inch','Inches (in)',39.37),
 conv_js('cm','inch','v/2.54','v*2.54',
   "const cm=parseFloat(A.value),inch=parseFloat(B.value);const ft=Math.floor(inch/12),r=inch-ft*12;"
   "O.textContent=fmt(cm)+' cm = '+fmt(inch)+' in = '+ft+' ft '+fmt(r)+' in';")))

TOOLS.append(T('kg-to-lbs-converter',
 {'en':'KG to LBS Converter','zh-Hant':'公斤磅換算','fr':'Convertisseur kg en livres (lbs)','de':'kg in lbs Umrechner','es':'Convertidor de kg a libras','pt':'Conversor de kg para libras','it':'Convertitore kg in libbre','nl':'Kg naar lbs omrekenen','ja':'kgからポンドへの変換','ko':'kg에서 파운드로 변환','zh-Hans':'公斤磅换算','ar':'تحويل كجم إلى رطل','hi':'किग्रा से पाउंड कनवर्टर','ru':'Конвертер кг в фунты','id':'Konverter kg ke lbs','tr':'Kg lbs çevirici'},
 'KG to LBS Converter — Kilograms to Pounds | Toolingua','公斤磅換算 — kg 轉 lbs | Toolingua',
 'Convert kilograms to pounds and back instantly.','公斤與磅雙向即時換算。',
 'Free kg to lbs converter: 70 kg = 154.32 lbs. Convert kilograms to pounds or pounds back to kg instantly.',
 '免費公斤磅換算：70 kg = 154.32 磅。公斤轉磅、磅轉公斤即時計算。',
 'lbs = kg × 2.20462','70 kg = 154.32 lbs',
 '<h2>How to convert kg to lbs</h2><p>One kilogram is about 2.20462 pounds, so multiply kilograms by 2.20462: 70 kg × 2.20462 ≈ 154.32 lbs. To convert pounds back to kilograms, divide by 2.20462 (or multiply by 0.453592). For a rough mental estimate, double the kilos and add 10%.</p><h3>Common reference points</h3><p>A 23 kg checked bag limit is about 50.7 lbs; a 10 kg carry-on is about 22 lbs. Body weight, gym plates and parcel weights are the usual conversions.</p>',
 '<h2>公斤如何換算磅</h2><p>1 公斤約等於 2.20462 磅，公斤乘以 2.20462 就是磅：70 kg × 2.20462 ≈ 154.32 磅。磅換回公斤則除以 2.20462（或乘以 0.453592）。心算估算可用「公斤乘 2 再加 10%」。</p><h3>常見對照</h3><p>託運行李 23 kg 約 50.7 磅；手提行李 10 kg 約 22 磅。體重、健身槓片與包裹重量最常用到。</p>',
 conv_body('kg','Kilograms (kg)',70,'lb','Pounds (lbs)',154.32),
 conv_js('kg','lb','v*2.2046226218','v/2.2046226218',
   "O.textContent=fmt(parseFloat(A.value))+' kg = '+fmt(parseFloat(B.value))+' lbs';")))

TOOLS.append(T('miles-to-km-converter',
 {'en':'Miles to KM Converter','zh-Hant':'英里公里換算','fr':'Convertisseur miles en km','de':'Meilen in km Umrechner','es':'Convertidor de millas a km','pt':'Conversor de milhas para km','it':'Convertitore miglia in km','nl':'Mijl naar km omrekenen','ja':'マイルからkmへの変換','ko':'마일에서 km로 변환','zh-Hans':'英里公里换算','ar':'تحويل ميل إلى كم','hi':'मील से किमी कनवर्टर','ru':'Конвертер миль в км','id':'Konverter mil ke km','tr':'Mil km çevirici'},
 'Miles to KM Converter — Miles to Kilometers & Speed | Toolingua','英里公里換算 — miles 轉 km 與速度 | Toolingua',
 'Convert miles to kilometers and mph to km/h instantly.','英里與公里、mph 與 km/h 雙向即時換算。',
 'Free miles to km converter: 60 miles = 96.56 km, 60 mph = 96.56 km/h. Convert distance and speed both ways.',
 '免費英里公里換算：60 英里 = 96.56 公里，60 mph = 96.56 km/h。距離與速度雙向換算。',
 'km = miles × 1.60934','60 miles = 96.56 km',
 '<h2>How to convert miles to kilometers</h2><p>One mile is exactly 1.609344 kilometers, so multiply miles by 1.60934: 60 miles ≈ 96.56 km. The same factor converts speed: 60 mph ≈ 96.56 km/h, and a 100 km/h highway limit is about 62 mph. A marathon of 26.2 miles is 42.16 km.</p><h3>Quick estimate</h3><p>Multiply miles by 1.6 for a close mental estimate, or use the Fibonacci trick: 5 miles ≈ 8 km, 8 miles ≈ 13 km.</p>',
 '<h2>英里如何換算公里</h2><p>1 英里精確等於 1.609344 公里，英里乘以 1.60934 就是公里：60 英里 ≈ 96.56 公里。速度同理：60 mph ≈ 96.56 km/h，高速公路限速 100 km/h 約 62 mph。馬拉松 26.2 英里等於 42.16 公里。</p><h3>快速估算</h3><p>心算可乘以 1.6，或用費波那契口訣：5 英里約 8 公里、8 英里約 13 公里。</p>',
 conv_body('mi','Miles',60,'km','Kilometers (km)',96.56),
 conv_js('mi','km','v*1.609344','v/1.609344',
   "O.textContent=fmt(parseFloat(A.value))+' miles = '+fmt(parseFloat(B.value))+' km · '+fmt(parseFloat(A.value))+' mph = '+fmt(parseFloat(B.value))+' km/h';")))

TOOLS.append(T('liters-to-gallons-converter',
 {'en':'Liters to Gallons Converter','zh-Hant':'公升加侖換算','fr':'Convertisseur litres en gallons','de':'Liter in Gallonen Umrechner','es':'Convertidor de litros a galones','pt':'Conversor de litros para galões','it':'Convertitore litri in galloni','nl':'Liter naar gallon omrekenen','ja':'リットルからガロンへの変換','ko':'리터에서 갤런으로 변환','zh-Hans':'升加仑换算','ar':'تحويل لتر إلى جالون','hi':'लीटर से गैलन कनवर्टर','ru':'Конвертер литров в галлоны','id':'Konverter liter ke galon','tr':'Litre galon çevirici'},
 'Liters to Gallons Converter — US & Imperial Gallons | Toolingua','公升加侖換算 — 美制與英制加侖 | Toolingua',
 'Convert liters to US gallons and imperial gallons instantly.','公升換算美制與英制加侖，即時雙向。',
 'Free liters to gallons converter: 10 liters = 2.64 US gallons = 2.20 imperial gallons. Convert both ways instantly.',
 '免費公升加侖換算：10 公升 = 2.64 美制加侖 = 2.20 英制加侖。雙向即時換算。',
 'US gallons = liters ÷ 3.78541','10 L = 2.64 US gal',
 '<h2>US gallon vs imperial gallon</h2><p>They are not the same: one US gallon is 3.78541 liters, while one imperial (UK) gallon is 4.54609 liters — about 20% bigger. So 10 liters is 2.64 US gallons but only 2.20 imperial gallons. Fuel economy figures in mpg also differ depending on which gallon is meant.</p><h3>How to convert</h3><p>Divide liters by 3.78541 for US gallons, or by 4.54609 for imperial gallons. Multiply gallons by the same factor to get liters back.</p>',
 '<h2>美制加侖與英制加侖不同</h2><p>兩者不一樣：1 美制加侖 = 3.78541 公升，1 英制（英國）加侖 = 4.54609 公升，大約 20%。所以 10 公升等於 2.64 美制加侖，卻只有 2.20 英制加侖。mpg 油耗數字也要看用哪一種加侖。</p><h3>換算方式</h3><p>公升除以 3.78541 得美制加侖，除以 4.54609 得英制加侖；加侖乘回同一數字就是公升。</p>',
 conv_body('lit','Liters (L)',10,'gal','US gallons',2.64),
 conv_js('lit','gal','v/3.785411784','v*3.785411784',
   "const l=parseFloat(A.value);O.textContent=fmt(l)+' L = '+fmt(parseFloat(B.value))+' US gal = '+fmt(l/4.54609)+' imperial gal';")))

TOOLS.append(T('celsius-to-fahrenheit-converter',
 {'en':'Celsius to Fahrenheit Converter','zh-Hant':'攝氏華氏換算','fr':'Convertisseur Celsius en Fahrenheit','de':'Celsius in Fahrenheit Umrechner','es':'Convertidor de Celsius a Fahrenheit','pt':'Conversor de Celsius para Fahrenheit','it':'Convertitore Celsius in Fahrenheit','nl':'Celsius naar Fahrenheit omrekenen','ja':'摂氏から華氏への変換','ko':'섭씨에서 화씨로 변환','zh-Hans':'摄氏华氏换算','ar':'تحويل مئوي إلى فهرنهايت','hi':'सेल्सियस से फ़ारेनहाइट कनवर्टर','ru':'Конвертер Цельсия в Фаренгейт','id':'Konverter Celsius ke Fahrenheit','tr':'Santigrat Fahrenheit çevirici'},
 'Celsius to Fahrenheit Converter — °C to °F & Kelvin | Toolingua','攝氏華氏換算 — °C 轉 °F 與克耳文 | Toolingua',
 'Convert Celsius to Fahrenheit and Kelvin instantly, both directions.','攝氏、華氏與克耳文即時雙向換算。',
 'Free Celsius to Fahrenheit converter: 0°C = 32°F, 100°C = 212°F, 37°C = 98.6°F. Includes Kelvin.',
 '免費攝氏華氏換算：0°C = 32°F、100°C = 212°F、37°C = 98.6°F，附克耳文。',
 '°F = °C × 9/5 + 32','0°C = 32°F · 37°C = 98.6°F',
 '<h2>The Celsius to Fahrenheit formula</h2><p>Multiply Celsius by 9/5 and add 32: 0°C = 32°F (water freezes), 100°C = 212°F (water boils), and body temperature 37°C = 98.6°F. A comfortable room at 22°C is about 72°F. To go back, subtract 32 and multiply by 5/9. Kelvin is simply Celsius + 273.15.</p><h3>Quick estimate</h3><p>Double the Celsius value and add 30 for a rough Fahrenheit figure: 20°C ≈ 70°F (exact: 68°F).</p>',
 '<h2>攝氏換華氏公式</h2><p>攝氏乘以 9/5 再加 32：0°C = 32°F（結冰）、100°C = 212°F（沸騰）、體溫 37°C = 98.6°F。舒適室溫 22°C 約 72°F。反過來先減 32 再乘以 5/9。克耳文就是攝氏加 273.15。</p><h3>快速估算</h3><p>攝氏乘 2 加 30 可粗估華氏：20°C 約 70°F（精確值 68°F）。</p>',
 conv_body('cel','Celsius (°C)',37,'fah','Fahrenheit (°F)',98.6),
 conv_js('cel','fah','v*9/5+32','(v-32)*5/9',
   "const c=parseFloat(A.value);O.textContent=fmt(c)+' °C = '+fmt(parseFloat(B.value))+' °F = '+fmt(c+273.15)+' K';")))

def fld(key, id_, val, typ='number', extra=''):
    return (f'<label class="f"><span data-i18n="{key}"></span>'
            f'<input type="{typ}" id="{id_}" value="{val}" step="any" {extra}></label>')

TOOLS.append(T('tip-calculator',
 {'en':'Tip Calculator','zh-Hant':'小費計算機','fr':'Calculateur de pourboire','de':'Trinkgeldrechner','es':'Calculadora de propinas','pt':'Calculadora de gorjeta','it':'Calcolatore di mancia','nl':'Fooicalculator','ja':'チップ計算機','ko':'팁 계산기','zh-Hans':'小费计算器','ar':'حاسبة الإكرامية','hi':'टिप कैलकुलेटर','ru':'Калькулятор чаевых','id':'Kalkulator tip','tr':'Bahşiş hesaplayıcı'},
 'Tip Calculator — Split the Bill with Tip | Toolingua','小費計算機 — 含小費分帳 | Toolingua',
 'Work out the tip, total and amount per person.','算出小費、總額與每人應付金額。',
 'Free tip calculator: a $80 bill with 15% tip split by 4 people is $23 each. Adjust tip percent and people instantly.',
 '免費小費計算機：80 元帳單加 15% 小費、4 人分攤，每人 23 元。即時調整小費比例與人數。',
 'tip = bill × tip% ÷ 100','80 + 15% tip ÷ 4 people = 23 each',
 '<h2>How much tip to leave</h2><p>In the United States, 15–20% is standard for table service, 20–25% for great service, and around 10% for takeout or buffets. Many other countries include service in the price, so a small rounding-up is enough. This calculator splits the total evenly: tip = bill × percent, then divide bill + tip by the number of people.</p><h3>Quick mental math</h3><p>Move the decimal point for 10%, then add half of that for 15%, or double it for 20%.</p>',
 '<h2>小費給多少合適</h2><p>美國餐廳桌邊服務通常給 15–20%，服務很好給 20–25%，外帶或自助餐約 10%。許多國家價格已含服務費，湊整即可。本計算機平均分攤：小費＝帳單×比例，再把帳單加小費除以人數。</p><h3>心算小技巧</h3><p>小數點左移一位是 10%，再加一半是 15%，乘以 2 是 20%。</p>',
 '<section class="calc"><div class="grid">'
 + fld('bill','tipBill',80) + fld('tipPct','tipPct',15) + fld('people','tipPeople',4)
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*100)/100):'—';}"
 "function render(){const b=parseFloat(tipBill.value),p=parseFloat(tipPct.value),n=Math.max(1,parseFloat(tipPeople.value)||1);"
 "const tip=b*p/100,total=b+tip;O.textContent='Tip '+fmt(tip)+' · Total '+fmt(total)+' · '+fmt(total/n)+' / person';}"
 "['tipBill','tipPct','tipPeople'].forEach(id=>document.getElementById(id).addEventListener('input',render));"
 "window.__onLang=render;render();"))

TOOLS.append(T('discount-calculator',
 {'en':'Discount Calculator','zh-Hant':'折扣計算機','fr':'Calculateur de remise','de':'Rabattrechner','es':'Calculadora de descuentos','pt':'Calculadora de desconto','it':'Calcolatore di sconto','nl':'Kortingscalculator','ja':'割引計算機','ko':'할인 계산기','zh-Hans':'折扣计算器','ar':'حاسبة الخصم','hi':'छूट कैलकुलेटर','ru':'Калькулятор скидки','id':'Kalkulator diskon','tr':'İndirim hesaplayıcı'},
 'Discount Calculator — Sale Price with Tax | Toolingua','折扣計算機 — 含稅特價 | Toolingua',
 'Final price after discount and tax, plus how much you save.','折扣加稅後的最終價格與省下金額。',
 'Free discount calculator: 25% off 120 with 8% tax = 97.2. See the sale price, tax and savings instantly.',
 '免費折扣計算機：120 元打 75 折再加 8% 稅 = 97.2。即時看特價、稅額與省下多少。',
 'final = price × (1 − discount%) × (1 + tax%)','120 − 25% + 8% tax = 97.2',
 '<h2>Discount then tax, in that order</h2><p>Stores usually apply the discount first and charge tax on the reduced price: 120 with 25% off becomes 90, then 8% tax brings it to 97.2. You save 30 on the item itself. Watch out for stacked discounts: 50% off plus an extra 20% off is 60% off in total, not 70%, because the second discount applies to the already reduced price.</p><h3>Percent off vs percent of</h3><p>“25% off” means you pay 75% of the price. In Taiwan, 打75折 means paying 75%, the same as 25% off.</p>',
 '<h2>先折扣、後加稅</h2><p>商店通常先打折、再對折後價課稅：120 元打 75 折變 90 元，再加 8% 稅是 97.2 元，商品本身省下 30 元。注意折上折：5 折再 8 折等於總共 4 折（省 60%），不是省 70%，因為第二個折扣是對已降價的金額計算。</p><h3>「幾折」的說法</h3><p>台灣說「打 75 折」是付原價的 75%，等於英文的 25% off。</p>',
 '<section class="calc"><div class="grid">'
 + fld('price','dcPrice',120) + fld('offPct','dcOff',25) + fld('taxPct','dcTax',8)
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*100)/100):'—';}"
 "function render(){const p=parseFloat(dcPrice.value),off=parseFloat(dcOff.value),tax=parseFloat(dcTax.value)||0;"
 "const sale=p*(1-off/100),final=sale*(1+tax/100);"
 "O.textContent=fmt(p)+' − '+fmt(off)+'% = '+fmt(sale)+' · +'+fmt(tax)+'% tax = '+fmt(final)+' (save '+fmt(p-sale)+')';}"
 "['dcPrice','dcOff','dcTax'].forEach(id=>document.getElementById(id).addEventListener('input',render));"
 "window.__onLang=render;render();"))

TOOLS.append(T('date-difference-calculator',
 {'en':'Date Difference Calculator','zh-Hant':'日期差計算機','fr':'Calculateur de différence de dates','de':'Datumsdifferenz-Rechner','es':'Calculadora de diferencia de fechas','pt':'Calculadora de diferença de datas','it':'Calcolatore differenza date','nl':'Datumverschil calculator','ja':'日付差計算機','ko':'날짜 차이 계산기','zh-Hans':'日期差计算器','ar':'حاسبة الفرق بين تاريخين','hi':'तिथि अंतर कैलकुलेटर','ru':'Калькулятор разницы дат','id':'Kalkulator selisih tanggal','tr':'Tarih farkı hesaplayıcı'},
 'Date Difference Calculator — Days Between Dates | Toolingua','日期差計算機 — 兩日期相差天數 | Toolingua',
 'How many days, weeks and years between two dates.','計算兩日期相差幾天、幾週、幾年。',
 'Free date difference calculator: count days between two dates, with weeks and an approximate years-months breakdown.',
 '免費日期差計算機：算出兩日期相差天數、週數與約略年月。',
 'days = end date − start date','2026-01-01 → 2026-12-31 = 364 days',
 '<h2>Counting days between dates</h2><p>This calculator subtracts the start date from the end date, so the result is the number of midnights between them: January 1 to January 2 is 1 day. If you need an inclusive count (both the first and last day, as hotels and rentals sometimes quote), add 1. Leap years are handled automatically, including February 29.</p><h3>Common uses</h3><p>Visa stays (90-day limits), notice periods, project deadlines, age in days, and countdowns to an event.</p>',
 '<h2>日期相差天數怎麼算</h2><p>本計算機用結束日期減開始日期，結果是兩者之間隔了幾個午夜：1 月 1 日到 1 月 2 日是 1 天。若需要含頭含尾的算法（飯店、租車有時這樣報），再加 1 天。閏年與 2 月 29 日會自動處理。</p><h3>常見用途</h3><p>簽證停留天數（90 天上限）、離職預告期、專案期限、出生至今幾天、活動倒數。</p>',
 '<section class="calc"><div class="grid">'
 + fld('startDate','ddStart','2026-01-01','date') + fld('endDate','ddEnd','2026-12-31','date')
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');"
 "function render(){const a=new Date(ddStart.value+'T00:00:00'),b=new Date(ddEnd.value+'T00:00:00');"
 "if(isNaN(a)||isNaN(b)){O.textContent='—';return;}"
 "const days=Math.round((b-a)/86400000);const abs=Math.abs(days);"
 "O.textContent=days+' days = '+Math.floor(abs/7)+' weeks '+(abs%7)+' days ≈ '+(abs/365.25).toFixed(2)+' years';}"
 "['ddStart','ddEnd'].forEach(id=>document.getElementById(id).addEventListener('input',render));"
 "window.__onLang=render;render();"))

TOOLS.append(T('time-duration-converter',
 {'en':'Time Duration Converter','zh-Hant':'時間長度換算','fr':'Convertisseur de durée','de':'Zeitdauer-Umrechner','es':'Convertidor de duración','pt':'Conversor de duração','it':'Convertitore di durata','nl':'Tijdsduur omrekenen','ja':'時間の長さ変換','ko':'시간 길이 변환','zh-Hans':'时间长度换算','ar':'محول المدة الزمنية','hi':'समय अवधि कनवर्टर','ru':'Конвертер длительности времени','id':'Konverter durasi waktu','tr':'Süre çevirici'},
 'Time Duration Converter — Hours, Minutes, Seconds | Toolingua','時間長度換算 — 時分秒互換 | Toolingua',
 'Convert hours, minutes and seconds into total time and h:mm:ss.','時、分、秒換算總長度與 h:mm:ss 格式。',
 'Free time duration converter: 1 hour 30 minutes = 90 minutes = 5400 seconds. Convert h:mm:ss both ways.',
 '免費時間長度換算：1 小時 30 分鐘 = 90 分鐘 = 5400 秒。時分秒雙向換算。',
 'total seconds = h×3600 + m×60 + s','1:30:00 = 90 min = 5400 s',
 '<h2>Converting time durations</h2><p>One hour is 60 minutes or 3,600 seconds. So 1 hour 30 minutes is 90 minutes, 5,400 seconds, or 1.5 hours in decimal form — the form payroll and billing systems usually want. Decimal hours trip people up: 1.5 hours is 1 hour 30 minutes, but 1.30 hours is only 1 hour 18 minutes.</p><h3>Common uses</h3><p>Work hours and overtime, video lengths, cooking times, and converting meeting lengths to billable decimal hours.</p>',
 '<h2>時間長度換算</h2><p>1 小時 = 60 分鐘 = 3,600 秒。所以 1 小時 30 分鐘等於 90 分鐘、5,400 秒，或十進位的 1.5 小時——薪資與計費系統通常用十進位。注意陷阱：1.5 小時是 1 小時 30 分，但 1.30 小時只有 1 小時 18 分。</p><h3>常見用途</h3><p>工時與加班、影片長度、烹飪時間、把會議長度換成可計費的十進位小時。</p>',
 '<section class="calc"><div class="grid">'
 + fld('hours','tdH',1) + fld('minutes','tdM',30) + fld('seconds','tdS',0)
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*100)/100):'—';}"
 "function render(){const h=parseFloat(tdH.value)||0,m=parseFloat(tdM.value)||0,s=parseFloat(tdS.value)||0;"
 "const total=h*3600+m*60+s;const H=Math.floor(total/3600),M=Math.floor(total%3600/60),S=Math.round(total%60);"
 "O.textContent=H+':'+String(M).padStart(2,'0')+':'+String(S).padStart(2,'0')+' = '+fmt(total/60)+' min = '+fmt(total)+' s = '+fmt(total/3600)+' h';}"
 "['tdH','tdM','tdS'].forEach(id=>document.getElementById(id).addEventListener('input',render));"
 "window.__onLang=render;render();"))

TOOLS.append(T('calorie-calculator',
 {'en':'Calorie Calculator (BMR & TDEE)','zh-Hant':'熱量需求計算機','fr':'Calculateur de calories (BMR et TDEE)','de':'Kalorienrechner (BMR & TDEE)','es':'Calculadora de calorías (BMR y TDEE)','pt':'Calculadora de calorias (TMB e TDEE)','it':'Calcolatore calorie (BMR e TDEE)','nl':'Caloriecalculator (BMR & TDEE)','ja':'カロリー計算機（BMR・TDEE）','ko':'칼로리 계산기(BMR·TDEE)','zh-Hans':'热量需求计算器','ar':'حاسبة السعرات (BMR وTDEE)','hi':'कैलोरी कैलकुलेटर (BMR और TDEE)','ru':'Калькулятор калорий (BMR и TDEE)','id':'Kalkulator kalori (BMR & TDEE)','tr':'Kalori hesaplayıcı (BMR ve TDEE)'},
 'Calorie Calculator — BMR & TDEE Daily Needs | Toolingua','熱量需求計算機 — BMR 與 TDEE | Toolingua',
 'Daily calorie needs from the Mifflin-St Jeor equation.','用 Mifflin-St Jeor 公式算每日熱量需求。',
 'Free calorie calculator: BMR and TDEE by age, sex, height, weight and activity, plus lose/gain targets.',
 '免費熱量需求計算機：依年齡、性別、身高、體重與活動量算 BMR、TDEE 與增減重目標。',
 'BMR (men) = 10×kg + 6.25×cm − 5×age + 5','TDEE = BMR × activity factor',
 '<h2>BMR and TDEE explained</h2><p>Your basal metabolic rate (BMR) is what your body burns at complete rest. This calculator uses the Mifflin-St Jeor equation, currently the most accurate simple formula. Multiply BMR by an activity factor (1.2 sedentary up to 1.9 for athletes) to get total daily energy expenditure (TDEE) — roughly the calories that maintain your weight.</p><h3>Losing or gaining</h3><p>A deficit of about 500 kcal/day loses roughly 0.5 kg per week; a surplus of 300–500 kcal/day supports gradual muscle gain. These are estimates — track your weight for 2–3 weeks and adjust.</p>',
 '<h2>BMR 與 TDEE 說明</h2><p>基礎代謝率（BMR）是身體完全休息時消耗的熱量。本計算機使用 Mifflin-St Jeor 公式，是目前最準確的簡易公式。BMR 乘以活動係數（久坐 1.2 到運動員 1.9）得到每日總消耗（TDEE），約等於維持體重所需的熱量。</p><h3>減重與增重</h3><p>每天少吃約 500 大卡，一週約減 0.5 公斤；每天多吃 300–500 大卡有助緩慢增肌。這些都是估算，建議記錄體重 2–3 週再微調。</p>',
 '<section class="calc"><div class="grid">'
 + '<label class="f"><span data-i18n="sex"></span><select id="calSex"><option value="m" data-i18n="male"></option><option value="f" data-i18n="female"></option></select></label>'
 + fld('age','calAge',30) + fld('weightKg','calKg',70) + fld('heightCm','calCm',170)
 + '<label class="f"><span data-i18n="activity"></span><select id="calAct">'
 + '<option value="1.2" data-i18n="act1"></option><option value="1.375" data-i18n="act2"></option>'
 + '<option value="1.55" selected data-i18n="act3"></option><option value="1.725" data-i18n="act4"></option>'
 + '<option value="1.9" data-i18n="act5"></option></select></label>'
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');"
 "function render(){const kg=parseFloat(calKg.value),cm=parseFloat(calCm.value),age=parseFloat(calAge.value);"
 "let bmr=10*kg+6.25*cm-5*age+(calSex.value==='m'?5:-161);const tdee=bmr*parseFloat(calAct.value);"
 "O.textContent='BMR '+Math.round(bmr)+' kcal · TDEE '+Math.round(tdee)+' kcal · −500 → '+Math.round(tdee-500)+' · +300 → '+Math.round(tdee+300);}"
 "['calSex','calAge','calKg','calCm','calAct'].forEach(id=>document.getElementById(id).addEventListener('input',render));"
 "window.__onLang=render;render();"))

TOOLS.append(T('fuel-cost-calculator',
 {'en':'Fuel Cost Calculator','zh-Hant':'油耗油錢計算機','fr':'Calculateur de coût de carburant','de':'Spritkostenrechner','es':'Calculadora de coste de combustible','pt':'Calculadora de custo de combustível','it':'Calcolatore costo carburante','nl':'Brandstofkosten calculator','ja':'燃料費計算機','ko':'연료비 계산기','zh-Hans':'油耗油钱计算器','ar':'حاسبة تكلفة الوقود','hi':'ईंधन लागत कैलकुलेटर','ru':'Калькулятор расхода топлива','id':'Kalkulator biaya bahan bakar','tr':'Yakıt maliyeti hesaplayıcı'},
 'Fuel Cost Calculator — Trip Fuel & Cost | Toolingua','油耗油錢計算機 — 行程油量與油錢 | Toolingua',
 'Liters needed and fuel cost for any trip distance.','算出行程需要的油量與油錢。',
 'Free fuel cost calculator: 500 km at 7 L/100 km and 1.8 per liter uses 35 liters and costs 63.',
 '免費油耗油錢計算機：500 公里、油耗 7 公升/100 公里、油價每公升 30 元，需油 35 公升、油錢 1050 元。',
 'liters = distance × consumption ÷ 100','500 km × 7 L/100 km = 35 L',
 '<h2>How trip fuel cost is calculated</h2><p>Liters needed = distance in km × consumption in L/100 km ÷ 100. A 500 km trip at 7 L/100 km uses 35 liters; at 1.8 per liter that costs 63. Real consumption rises with speed, air conditioning, load and stop-and-go traffic, so add 10–15% as a safety margin on long trips.</p><h3>Comparing cars</h3><p>Every 1 L/100 km saved over 15,000 km a year saves 150 liters — often more than the price difference between trim levels.</p>',
 '<h2>行程油錢怎麼算</h2><p>需要的油量＝距離（公里）× 油耗（公升/100 公里）÷ 100。500 公里、油耗 7 公升/100 公里需油 35 公升；油價每公升 30 元，油錢 1050 元。實際油耗會因車速、冷氣、載重與走走停停上升，長途建議多抓 10–15%。</p><h3>比較車款</h3><p>每年開 15,000 公里，油耗每省 1 公升/100 公里，一年省 150 公升油，常比車型差價還可觀。</p>',
 '<section class="calc"><div class="grid">'
 + fld('distanceKm','fcDist',500) + fld('consumption','fcCons',7) + fld('fuelPrice','fcPrice',1.8)
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*100)/100):'—';}"
 "function render(){const d=parseFloat(fcDist.value),c=parseFloat(fcCons.value),p=parseFloat(fcPrice.value);"
 "const liters=d*c/100;O.textContent=fmt(liters)+' L · cost '+fmt(liters*p)+' · '+fmt(liters*p/Math.max(d,1)*100)+' / 100 km';}"
 "['fcDist','fcCons','fcPrice'].forEach(id=>document.getElementById(id).addEventListener('input',render));"
 "window.__onLang=render;render();"))

TOOLS.append(T('electricity-cost-calculator',
 {'en':'Electricity Cost Calculator','zh-Hant':'電費計算機','fr':'Calculateur de coût d’électricité','de':'Stromkostenrechner','es':'Calculadora de coste de electricidad','pt':'Calculadora de custo de eletricidade','it':'Calcolatore costo elettricità','nl':'Elektriciteitskosten calculator','ja':'電気代計算機','ko':'전기 요금 계산기','zh-Hans':'电费计算器','ar':'حاسبة تكلفة الكهرباء','hi':'बिजली लागत कैलकुलेटर','ru':'Калькулятор стоимости электричества','id':'Kalkulator biaya listrik','tr':'Elektrik maliyeti hesaplayıcı'},
 'Electricity Cost Calculator — kWh Cost per Day & Month | Toolingua','電費計算機 — 每日每月用電成本 | Toolingua',
 'How much an appliance costs to run per day, month and year.','算出電器每天、每月、每年的電費。',
 'Free electricity cost calculator: a 1000 W heater for 5 hours a day at 0.3/kWh costs 1.5 per day, about 45 per month.',
 '免費電費計算機：1000 瓦電暖器每天用 5 小時、每度 3 元，每天 15 元、每月約 450 元。',
 'kWh = watts × hours ÷ 1000','1000 W × 5 h = 5 kWh',
 '<h2>How appliance electricity cost works</h2><p>Energy in kilowatt-hours = watts × hours ÷ 1000. A 1,000 W heater running 5 hours uses 5 kWh; at 0.30 per kWh that is 1.50 per day, about 45 per month. Heating and cooling dominate most bills: a 2,000 W air conditioner for 8 hours uses 16 kWh, while an LED bulb at 9 W for 5 hours uses only 0.045 kWh.</p><h3>Finding the watts</h3><p>Check the label on the appliance or its power adapter. For fridges and air conditioners the rated watts are the maximum; average use is lower because the compressor cycles on and off.</p>',
 '<h2>電器電費怎麼算</h2><p>用電度數（kWh）＝瓦特 × 小時 ÷ 1000。1000 瓦電暖器開 5 小時用 5 度電；每度 3 元就是每天 15 元、每月約 450 元。冷暖氣通常占電費大宗：2000 瓦冷氣開 8 小時用 16 度，而 9 瓦 LED 燈開 5 小時只用 0.045 度。</p><h3>瓦特數哪裡看</h3><p>看電器或變壓器上的標籤。冰箱與冷氣標示的是最大功率，壓縮機會啟停，平均用電較低。</p>',
 '<section class="calc"><div class="grid">'
 + fld('watts','elW',1000) + fld('hoursDay','elH',5) + fld('daysUse','elD',30) + fld('kwhPrice','elP',0.3)
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*100)/100):'—';}"
 "function render(){const w=parseFloat(elW.value),h=parseFloat(elH.value),d=parseFloat(elD.value),p=parseFloat(elP.value);"
 "const kwhDay=w*h/1000;O.textContent=fmt(kwhDay)+' kWh/day · '+fmt(kwhDay*p)+' /day · '+fmt(kwhDay*d)+' kWh = '+fmt(kwhDay*d*p)+' for '+fmt(d)+' days · '+fmt(kwhDay*365*p)+' /year';}"
 "['elW','elH','elD','elP'].forEach(id=>document.getElementById(id).addEventListener('input',render));"
 "window.__onLang=render;render();"))

# localized unit labels for the converter bodies (English label -> per-lang)
UNIT = {
 'Centimeters (cm)':{'zh-Hant':'公分 (cm)','fr':'Centimètres (cm)','de':'Zentimeter (cm)','es':'Centímetros (cm)','pt':'Centímetros (cm)','it':'Centimetri (cm)','nl':'Centimeter (cm)','ja':'センチメートル (cm)','ko':'센티미터(cm)','zh-Hans':'厘米 (cm)','ar':'سنتيمتر (سم)','hi':'सेंटीमीटर (सेमी)','ru':'Сантиметры (см)','id':'Sentimeter (cm)','tr':'Santimetre (cm)'},
 'Inches (in)':{'zh-Hant':'英吋 (in)','fr':'Pouces (in)','de':'Zoll (in)','es':'Pulgadas (in)','pt':'Polegadas (in)','it':'Pollici (in)','nl':'Inch (in)','ja':'インチ (in)','ko':'인치(in)','zh-Hans':'英寸 (in)','ar':'بوصة (in)','hi':'इंच (in)','ru':'Дюймы (in)','id':'Inci (in)','tr':'İnç (in)'},
 'Kilograms (kg)':{'zh-Hant':'公斤 (kg)','fr':'Kilogrammes (kg)','de':'Kilogramm (kg)','es':'Kilogramos (kg)','pt':'Quilogramas (kg)','it':'Chilogrammi (kg)','nl':'Kilogram (kg)','ja':'キログラム (kg)','ko':'킬로그램(kg)','zh-Hans':'公斤 (kg)','ar':'كيلوجرام (كجم)','hi':'किलोग्राम (किग्रा)','ru':'Килограммы (кг)','id':'Kilogram (kg)','tr':'Kilogram (kg)'},
 'Pounds (lbs)':{'zh-Hant':'磅 (lbs)','fr':'Livres (lbs)','de':'Pfund (lbs)','es':'Libras (lbs)','pt':'Libras (lbs)','it':'Libbre (lbs)','nl':'Pond (lbs)','ja':'ポンド (lbs)','ko':'파운드(lbs)','zh-Hans':'磅 (lbs)','ar':'رطل (lbs)','hi':'पाउंड (lbs)','ru':'Фунты (lbs)','id':'Pon (lbs)','tr':'Libre (lbs)'},
 'Miles':{'zh-Hant':'英里','fr':'Miles','de':'Meilen','es':'Millas','pt':'Milhas','it':'Miglia','nl':'Mijl','ja':'マイル','ko':'마일','zh-Hans':'英里','ar':'ميل','hi':'मील','ru':'Мили','id':'Mil','tr':'Mil'},
 'Kilometers (km)':{'zh-Hant':'公里 (km)','fr':'Kilomètres (km)','de':'Kilometer (km)','es':'Kilómetros (km)','pt':'Quilômetros (km)','it':'Chilometri (km)','nl':'Kilometer (km)','ja':'キロメートル (km)','ko':'킬로미터(km)','zh-Hans':'公里 (km)','ar':'كيلومتر (كم)','hi':'किलोमीटर (किमी)','ru':'Километры (км)','id':'Kilometer (km)','tr':'Kilometre (km)'},
 'Liters (L)':{'zh-Hant':'公升 (L)','fr':'Litres (L)','de':'Liter (L)','es':'Litros (L)','pt':'Litros (L)','it':'Litri (L)','nl':'Liter (L)','ja':'リットル (L)','ko':'리터(L)','zh-Hans':'升 (L)','ar':'لتر (L)','hi':'लीटर (L)','ru':'Литры (л)','id':'Liter (L)','tr':'Litre (L)'},
 'US gallons':{'zh-Hant':'美制加侖','fr':'Gallons US','de':'US-Gallonen','es':'Galones US','pt':'Galões US','it':'Galloni US','nl':'US gallon','ja':'米ガロン','ko':'미국 갤런','zh-Hans':'美制加仑','ar':'جالون أمريكي','hi':'अमेरिकी गैलन','ru':'Американские галлоны','id':'Galon AS','tr':'ABD galonu'},
 'Celsius (°C)':{'zh-Hant':'攝氏 (°C)','fr':'Celsius (°C)','de':'Celsius (°C)','es':'Celsius (°C)','pt':'Celsius (°C)','it':'Celsius (°C)','nl':'Celsius (°C)','ja':'摂氏 (°C)','ko':'섭씨(°C)','zh-Hans':'摄氏 (°C)','ar':'مئوي (°C)','hi':'सेल्सियस (°C)','ru':'Цельсий (°C)','id':'Celsius (°C)','tr':'Santigrat (°C)'},
 'Fahrenheit (°F)':{'zh-Hant':'華氏 (°F)','fr':'Fahrenheit (°F)','de':'Fahrenheit (°F)','es':'Fahrenheit (°F)','pt':'Fahrenheit (°F)','it':'Fahrenheit (°F)','nl':'Fahrenheit (°F)','ja':'華氏 (°F)','ko':'화씨(°F)','zh-Hans':'华氏 (°F)','ar':'فهرنهايت (°F)','hi':'फ़ारेनहाइट (°F)','ru':'Фаренгейт (°F)','id':'Fahrenheit (°F)','tr':'Fahrenheit (°F)'},
}

src = json.load(open(ROOT + '/i18n/source.json'))
TRANS = {}
for code, _ in LANGS:
    if code != 'en':
        TRANS[code] = json.load(open(f'{ROOT}/i18n/{code}.json'))
OLD_SLUGS = sorted(src['tools'].keys())
NEW_SLUGS = [t['slug'] for t in TOOLS]
ALL_SLUGS = sorted(OLD_SLUGS + NEW_SLUGS)

def tool_name(code, slug):
    for t in TOOLS:
        if t['slug'] == slug:
            return t['names'].get(code, t['names']['en'])
    if code == 'en':
        return src['tools'][slug]['h1']
    return TRANS[code]['tools'][slug]['h1']

def url_for(code, slug=None):
    path = dict(LANGS)[code]
    if slug:
        return f"https://toolingua.com/{path + '/' if path else ''}{slug}/"
    return f"https://toolingua.com/{path + '/' if path else ''}"

def hreflangs(slug):
    out = [f'<link rel="alternate" hreflang="{c}" href="{url_for(c, slug)}" />' for c, _ in LANGS]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{url_for("en", slug)}" />')
    return '\n'.join(out)

CSS = re.search(r'<style>(.*?)</style>',
                open(BASE + '/percentage-calculator/index.html').read(), re.S).group(1)
NAV_TMPL = open(BASE + '/percentage-calculator/index.html').read()
NAV_JS = re.search(r'<script>\(function\(\)\{var CODE=.*?</script>', NAV_TMPL, re.S).group(0)
CORE_JS = re.search(r'(const LANGS=.*?speechSynthesis\.speak\(u\);return true;\})', NAV_TMPL, re.S).group(1)
CORE_JS = re.sub(r'const I18N=\{.*?\};\n', '', CORE_JS, count=1, flags=re.S)  # drop source page's I18N; ours is injected above
assert 'What is X% of Y' not in CORE_JS

def meta_for(t, code):
    h1 = t['names'].get(code, t['names']['en'])
    if code == 'en':
        return t['title_en'], t['meta_en'], h1, t['sub_en'], t['seo_en']
    if code == 'zh-Hant':
        return t['title_zh'], t['meta_zh'], h1, t['sub_zh'], t['seo_zh']
    title = f"{h1} | Toolingua"
    sub = SUB_TMPL[code].format(h1=h1)
    meta = META_TMPL[code].format(h1=h1, ex=t['example'])
    seo = (f"<h2>{html.escape(GEN[code][2])}</h2><p>{html.escape(t['formula'])}. "
           f"{html.escape(t['example'])}.</p><p>{html.escape(GEN[code][3])}</p>")
    return title, meta, h1, sub, seo

def build_page(t, code, path):
    slug = t['slug']
    title, meta, h1, sub, seo = meta_for(t, code)
    body = t['body']
    if code != 'en':
        for en_lab, per in UNIT.items():
            if en_lab in body and code in per:
                body = body.replace(f'<span>{en_lab}</span>', f'<span>{per[code]}</span>')
    keys = sorted(set(re.findall(r'data-i18n="(\w+)"', body)))
    i18n = {}
    for c, _ in LANGS:
        d = {'backPractice': GEN[c][0], 'moreTools': GEN[c][1]}
        for k in keys:
            d[k] = lab(k, c)
        i18n[c] = d
    nav = ''.join(f'<a href="../{s}/">{html.escape(tool_name(code, s))}</a>'
                  for s in ALL_SLUGS if s != slug)
    up = '../../' if path else '../'
    ld = json.dumps({"@context": "https://schema.org", "@type": "WebApplication",
                     "name": title.split(' | ')[0], "applicationCategory": "UtilitiesApplication",
                     "operatingSystem": "Any",
                     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                     "inLanguage": [c for c, _ in LANGS], "url": url_for(code, slug)},
                    ensure_ascii=False)
    nav_js = NAV_JS.replace('CODE="en"', f'CODE="{code}"').replace(
        'SLUG="percentage-calculator"', f'SLUG="{slug}"')
    page = f'''<!doctype html>
<html lang="{code}" dir="{'rtl' if code == 'ar' else 'ltr'}">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="color-scheme" content="light dark" />
<link rel="icon" href="data:," />
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(meta, quote=True)}" />
<meta property="og:type" content="website" />
<meta property="og:title" content="{html.escape(title, quote=True)}" />
<meta property="og:description" content="{html.escape(meta, quote=True)}" />
<meta name="twitter:card" content="summary" />
<link rel="canonical" href="{url_for(code, slug)}" />
{hreflangs(slug)}
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style></head>
<body>
<div class="wrap">
<header>
<h1>{html.escape(h1)}</h1>
<p class="sub">{html.escape(sub)}</p>
<div class="langbar">
<select id="langSel" aria-label="Language"></select>
<a href="{up}" data-i18n="backPractice" style="color:var(--blue-deep)"></a>
</div>
</header>
{body}
<section class="calc" lang="{code}">
{seo}
</section>
<h2 style="text-align:center" data-i18n="moreTools"></h2>
<nav class="toc" aria-label="More tools">{nav}</nav>
<footer><a href="{up}">French Listening Practice</a> · <a href="{up}calculators.html">All Calculators</a> · <a href="{up}privacy.html">Privacy</a> · <a href="{up}about.html">About</a></footer>
</div>
<script>
const I18N={json.dumps(i18n, ensure_ascii=False)};
{CORE_JS}
</script>
<script>
{t['js']}
</script>
{nav_js}
</body>
</html>
'''
    out = f'{BASE}/{path}/{slug}' if path else f'{BASE}/{slug}'
    os.makedirs(out, exist_ok=True)
    open(f'{out}/index.html', 'w').write(page)

for t in TOOLS:
    for code, path in LANGS:
        build_page(t, code, path)
    print('tool', t['slug'], 'done')

# --- homepage tool list 39 -> 51 ---
idx_path = BASE + '/index.html'
idx = open(idx_path).read()
idx = idx.replace('All free tools (39)', 'All free tools (51)')
add = ' · ' + ' · '.join(
    f'<a href="./{t["slug"]}/">{html.escape(t["names"]["en"])}</a>' for t in TOOLS)
if 'cm-to-inches-converter' not in idx:
    idx = idx.replace('<a href="./loan-calculator/">Loan Calculator</a></div></details>',
                      '<a href="./loan-calculator/">Loan Calculator</a>' + add + '</div></details>')
assert 'cm-to-inches-converter' in idx
open(idx_path, 'w').write(idx)
print('homepage updated')

# --- calculators pages (root + localized): append new tool links to nav ---
for code, path in LANGS:
    p = f'{BASE}/{path}/calculators.html' if path else BASE + '/calculators.html'
    page = open(p).read()
    if 'cm-to-inches-converter' in page:
        continue
    links = ''.join(f'<a href="./{t["slug"]}/">{html.escape(tool_name(code, t["slug"]))}</a>'
                    for t in TOOLS)
    page2, n = re.subn(r'(<nav class="toc" aria-label="Calculator pages">.*?)</nav>',
                       lambda m: m.group(1) + links + '</nav>', page, count=1, flags=re.S)
    assert n == 1, p
    open(p, 'w').write(page2)
print('calculators pages updated')

# --- language home landings: add links + count 38 -> 51 ---
for code, path in LANGS:
    if not path:
        continue
    p = f'{BASE}/{path}/index.html'
    page = open(p).read()
    if 'cm-to-inches-converter' not in page:
        links = ''.join(f'<a href="./{t["slug"]}/">{html.escape(tool_name(code, t["slug"]))}</a>'
                        for t in TOOLS)
        page, n = re.subn(r'(<nav class="toc" aria-label="Tools">.*?)</nav>',
                          lambda m: m.group(1) + links + '</nav>', page, count=1, flags=re.S)
        assert n == 1, p
    page = page.replace('38 ', '51 ').replace('38種', '51種').replace('38개', '51개')
    open(p, 'w').write(page)
print('landings updated')

# --- sitemaps: append 12 urls per language, refresh index lastmod ---
total = 0
for code, path in LANGS:
    name = f'sitemap-{path or "en"}.xml'
    p = f'{BASE}/{name}'
    sm = open(p).read()
    if 'cm-to-inches-converter' not in sm:
        add = ''.join(f'  <url><loc>{url_for(code, t["slug"])}</loc><lastmod>{TODAY}</lastmod></url>\n'
                      for t in TOOLS)
        sm = sm.replace('</urlset>', add + '</urlset>')
        open(p, 'w').write(sm)
    n = sm.count('<loc>')
    total += n
    print(name, n)
smi = open(BASE + '/sitemap.xml').read()
smi = re.sub(r'<lastmod>[^<]*</lastmod>', f'<lastmod>{TODAY}</lastmod>', smi)
open(BASE + '/sitemap.xml', 'w').write(smi)
print('sitemap total urls', total)

# --- i18n json tool entries (for future build.py runs) ---
for t in TOOLS:
    title, meta, h1, sub, seo = meta_for(t, 'en')
    src['tools'][t['slug']] = dict(title=title, meta=meta, h1=h1, sub=sub, seo_html=seo)
json.dump(src, open(ROOT + '/i18n/source.json', 'w'), ensure_ascii=False, indent=1)
for code, _ in LANGS:
    if code == 'en':
        continue
    d = TRANS[code]
    for t in TOOLS:
        title, meta, h1, sub, seo = meta_for(t, code)
        d['tools'][t['slug']] = dict(title=title, meta=meta, h1=h1, sub=sub, seo_html=seo)
    json.dump(d, open(f'{ROOT}/i18n/{code}.json', 'w'), ensure_ascii=False, indent=1)
print('i18n json updated, tools now', len(src['tools']))
