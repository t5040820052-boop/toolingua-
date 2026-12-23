#!/usr/bin/env python3
# Batch 5 (2026-12-23): 15 more niche formula/converter tools x16 languages.
# Reuses add_batch4.py framework + generator section with count/guard patches.
import re
_src = open('/home/hatch/workspace/toolingua-repo/i18n/add_batch4.py').read()
exec(_src.split('TOOLS = []')[0])          # GEN, LABELS, T, conv_body, conv_js, SUB/META templates
exec(re.search(r"(def fld\(.*?\n\n)TOOLS\.append", _src, re.S).group(1))  # fld()

LABELS.update({
 'footCm':{'en':'Foot length (cm)','zh-Hant':'腳長（公分）','fr':'Longueur du pied (cm)','de':'Fußlänge (cm)','es':'Longitud del pie (cm)','pt':'Comprimento do pé (cm)','it':'Lunghezza piede (cm)','nl':'Voetlengte (cm)','ja':'足の長さ（cm）','ko':'발 길이(cm)','zh-Hans':'脚长（厘米）','ar':'طول القدم (سم)','hi':'पैर की लंबाई (सेमी)','ru':'Длина стопы (см)','id':'Panjang kaki (cm)','tr':'Ayak uzunluğu (cm)'},
 'circMm':{'en':'Inner circumference (mm)','zh-Hant':'戒指內圍（mm）','fr':'Circonférence intérieure (mm)','de':'Innenumfang (mm)','es':'Circunferencia interior (mm)','pt':'Circunferência interna (mm)','it':'Circonferenza interna (mm)','nl':'Binnenomtrek (mm)','ja':'内周（mm）','ko':'안쪽 둘레(mm)','zh-Hans':'戒指内围（mm）','ar':'المحيط الداخلي (مم)','hi':'आंतरिक परिधि (मिमी)','ru':'Внутренняя окружность (мм)','id':'Keliling dalam (mm)','tr':'İç çevre (mm)'},
 'diagIn':{'en':'Diagonal (inches)','zh-Hant':'螢幕對角線（英吋）','fr':'Diagonale (pouces)','de':'Diagonale (Zoll)','es':'Diagonal (pulgadas)','pt':'Diagonal (polegadas)','it':'Diagonale (pollici)','nl':'Diagonaal (inch)','ja':'対角線（インチ）','ko':'대각선(인치)','zh-Hans':'屏幕对角线（英寸）','ar':'القطر (بوصة)','hi':'विकर्ण (इंच)','ru':'Диагональ (дюймы)','id':'Diagonal (inci)','tr':'Köşegen (inç)'},
 'widthPx':{'en':'Width (px)','zh-Hant':'寬度（px）','fr':'Largeur (px)','de':'Breite (px)','es':'Ancho (px)','pt':'Largura (px)','it':'Larghezza (px)','nl':'Breedte (px)','ja':'幅（px）','ko':'너비(px)','zh-Hans':'宽度（px）','ar':'العرض (بكسل)','hi':'चौड़ाई (px)','ru':'Ширина (px)','id':'Lebar (px)','tr':'Genişlik (px)'},
 'heightPx':{'en':'Height (px)','zh-Hant':'高度（px）','fr':'Hauteur (px)','de':'Höhe (px)','es':'Alto (px)','pt':'Altura (px)','it':'Altezza (px)','nl':'Hoogte (px)','ja':'高さ（px）','ko':'높이(px)','zh-Hans':'高度（px）','ar':'الارتفاع (بكسل)','hi':'ऊंचाई (px)','ru':'Высота (px)','id':'Tinggi (px)','tr':'Yükseklik (px)'},
 'width':{'en':'Width','zh-Hant':'寬度','fr':'Largeur','de':'Breite','es':'Ancho','pt':'Largura','it':'Larghezza','nl':'Breedte','ja':'幅','ko':'너비','zh-Hans':'宽度','ar':'العرض','hi':'चौड़ाई','ru':'Ширина','id':'Lebar','tr':'Genişlik'},
 'height':{'en':'Height','zh-Hant':'高度','fr':'Hauteur','de':'Höhe','es':'Alto','pt':'Altura','it':'Altezza','nl':'Hoogte','ja':'高さ','ko':'높이','zh-Hans':'高度','ar':'الارتفاع','hi':'ऊंचाई','ru':'Высота','id':'Tinggi','tr':'Yükseklik'},
 'newWidth':{'en':'New width','zh-Hant':'新寬度','fr':'Nouvelle largeur','de':'Neue Breite','es':'Nuevo ancho','pt':'Nova largura','it':'Nuova larghezza','nl':'Nieuwe breedte','ja':'新しい幅','ko':'새 너비','zh-Hans':'新宽度','ar':'العرض الجديد','hi':'नई चौड़ाई','ru':'Новая ширина','id':'Lebar baru','tr':'Yeni genişlik'},
 'speedKmh':{'en':'Speed (km/h)','zh-Hant':'速度（km/h）','fr':'Vitesse (km/h)','de':'Geschwindigkeit (km/h)','es':'Velocidad (km/h)','pt':'Velocidade (km/h)','it':'Velocità (km/h)','nl':'Snelheid (km/u)','ja':'速度（km/h）','ko':'속도(km/h)','zh-Hans':'速度（km/h）','ar':'السرعة (كم/س)','hi':'गति (किमी/घंटा)','ru':'Скорость (км/ч)','id':'Kecepatan (km/jam)','tr':'Hız (km/sa)'},
 'timeH':{'en':'Time (hours)','zh-Hant':'時間（小時）','fr':'Temps (heures)','de':'Zeit (Stunden)','es':'Tiempo (horas)','pt':'Tempo (horas)','it':'Tempo (ore)','nl':'Tijd (uren)','ja':'時間（時間）','ko':'시간(시간)','zh-Hans':'时间（小时）','ar':'الوقت (ساعات)','hi':'समय (घंटे)','ru':'Время (часы)','id':'Waktu (jam)','tr':'Süre (saat)'},
 'dogYears':{'en':'Dog age (years)','zh-Hant':'狗的年齡（歲）','fr':'Âge du chien (ans)','de':'Hundealter (Jahre)','es':'Edad del perro (años)','pt':'Idade do cão (anos)','it':'Età del cane (anni)','nl':'Leeftijd hond (jaar)','ja':'犬の年齢（歳）','ko':'개의 나이(세)','zh-Hans':'狗的年龄（岁）','ar':'عمر الكلب (سنوات)','hi':'कुत्ते की आयु (वर्ष)','ru':'Возраст собаки (лет)','id':'Usia anjing (tahun)','tr':'Köpek yaşı (yıl)'},
 'lmpDate':{'en':'First day of last period','zh-Hant':'最後一次月經第一天','fr':'Premier jour des dernières règles','de':'Erster Tag der letzten Periode','es':'Primer día de la última regla','pt':'Primeiro dia da última menstruação','it':'Primo giorno dell’ultimo ciclo','nl':'Eerste dag laatste menstruatie','ja':'最終月経の初日','ko':'마지막 생리 첫날','zh-Hans':'末次月经第一天','ar':'أول يوم من آخر دورة','hi':'अंतिम माहवारी का पहला दिन','ru':'Первый день последней менструации','id':'Hari pertama haid terakhir','tr':'Son adetinin ilk günü'},
 'totalLen':{'en':'Total length','zh-Hant':'總長度','fr':'Longueur totale','de':'Gesamtlänge','es':'Longitud total','pt':'Comprimento total','it':'Lunghezza totale','nl':'Totale lengte','ja':'全長','ko':'전체 길이','zh-Hans':'总长度','ar':'الطول الكلي','hi':'कुल लंबाई','ru':'Общая длина','id':'Panjang total','tr':'Toplam uzunluk'},
 'tempC':{'en':'Temperature (°C)','zh-Hant':'溫度（°C）','fr':'Température (°C)','de':'Temperatur (°C)','es':'Temperatura (°C)','pt':'Temperatura (°C)','it':'Temperatura (°C)','nl':'Temperatuur (°C)','ja':'気温（°C）','ko':'온도(°C)','zh-Hans':'温度（°C）','ar':'الحرارة (°C)','hi':'तापमान (°C)','ru':'Температура (°C)','id':'Suhu (°C)','tr':'Sıcaklık (°C)'},
 'humidity':{'en':'Humidity (%)','zh-Hant':'濕度 (%)','fr':'Humidité (%)','de':'Luftfeuchtigkeit (%)','es':'Humedad (%)','pt':'Umidade (%)','it':'Umidità (%)','nl':'Luchtvochtigheid (%)','ja':'湿度（%）','ko':'습도(%)','zh-Hans':'湿度 (%)','ar':'الرطوبة (%)','hi':'आर्द्रता (%)','ru':'Влажность (%)','id':'Kelembapan (%)','tr':'Nem (%)'},
 'windKmh':{'en':'Wind speed (km/h)','zh-Hant':'風速（km/h）','fr':'Vitesse du vent (km/h)','de':'Windgeschwindigkeit (km/h)','es':'Velocidad del viento (km/h)','pt':'Velocidade do vento (km/h)','it':'Velocità del vento (km/h)','nl':'Windsnelheid (km/u)','ja':'風速（km/h）','ko':'풍속(km/h)','zh-Hans':'风速（km/h）','ar':'سرعة الرياح (كم/س)','hi':'हवा की गति (किमी/घंटा)','ru':'Скорость ветра (км/ч)','id':'Kecepatan angin (km/jam)','tr':'Rüzgar hızı (km/sa)'},
})

TOOLS = []
def N(en,zh,fr,de,es,pt,it,nl,ja,ko,zhs,ar,hi,ru,id_,tr):
    return {'en':en,'zh-Hant':zh,'fr':fr,'de':de,'es':es,'pt':pt,'it':it,'nl':nl,'ja':ja,'ko':ko,
            'zh-Hans':zhs,'ar':ar,'hi':hi,'ru':ru,'id':id_,'tr':tr}

TOOLS.append(T('shoe-size-converter',
 N('Shoe Size Converter','鞋碼換算','Convertisseur de pointures','Schuhgrößen-Umrechner','Convertidor de tallas de zapato','Conversor de tamanho de sapato','Convertitore taglie scarpe','Schoenmaat omrekenen','靴サイズ変換','신발 사이즈 변환','鞋码换算','محول مقاسات الأحذية','जूते के आकार का कनवर्टर','Конвертер размеров обуви','Konverter ukuran sepatu','Ayakkabı numarası çevirici'),
 'Shoe Size Converter — US, UK, EU & CM | Toolingua','鞋碼換算 — US/UK/EU/公分對照 | Toolingua',
 'Foot length in cm to US, UK and EU shoe sizes, men and women.','腳長公分換算男女 US、UK、EU 鞋碼。',
 'Free shoe size converter: 27 cm foot ≈ US 9.6 men / EU 42.8. Convert foot length to US, UK, EU sizes.',
 '免費鞋碼換算：腳長 27 公分約男 US 9.6 / EU 42.8。腳長換 US、UK、EU 鞋碼。',
 'EU ≈ 1.5 × (foot cm + 1.5)','27 cm ≈ US 9.6 (men) ≈ EU 42.8',
 '<h2>Shoe sizes from foot length</h2><p>Measure your foot in centimeters standing up, heel to longest toe. A 27 cm foot is about US 9.6 / UK 9.1 / EU 42.8 for men; a 24 cm foot is about US 7.5 / UK 5.5 / EU 38 for women. Brands vary by up to half a size, and running shoes are usually bought 0.5–1 cm longer than the foot.</p>',
 '<h2>用腳長換鞋碼</h2><p>站著量腳跟到最長腳趾的公分數。腳長 27 公分約男 US 9.6 / UK 9.1 / EU 42.8；24 公分約女 US 7.5 / UK 5.5 / EU 38。各品牌可差半號，跑鞋通常買比腳長多 0.5–1 公分。</p>',
 '<section class="calc"><div class="grid">' + fld('footCm','shCm',27)
 + '<label class="f"><span data-i18n="sex"></span><select id="shSex"><option value="m" data-i18n="male"></option><option value="f" data-i18n="female"></option></select></label>'
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*10)/10):'—';}"
 "function render(){const cm=parseFloat(shCm.value),inch=cm/2.54;let us,uk;"
 "if(shSex.value==='m'){us=3*inch-22.3;uk=us-0.5;}else{us=3*inch-21;uk=us-2;}"
 "const eu=1.5*(cm+1.5);O.textContent=fmt(cm)+' cm ≈ US '+fmt(us)+' · UK '+fmt(uk)+' · EU '+fmt(eu);}"
 "['shCm','shSex'].forEach(id=>document.getElementById(id).addEventListener('input',render));window.__onLang=render;render();"))

TOOLS.append(T('ring-size-converter',
 N('Ring Size Converter','戒指尺寸換算','Convertisseur de taille de bague','Ringgrößen-Umrechner','Convertidor de talla de anillo','Conversor de tamanho de anel','Convertitore misura anello','Ringmaat omrekenen','指輪サイズ変換','반지 사이즈 변환','戒指尺寸换算','محول مقاس الخاتم','अंगूठी के आकार का कनवर्टर','Конвертер размера кольца','Konverter ukuran cincin','Yüzük ölçüsü çevirici'),
 'Ring Size Converter — US, EU, UK & MM | Toolingua','戒指尺寸換算 — US/EU/UK/內圍 mm | Toolingua',
 'Ring inner circumference in mm to US, EU and UK sizes.','戒指內圍 mm 換算 US、EU、UK 戒圍。',
 'Free ring size converter: 54 mm circumference = EU 54 ≈ US 7. Convert ring size between mm, US, EU and UK.',
 '免費戒指尺寸換算：內圍 54 mm = EU 54 ≈ US 7。mm、US、EU、UK 戒圍互換。',
 'EU size = inner circumference in mm','54 mm = EU 54 ≈ US 7 ≈ UK N',
 '<h2>Ring sizes explained</h2><p>The EU ring size is simply the inner circumference in millimeters: a 54 mm ring is EU 54, about US 7 and UK N. Each US size step adds about 2.55 mm of circumference. Measure an existing ring’s inner diameter and multiply by π, or wrap a strip of paper around the finger — measure in the evening when fingers are slightly larger.</p>',
 '<h2>戒圍怎麼看</h2><p>EU 戒圍就是內圍毫米數：內圍 54 mm 是 EU 54，約 US 7、UK N。US 每差一號，內圍約差 2.55 mm。量現有戒指內徑乘以 π，或用紙條繞手指量，建議晚上手指略脹時量。</p>',
 '<section class="calc"><div class="grid">' + fld('circMm','rgMm',54)
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*10)/10):'—';}"
 "function render(){const mm=parseFloat(rgMm.value);const us=(mm-36.5)/2.55;"
 "const ukIdx=Math.round((mm-37.8)/1.27);const uk=ukIdx>=0&&ukIdx<26?String.fromCharCode(65+ukIdx):'—';"
 "O.textContent=fmt(mm)+' mm = EU '+fmt(mm)+' ≈ US '+fmt(us)+' ≈ UK '+uk+' · Ø '+fmt(mm/Math.PI)+' mm';}"
 "document.getElementById('rgMm').addEventListener('input',render);window.__onLang=render;render();"))

TOOLS.append(T('screen-ppi-calculator',
 N('Screen PPI Calculator','螢幕 PPI 計算','Calculateur PPI d’écran','Bildschirm-PPI-Rechner','Calculadora PPI de pantalla','Calculadora PPI de tela','Calcolatore PPI schermo','Scherm PPI calculator','画面PPI計算機','화면 PPI 계산기','屏幕 PPI 计算','حاسبة PPI للشاشة','स्क्रीन PPI कैलकुलेटर','Калькулятор PPI экрана','Kalkulator PPI layar','Ekran PPI hesaplayıcı'),
 'Screen PPI Calculator — Pixels Per Inch | Toolingua','螢幕 PPI 計算 — 每英吋像素密度 | Toolingua',
 'Pixel density from diagonal size and resolution.','用螢幕尺寸與解析度算像素密度。',
 'Free PPI calculator: a 27-inch 2560×1440 monitor has about 109 PPI. Calculate screen pixel density and dot pitch.',
 '免費 PPI 計算：27 吋 2560×1440 螢幕約 109 PPI。算像素密度與點距。',
 'PPI = √(w² + h²) ÷ diagonal','27" 2560×1440 ≈ 109 PPI',
 '<h2>What PPI means</h2><p>Pixels per inch measures sharpness: divide the diagonal pixel count by the diagonal size in inches. A 27-inch 2560×1440 monitor gives about 109 PPI; a 6.1-inch 1170×2532 phone gives about 460 PPI, far beyond what the eye resolves at normal distance. Around 100–120 PPI is typical for desktop monitors, 200+ for laptops with scaling.</p>',
 '<h2>PPI 是什麼</h2><p>每英吋像素數代表細膩度：對角線像素數除以對角線英吋。27 吋 2560×1440 螢幕約 109 PPI；6.1 吋 1170×2532 手機約 460 PPI，遠超正常距離肉眼分辨。桌上型螢幕常見 100–120 PPI，筆電縮放顯示約 200 以上。</p>',
 '<section class="calc"><div class="grid">' + fld('diagIn','ppiD',27) + fld('widthPx','ppiW',2560) + fld('heightPx','ppiH',1440)
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*100)/100):'—';}"
 "function render(){const d=parseFloat(ppiD.value),w=parseFloat(ppiW.value),h=parseFloat(ppiH.value);"
 "const ppi=Math.sqrt(w*w+h*h)/d;O.textContent=fmt(ppi)+' PPI · dot pitch '+fmt(25.4/ppi)+' mm';}"
 "['ppiD','ppiW','ppiH'].forEach(id=>document.getElementById(id).addEventListener('input',render));window.__onLang=render;render();"))

TOOLS.append(T('aspect-ratio-calculator',
 N('Aspect Ratio Calculator','長寬比計算','Calculateur de ratio d’image','Seitenverhältnis-Rechner','Calculadora de relación de aspecto','Calculadora de proporção','Calcolatore rapporto d’aspetto','Beeldverhouding calculator','アスペクト比計算機','화면 비율 계산기','长宽比计算','حاسبة نسبة العرض إلى الارتفاع','आस्पेक्ट रेशियो कैलकुलेटर','Калькулятор соотношения сторон','Kalkulator rasio aspek','En-boy oranı hesaplayıcı'),
 'Aspect Ratio Calculator — Resize Keeping Ratio | Toolingua','長寬比計算 — 等比例縮放尺寸 | Toolingua',
 'Simplify a ratio and resize width/height proportionally.','化簡長寬比並等比例換算新尺寸。',
 'Free aspect ratio calculator: 1920×1080 = 16:9. Resize images and video keeping the same ratio.',
 '免費長寬比計算：1920×1080 = 16:9。圖片影片等比例縮放不變形。',
 'ratio = width : height (simplified)','1920×1080 = 16:9',
 '<h2>Common aspect ratios</h2><p>16:9 is standard video, 4:3 older TV and many photos, 3:2 most cameras, 1:1 square social posts, 9:16 vertical phone video, and 21:9 ultrawide cinema. To resize without distortion, multiply both sides by the same factor — this calculator finds the matching height for any new width.</p>',
 '<h2>常見長寬比</h2><p>16:9 是標準影片、4:3 是舊電視與許多照片、3:2 是多數相機、1:1 是方形貼文、9:16 是直式手機影片、21:9 是超寬螢幕電影。要不變形縮放，寬高同乘一個倍數即可，本計算機直接算出新寬度對應的高度。</p>',
 '<section class="calc"><div class="grid">' + fld('width','arW',1920) + fld('height','arH',1080) + fld('newWidth','arNW',1280)
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function gcd(a,b){return b?gcd(b,a%b):a;}"
 "function fmt(n){return isFinite(n)?String(Math.round(n*100)/100):'—';}"
 "function render(){const w=parseFloat(arW.value),h=parseFloat(arH.value),nw=parseFloat(arNW.value);"
 "const g=gcd(Math.round(w),Math.round(h))||1;"
 "O.textContent=fmt(w)+':'+fmt(h)+' = '+(Math.round(w)/g)+':'+(Math.round(h)/g)+' ('+fmt(w/h)+':1) · new height '+fmt(nw*h/w);}"
 "['arW','arH','arNW'].forEach(id=>document.getElementById(id).addEventListener('input',render));window.__onLang=render;render();"))

TOOLS.append(T('speed-distance-time-calculator',
 N('Speed Distance Time Calculator','速度距離時間計算','Calculateur vitesse distance temps','Geschwindigkeit-Weg-Zeit-Rechner','Calculadora velocidad distancia tiempo','Calculadora velocidade distância tempo','Calcolatore velocità distanza tempo','Snelheid afstand tijd calculator','速度・距離・時間計算機','속도 거리 시간 계산기','速度距离时间计算','حاسبة السرعة والمسافة والزمن','गति दूरी समय कैलकुलेटर','Калькулятор скорость расстояние время','Kalkulator kecepatan jarak waktu','Hız mesafe süre hesaplayıcı'),
 'Speed Distance Time Calculator | Toolingua','速度距離時間計算 | Toolingua',
 'Solve speed, distance or time from the other two.','已知兩者算出速度、距離或時間。',
 'Free speed distance time calculator: 300 km at 60 km/h takes 5 hours. Solve any of the three values.',
 '免費速度距離時間計算：300 公里以 60 km/h 行駛需 5 小時。三者任一可求。',
 'distance = speed × time','300 km ÷ 60 km/h = 5 h',
 '<h2>The speed-distance-time triangle</h2><p>Distance equals speed multiplied by time. Rearranged: time = distance ÷ speed, and speed = distance ÷ time. Driving 300 km at an average 60 km/h takes 5 hours; covering it in 4 hours needs a 75 km/h average. Remember average speed over a trip is total distance over total time, including stops.</p>',
 '<h2>速度距離時間三角</h2><p>距離＝速度×時間。移項得：時間＝距離÷速度，速度＝距離÷時間。300 公里以平均 60 km/h 開要 5 小時；想 4 小時到，平均速度要 75 km/h。注意全程平均速度是總距離除以總時間，包含休息。</p>',
 '<section class="calc"><div class="grid">' + fld('distanceKm','sdD',300) + fld('speedKmh','sdS',60) + fld('timeH','sdT',5)
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*100)/100):'—';}"
 "let last='sdT';function render(){const d=parseFloat(sdD.value),s=parseFloat(sdS.value),t=parseFloat(sdT.value);"
 "if(last==='sdT'&&s)sdT.value=Math.round(d/s*100)/100;"
 "else if(last==='sdS'&&t)sdS.value=Math.round(d/t*100)/100;"
 "else if(last==='sdD')sdD.value=Math.round(s*t*100)/100;"
 "O.textContent=fmt(parseFloat(sdD.value))+' km = '+fmt(parseFloat(sdS.value))+' km/h × '+fmt(parseFloat(sdT.value))+' h';}"
 "['sdD','sdS','sdT'].forEach(id=>document.getElementById(id).addEventListener('input',()=>{last=id==='sdD'?'sdT':id==='sdS'?'sdT':'sdS';render();}));"
 "window.__onLang=render;render();"))

TOOLS.append(T('horsepower-to-kw-converter',
 N('Horsepower to kW Converter','馬力千瓦換算','Convertisseur chevaux en kW','PS in kW Umrechner','Convertidor de CV a kW','Conversor de cv para kW','Convertitore CV in kW','Pk naar kW omrekenen','馬力からkWへの変換','마력에서 kW로 변환','马力千瓦换算','محول حصان إلى كيلوواط','हॉर्सपावर से kW कनवर्टर','Конвертер лошадиных сил в кВт','Konverter hp ke kW','Beygir gücü kW çevirici'),
 'Horsepower to kW Converter — hp, PS & Kilowatts | Toolingua','馬力千瓦換算 — hp/PS 與 kW | Toolingua',
 'Convert horsepower (hp and PS) to kilowatts and back.','馬力（hp 與 PS）與千瓦雙向換算。',
 'Free horsepower to kW converter: 150 hp = 111.9 kW. Convert hp, PS and kilowatts both ways.',
 '免費馬力千瓦換算：150 hp = 111.9 kW。hp、PS 與千瓦雙向換算。',
 '1 hp = 0.7457 kW · 1 PS = 0.7355 kW','150 hp = 111.9 kW',
 '<h2>hp vs PS vs kW</h2><p>Mechanical horsepower (hp, used in the US and UK) is 0.7457 kW. Metric horsepower (PS, used in Europe and Taiwan car specs) is slightly smaller at 0.7355 kW. So 150 hp = 111.9 kW ≈ 152 PS. Electric cars are usually rated directly in kW; divide by 0.7457 to get the hp figure for comparison.</p>',
 '<h2>hp、PS 與 kW 差別</h2><p>英制馬力 hp（美國、英國用）= 0.7457 kW；公制馬力 PS（歐洲與台灣車規常用）略小，= 0.7355 kW。所以 150 hp = 111.9 kW ≈ 152 PS。電動車通常直接標 kW，除以 0.7457 就能換成 hp 比較。</p>',
 conv_body('hp','Horsepower (hp)',150,'kw','Kilowatts (kW)',111.86),
 conv_js('hp','kw','v*0.745699872','v/0.745699872',
   "O.textContent=fmt(parseFloat(A.value))+' hp = '+fmt(parseFloat(B.value))+' kW = '+fmt(parseFloat(B.value)/0.73549875)+' PS';")))

TOOLS.append(T('pressure-converter',
 N('Pressure Converter','壓力單位換算','Convertisseur de pression','Druck-Umrechner','Convertidor de presión','Conversor de pressão','Convertitore di pressione','Druk omrekenen','圧力変換','압력 변환','压力单位换算','محول الضغط','दबाव कनवर्टर','Конвертер давления','Konverter tekanan','Basınç çevirici'),
 'Pressure Converter — psi, bar, kPa & atm | Toolingua','壓力單位換算 — psi/bar/kPa/atm | Toolingua',
 'Convert psi, bar, kilopascals and atmospheres.','psi、bar、kPa 與大氣壓互換。',
 'Free pressure converter: 32 psi = 2.21 bar = 220.6 kPa. Convert tire pressure and more between psi, bar, kPa, atm.',
 '免費壓力換算：32 psi = 2.21 bar = 220.6 kPa。胎壓等 psi、bar、kPa、atm 互換。',
 '1 bar = 14.5038 psi = 100 kPa','32 psi = 2.21 bar',
 '<h2>Tire pressure units</h2><p>Car tires are usually 30–35 psi, which is 2.1–2.4 bar or 207–241 kPa. One bar is 14.5038 psi and exactly 100 kPa; one atmosphere is 1.01325 bar or 14.696 psi. Bicycle tires run much higher, often 60–100 psi. Always inflate to the value on the door jamb sticker, not the tire sidewall maximum.</p>',
 '<h2>胎壓單位</h2><p>汽車胎壓通常 30–35 psi，等於 2.1–2.4 bar 或 207–241 kPa。1 bar = 14.5038 psi = 100 kPa；1 大氣壓 = 1.01325 bar = 14.696 psi。自行車胎壓高得多，常 60–100 psi。打氣請照車門框標籤，不要照輪胎側壁最大值。</p>',
 conv_body('psi','psi',32,'bar','bar',2.21),
 conv_js('psi','bar','v/14.5037738','v*14.5037738',
   "const b=parseFloat(B.value);O.textContent=fmt(parseFloat(A.value))+' psi = '+fmt(b)+' bar = '+fmt(b*100)+' kPa = '+fmt(b/1.01325)+' atm';")))

TOOLS.append(T('energy-converter',
 N('Energy Converter','能量換算','Convertisseur d’énergie','Energie-Umrechner','Convertidor de energía','Conversor de energia','Convertitore di energia','Energie omrekenen','エネルギー変換','에너지 변환','能量换算','محول الطاقة','ऊर्जा कनवर्टर','Конвертер энергии','Konverter energi','Enerji çevirici'),
 'Energy Converter — Calories, Joules & kWh | Toolingua','能量換算 — 卡路里/焦耳/千瓦時 | Toolingua',
 'Convert kcal, joules and kilowatt-hours.','大卡、焦耳與千瓦時互換。',
 'Free energy converter: 1 kcal = 4184 J, 1 kWh = 860 kcal. Convert calories, joules and kilowatt-hours.',
 '免費能量換算：1 大卡 = 4184 焦耳，1 度電 = 860 大卡。卡路里、焦耳、千瓦時互換。',
 '1 kcal = 4184 J · 1 kWh = 3.6 MJ','1 kWh = 860 kcal',
 '<h2>Food calories vs electrical energy</h2><p>One food calorie (kcal) is 4,184 joules. One kilowatt-hour of electricity is 3.6 megajoules, equal to about 860 kcal — roughly a large meal. A human eating 2,000 kcal a day runs on about 2.3 kWh of energy, an average power of under 100 watts, which is why exercise equipment “calorie” displays look so small next to a kettle.</p>',
 '<h2>食物熱量與電能</h2><p>1 大卡（kcal）= 4,184 焦耳。1 度電（kWh）= 3.6 百萬焦耳，約等於 860 大卡，差不多一頓大餐。人一天吃 2,000 大卡，約等於 2.3 度電、平均功率不到 100 瓦，所以運動器材顯示的消耗熱量跟電熱水壺比起來顯得很小。</p>',
 conv_body('kcal','Kilocalories (kcal)',860,'kwh2','Kilowatt-hours (kWh)',1),
 conv_js('kcal','kwh2','v*4184/3600000','v*3600000/4184',
   "const k=parseFloat(A.value);O.textContent=fmt(k)+' kcal = '+fmt(k*4184)+' J = '+fmt(parseFloat(B.value))+' kWh';")))

TOOLS.append(T('data-storage-converter',
 N('Data Storage Converter','數據儲存換算','Convertisseur de stockage','Datenspeicher-Umrechner','Convertidor de almacenamiento','Conversor de armazenamento','Convertitore di archiviazione','Opslag omrekenen','データ容量変換','데이터 저장 변환','数据存储换算','محول تخزين البيانات','डेटा स्टोरेज कनवर्टर','Конвертер объёма данных','Konverter penyimpanan data','Veri depolama çevirici'),
 'Data Storage Converter — MB, GB, TB & GiB | Toolingua','數據儲存換算 — MB/GB/TB 與 GiB | Toolingua',
 'Convert MB, GB, TB and binary GiB/TiB.','MB、GB、TB 與二進位 GiB/TiB 互換。',
 'Free data storage converter: 1 TB = 1000 GB = 931 GiB. See why your drive shows less space than advertised.',
 '免費儲存換算：1 TB = 1000 GB = 931 GiB。看懂硬碟容量為什麼比標示少。',
 '1 GB = 1000 MB · 1 GiB = 1073.7 MB','1 TB = 931 GiB',
 '<h2>Why a 1 TB drive shows 931 GB</h2><p>Drive makers use decimal units: 1 TB = 1,000 GB = 10¹² bytes. Operating systems often count in binary gibibytes: 1 GiB = 2³⁰ bytes ≈ 1.074 GB. So a 1 TB drive appears as about 931 GiB in Windows. Neither number is wrong; they are different units with confusingly similar names.</p>',
 '<h2>為什麼 1 TB 硬碟只顯示 931 GB</h2><p>硬碟廠商用十進位：1 TB = 1,000 GB = 10¹² 位元組。作業系統常用二進位的 GiB：1 GiB = 2³⁰ 位元組 ≈ 1.074 GB。所以 1 TB 硬碟在 Windows 裡約顯示 931 GiB。兩個數字都沒錯，只是單位不同、名字太像。</p>',
 conv_body('gb','Gigabytes (GB)',1000,'tb','Terabytes (TB)',1),
 conv_js('gb','tb','v/1000','v*1000',
   "const g=parseFloat(A.value);O.textContent=fmt(g)+' GB = '+fmt(parseFloat(B.value))+' TB = '+fmt(g*1000)+' MB = '+fmt(g/1.073741824)+' GiB';")))

TOOLS.append(T('angle-converter',
 N('Angle Converter','角度弧度換算','Convertisseur d’angles','Winkel-Umrechner','Convertidor de ángulos','Conversor de ângulos','Convertitore di angoli','Hoek omrekenen','角度変換','각도 변환','角度弧度换算','محول الزوايا','कोण कनवर्टर','Конвертер углов','Konverter sudut','Açı çevirici'),
 'Angle Converter — Degrees, Radians & Gradians | Toolingua','角度弧度換算 — 度/弧度/百分度 | Toolingua',
 'Convert degrees, radians and gradians.','角度、弧度與百分度互換。',
 'Free angle converter: 180 degrees = π radians = 200 gradians. Convert degrees to radians instantly.',
 '免費角度換算：180 度 = π 弧度 = 200 百分度。角度與弧度即時互換。',
 'radians = degrees × π ÷ 180','180° = 3.14159 rad',
 '<h2>Degrees vs radians</h2><p>A full circle is 360 degrees or 2π radians, so multiply degrees by π/180 to get radians: 90° = π/2 ≈ 1.5708 rad, 45° ≈ 0.7854 rad. Radians are the natural unit in mathematics and programming — most trig functions in code expect radians, a classic source of bugs. Gradians (400 per circle) appear in surveying.</p>',
 '<h2>角度與弧度</h2><p>一圈是 360 度或 2π 弧度，角度乘以 π/180 就是弧度：90° = π/2 ≈ 1.5708 rad，45° ≈ 0.7854 rad。弧度是數學與程式的自然單位，多數程式三角函數吃弧度，是常見 bug 來源。百分度（一圈 400）用於測量。</p>',
 conv_body('deg','Degrees (°)',180,'rad','Radians (rad)',3.1416),
 conv_js('deg','rad','v*Math.PI/180','v*180/Math.PI',
   "const d=parseFloat(A.value);O.textContent=fmt(d)+'° = '+fmt(parseFloat(B.value))+' rad = '+fmt(d*200/180)+' gon';")))

TOOLS.append(T('dog-age-calculator',
 N('Dog Age Calculator','狗年齡換算','Calculateur d’âge du chien','Hundealter-Rechner','Calculadora de edad del perro','Calculadora de idade do cão','Calcolatore età del cane','Hondenleeftijd calculator','犬の年齢計算機','개 나이 계산기','狗年龄换算','حاسبة عمر الكلب','कुत्ते की आयु कैलकुलेटर','Калькулятор возраста собаки','Kalkulator usia anjing','Köpek yaşı hesaplayıcı'),
 'Dog Age Calculator — Dog Years to Human Years | Toolingua','狗年齡換算 — 狗歲換人歲 | Toolingua',
 'Convert dog years to human years with the AVMA guideline.','用 AVMA 準則把狗歲換成人歲。',
 'Free dog age calculator: a 6-year-old dog is about 44 in human years. Uses the AVMA 15-9-5 guideline.',
 '免費狗年齡換算：6 歲的狗約等於人類 44 歲。採用 AVMA 15-9-5 準則。',
 'year 1 = 15, year 2 = +9, then +5/year','6 dog years ≈ 44 human years',
 '<h2>Why “multiply by 7” is wrong</h2><p>Dogs mature fast: a 1-year-old dog is roughly a 15-year-old human, and a 2-year-old about 24. After that, each dog year adds about 5 human years, so a 6-year-old dog is around 44. The American Veterinary Medical Association guideline used here is an average — large breeds age faster than small ones.</p>',
 '<h2>為什麼不能直接乘 7</h2><p>狗成熟很快：1 歲的狗約等於人類 15 歲，2 歲約 24 歲。之後每多 1 狗歲約加 5 人歲，所以 6 歲的狗約 44 人歲。本計算機用美國獸醫協會準則，是平均值——大型犬老化比小型犬快。</p>',
 '<section class="calc"><div class="grid">' + fld('dogYears','dogY',7)
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*10)/10):'—';}"
 "function render(){const y=parseFloat(dogY.value);let h;"
 "if(y<=0)h=0;else if(y<=1)h=15*y;else if(y<=2)h=15+9*(y-1);else h=24+5*(y-2);"
 "O.textContent=fmt(y)+' dog years ≈ '+fmt(h)+' human years';}"
 "document.getElementById('dogY').addEventListener('input',render);window.__onLang=render;render();"))

TOOLS.append(T('due-date-calculator',
 N('Due Date Calculator','懷孕預產期計算','Calculateur de date d’accouchement','Geburtstermin-Rechner','Calculadora de fecha de parto','Calculadora de data do parto','Calcolatore data del parto','Uitgerekende datum calculator','出産予定日計算機','출산 예정일 계산기','怀孕预产期计算','حاسبة موعد الولادة','प्रसव तिथि कैलकुलेटर','Калькулятор даты родов','Kalkulator tanggal lahiran','Doğum tarihi hesaplayıcı'),
 'Due Date Calculator — Pregnancy Due Date from LMP | Toolingua','懷孕預產期計算 — 從最後月經推算 | Toolingua',
 'Estimated due date 280 days from the last period.','從最後一次月經起算 280 天的預產期。',
 'Free due date calculator: due date is 280 days (40 weeks) from the first day of the last period, with current week.',
 '免費預產期計算：預產期為最後月經第一天起 280 天（40 週），附目前週數。',
 'due date = LMP + 280 days','40 weeks from last period',
 '<h2>How due dates are estimated</h2><p>The standard estimate adds 280 days (40 weeks) to the first day of the last menstrual period, assuming a 28-day cycle. Only about 5% of babies arrive on the exact date; delivery between weeks 37 and 42 is considered full term. Ultrasound dating in the first trimester is more accurate — treat this as a planning estimate, not medical advice.</p>',
 '<h2>預產期怎麼估</h2><p>標準算法是最後一次月經第一天加 280 天（40 週），假設週期 28 天。只有約 5% 寶寶準時在預產期出生，37 到 42 週生產都算足月。第一孕期超音波推算更準，本工具僅供規劃參考，不是醫療建議。</p>',
 '<section class="calc"><div class="grid">' + fld('lmpDate','dueLmp','2026-01-01','date')
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');"
 "function render(){const a=new Date(dueLmp.value+'T00:00:00');if(isNaN(a)){O.textContent='—';return;}"
 "const due=new Date(a.getTime()+280*86400000);const now=new Date();"
 "const days=Math.floor((now-a)/86400000);const wk=Math.floor(days/7),d=days%7;"
 "O.textContent='Due '+due.toISOString().slice(0,10)+' · now week '+wk+' + '+d+'d';}"
 "document.getElementById('dueLmp').addEventListener('input',render);window.__onLang=render;render();"))

TOOLS.append(T('golden-ratio-calculator',
 N('Golden Ratio Calculator','黃金比例計算','Calculateur du nombre d’or','Goldener-Schnitt-Rechner','Calculadora de la proporción áurea','Calculadora da proporção áurea','Calcolatore sezione aurea','Gulden snede calculator','黄金比計算機','황금비 계산기','黄金比例计算','حاسبة النسبة الذهبية','स्वर्ण अनुपात कैलकुलेटर','Калькулятор золотого сечения','Kalkulator rasio emas','Altın oran hesaplayıcı'),
 'Golden Ratio Calculator — φ = 1.618 Split | Toolingua','黃金比例計算 — φ = 1.618 分割 | Toolingua',
 'Split a length into golden ratio parts.','把長度按黃金比例分割。',
 'Free golden ratio calculator: split 100 into 61.8 and 38.2 with φ = 1.618. For design, art and layout.',
 '免費黃金比例計算：100 分成 61.8 與 38.2，φ = 1.618。用於設計、藝術與版面。',
 'a = total ÷ φ · b = total − a','100 → 61.8 + 38.2',
 '<h2>The golden ratio φ</h2><p>φ ≈ 1.618 is the ratio where the whole to the larger part equals the larger part to the smaller. Splitting 100 gives 61.8 and 38.2. Designers use it for layout columns, logo proportions and typography scales; it also appears in the Fibonacci sequence, where consecutive ratios converge to φ.</p>',
 '<h2>黃金比例 φ</h2><p>φ ≈ 1.618 是「全長比大段 ＝ 大段比小段」的比例。100 分割成 61.8 與 38.2。設計師用於版面欄寬、標誌比例與字級階梯；費波那契數列相鄰兩數的比也收斂到 φ。</p>',
 '<section class="calc"><div class="grid">' + fld('totalLen','grT',100)
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*100)/100):'—';}"
 "function render(){const t=parseFloat(grT.value),phi=(1+Math.sqrt(5))/2,a=t/phi,b=t-a;"
 "O.textContent=fmt(t)+' = '+fmt(a)+' + '+fmt(b)+' (φ = 1.618)';}"
 "document.getElementById('grT').addEventListener('input',render);window.__onLang=render;render();"))

TOOLS.append(T('heat-index-calculator',
 N('Heat Index & Wind Chill Calculator','熱指數與風寒指數計算','Calculateur indice de chaleur et refroidissement éolien','Hitzeindex- und Windchill-Rechner','Calculadora de índice de calor y sensación térmica','Calculadora de índice de calor e sensação térmica','Calcolatore indice di calore e wind chill','Hitte-index en gevoelstemperatuur calculator','熱指数・風冷指数計算機','열지수·체감온도 계산기','热指数与风寒指数计算','حاسبة مؤشر الحرارة وبرودة الرياح','हीट इंडेक्स और विंड चिल कैलकुलेटर','Калькулятор индекса жары и ветрового охлаждения','Kalkulator indeks panas & wind chill','Isı indeksi ve rüzgar soğukluğu hesaplayıcı'),
 'Heat Index & Wind Chill Calculator — Feels Like | Toolingua','熱指數與風寒指數 — 體感溫度計算 | Toolingua',
 'Feels-like temperature from heat, humidity and wind.','用溫度、濕度與風速算體感溫度。',
 'Free heat index calculator: 33°C at 70% humidity feels like about 43°C. Includes wind chill for cold weather.',
 '免費體感溫度計算：33°C、濕度 70% 體感約 43°C。附寒冷天氣風寒指數。',
 'heat index: Rothfusz regression (NWS)','33°C + 70% RH ≈ 43°C feels-like',
 '<h2>Why humidity makes heat dangerous</h2><p>Sweat cools you only if it evaporates. At 33°C with 70% humidity, the heat index is about 43°C — the danger zone for heat exhaustion during exercise. Wind chill works the other way: −5°C with a 30 km/h wind feels like about −13°C on exposed skin. Both indices assume shade and light clothing adjustments matter in real life.</p>',
 '<h2>濕度為什麼讓高溫更危險</h2><p>汗水要蒸發才能降溫。33°C、濕度 70% 時熱指數約 43°C，是運動時熱衰竭的危險區。風寒則相反：−5°C 加 30 km/h 風，裸露皮膚體感約 −13°C。兩種指數都假設陰涼處，實際還受日曬與衣著影響。</p>',
 '<section class="calc"><div class="grid">' + fld('tempC','hiT',33) + fld('humidity','hiH',70) + fld('windKmh','hiW',30)
 + '</div><div class="result"><b id="out"></b></div></section>',
 "const O=document.getElementById('out');function fmt(n){return isFinite(n)?String(Math.round(n*10)/10):'—';}"
 "function render(){const c=parseFloat(hiT.value),rh=parseFloat(hiH.value),w=parseFloat(hiW.value);"
 "const f=c*9/5+32;let hi=-42.379+2.04901523*f+10.14333127*rh-0.22475541*f*rh-0.00683783*f*f-0.05481717*rh*rh+0.00122874*f*f*rh+0.00085282*f*rh*rh-0.00000199*f*f*rh*rh;"
 "const hiC=(hi-32)*5/9;const wc=13.12+0.6215*c-11.37*Math.pow(w,0.16)+0.3965*c*Math.pow(w,0.16);"
 "O.textContent='Heat index '+fmt(hiC)+' °C · Wind chill '+fmt(wc)+' °C';}"
 "['hiT','hiH','hiW'].forEach(id=>document.getElementById(id).addEventListener('input',render));window.__onLang=render;render();"))

TOOLS.append(T('illuminance-converter',
 N('Illuminance Converter','照度換算','Convertisseur d’éclairement','Beleuchtungsstärke-Umrechner','Convertidor de iluminancia','Conversor de iluminância','Convertitore di illuminamento','Verlichtingssterkte omrekenen','照度変換','조도 변환','照度换算','محول الإضاءة','प्रकाश तीव्रता कनवर्टर','Конвертер освещённости','Konverter iluminansi','Aydınlatma çevirici'),
 'Illuminance Converter — Lux to Foot-Candles | Toolingua','照度換算 — lux 與 foot-candle | Toolingua',
 'Convert lux and foot-candles for lighting design.','lux 與 foot-candle 照度互換。',
 'Free illuminance converter: 500 lux = 46.5 foot-candles. Convert lux to foot-candles for office and studio lighting.',
 '免費照度換算：500 lux = 46.5 foot-candle。辦公室與攝影棚照明換算。',
 '1 foot-candle = 10.7639 lux','500 lux = 46.5 fc',
 '<h2>How much light do you need?</h2><p>Typical targets: 100–200 lux for living rooms, 300–500 lux for offices and kitchens, 750–1000 lux for detailed work, and full daylight outdoors is 10,000–100,000 lux. One foot-candle (the US unit) equals 10.7639 lux, so a 50 fc office standard is about 538 lux.</p>',
 '<h2>需要多少照度</h2><p>常見標準：客廳 100–200 lux、辦公室與廚房 300–500 lux、精細作業 750–1000 lux、戶外晴天 10,000–100,000 lux。1 foot-candle（美國單位）= 10.7639 lux，所以 50 fc 的辦公室標準約 538 lux。</p>',
 conv_body('lux','Lux (lx)',500,'fc','Foot-candles (fc)',46.45),
 conv_js('lux','fc','v/10.7639104','v*10.7639104',
   "O.textContent=fmt(parseFloat(A.value))+' lux = '+fmt(parseFloat(B.value))+' foot-candles';")))

# ---- run the batch4 generator section with patches (51 -> 66 tools) ----
gen = _src.split('# localized unit labels')[1]
gen = '# localized unit labels' + gen
gen = gen.replace("idx = idx.replace('All free tools (39)', 'All free tools (51)')",
                  "idx = re.sub(r'All free tools \\(\\d+\\)', 'All free tools (%d)' % (len(ALL_SLUGS)+1), idx)")
gen = gen.replace("'cm-to-inches-converter'", "'shoe-size-converter'")
gen = gen.replace("page = page.replace('38 ', '51 ').replace('38種', '51種').replace('38개', '51개')",
                  "page = re.sub(r'\\b\\d+ (?=outils|kostenlose|herramientas|ferramentas|strumenti|gratis|أداة|मुफ़्त|бесплатных|alat|ücretsiz)', '%d ' % (len(ALL_SLUGS)+1), page); page = re.sub(r'\\d+(種|개)', r'%d\\1' % (len(ALL_SLUGS)+1), page)")
# homepage insertion anchor: append after batch4 last link instead of loan-calculator
gen = gen.replace("""idx = idx.replace('<a href="./loan-calculator/">Loan Calculator</a></div></details>',
                      '<a href="./loan-calculator/">Loan Calculator</a>' + add + '</div></details>')""",
"""idx = idx.replace('</div></details>', add + '</div></details>', 1)""")
exec(gen)
