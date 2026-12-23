#!/usr/bin/env python3
# Add sales-tax-tip-calculator (countries VAT/GST + tip, US states, seller landed cost) x16 langs.
import os, re, json, html
ROOT='/home/hatch/workspace/toolingua-repo'; BASE=ROOT+'/public'; SLUG='sales-tax-tip-calculator'; TODAY='2026-12-23'
LANGS=[('en',''),('zh-Hant','zh-hant'),('fr','fr'),('de','de'),('es','es'),('pt','pt'),('it','it'),('nl','nl'),('ja','ja'),('ko','ko'),('zh-Hans','zh-hans'),('ar','ar'),('hi','hi'),('ru','ru'),('id','id'),('tr','tr')]
# [iso, standard rate % or None, default tip %, note] note: '' standard, none=no VAT, multi=several rates, incl=service usually included, notip=tipping not customary
# Rates checked 2026-12-23 vs PwC Worldwide Tax Summaries quick chart (crawled 2026-12-20) + supplement list read 2026-10-26; French Polynesia 16% goods (DICP).
C="""AD 4.5 5
AE 5 10
AG 17 10
AL 20 5
AM 20 10
AO 14 5
AR 21 10
AT 20 5
AU 10 0
AZ 18 5
BA 17 10
BB 17.5 10
BD 15 5
BE 21 0 incl
BG 20 10
BH 10 10
BI 18 5
BJ 18 5
BM 0 15 none
BN 0 0 none
BO 13 10
BR 18 10 multi
BS 10 15
BT 5 5
BW 14 10
BZ 12.5 10
CA 5 18 multi
CD 16 5
CG 18.9 5 multi
CH 8.1 0 incl
CI 18 5
CL 19 10
CM 19.25 5
CN 13 0 multi
CO 19 10
CR 13 10
CU 10 10
CV 15 5
CY 19 5
CZ 21 10
DE 19 10
DK 25 0 incl
DM 15 10
DO 18 10
EC 15 10
EE 24 0 incl
EG 14 10
ES 21 5
ET 15 5
FI 25.5 0 incl
FJ 12.5 0
FR 20 0 incl
GA 18 5
GB 20 10
GE 18 10
GG 0 10 none
GH 20 5 multi
GI 0 10 none
GL 0 0 none
GM 15 5
GQ 15 5
GR 24 10
GT 12 10
GY 14 10
HK 0 0 none
HN 15 10
HR 25 10
HU 27 10
ID 12 5
IE 23 10
IL 18 10
IM 20 10
IN 18 5
IQ - 5 multi
IS 24 0 incl
IT 22 5
JE 5 10
JM 15 10
JO 16 10
JP 10 0 notip
KE 16 10
KG 12 5
KH 10 0
KN 17 10
KR 10 0 notip
KW 0 10 none
KY 0 15 none
KZ 16 10
LA 10 0
LB 11 10
LC 12.5 10
LI 8.1 0 incl
LK 18 10
LR 13 5 multi
LT 21 5
LU 17 0 incl
LV 21 5
LY 0 5 none
MA 20 10
MC 20 0 incl
MD 20 10
ME 21 10
MG 20 5
MK 18 10
MM 5 0
MN 10 5
MO 0 0 none
MR 16 5
MT 18 5
MU 15 10
MV 8 10
MW 17.5 5
MX 16 15
MY 10 0 multi
MZ 16 5
NA 15 10
NC 11 0
NE 19 5
NG 7.5 5
NI 15 10
NL 21 5
NO 25 0 incl
NZ 15 0
OM 5 5
PA 7 10
PE 18 10
PF 16 0
PG 10 0
PH 12 10
PK 18 5 multi
PL 23 10
PR 11.5 18 multi
PS 16 10
PT 23 5
PY 10 10
QA 0 10 none
RO 21 10
RS 20 10
RU 22 10
RW 18 5
SA 15 10
SC 15 10
SE 25 0 incl
SG 9 0
SI 22 10
SK 23 10
SL 15 5
SN 18 5
SR 10 10
SS 18 5
SV 13 10
SZ 15 10
TD 18 5
TH 7 0
TN 19 10
TO 15 0
TR 20 10
TT 12.5 10
TW 5 0
TZ 18 5 multi
UA 20 10
UG 18 5
US - 18 multi
UY 22 10
UZ 12 10
VC 16 10
VE 16 10
VN 10 5
VU 15 0
WS 15 0
XK 18 5
ZA 15 10
ZM 16 5
ZW 15.5 10"""
COUNTRIES=[]
for line in C.strip().splitlines():
    p=line.split(); COUNTRIES.append([p[0], None if p[1]=='-' else float(p[1]), float(p[2]), p[3] if len(p)>3 else ''])
# US states: [name, state rate, avg local] Tax Foundation midyear 2026 (2026-07-01)
STATES=[["Alabama",4,5.46],["Alaska",0,1.82],["Arizona",5.6,2.94],["Arkansas",6.5,2.98],["California",7.25,1.78],["Colorado",2.9,4.99],["Connecticut",6.35,0],["Delaware",0,0],["District of Columbia",6,0],["Florida",6,0.98],["Georgia",4,3.56],["Hawaii",4,0.5],["Idaho",6,0.03],["Illinois",6.25,2.73],["Indiana",7,0],["Iowa",6,0.94],["Kansas",6.5,2.21],["Kentucky",6,0],["Louisiana",5,5.13],["Maine",5.5,0],["Maryland",6,0],["Massachusetts",6.25,0],["Michigan",6,0],["Minnesota",6.88,1.26],["Mississippi",7,0.06],["Missouri",4.23,4.22],["Montana",0,0],["Nebraska",5.5,1.48],["Nevada",6.85,1.39],["New Hampshire",0,0],["New Jersey",6.63,0],["New Mexico",4.88,2.8],["New York",4,4.54],["North Carolina",4.75,2.35],["North Dakota",5,2.09],["Ohio",5.75,1.54],["Oklahoma",4.5,4.56],["Oregon",0,0],["Pennsylvania",6,0.34],["Rhode Island",7,0],["South Carolina",6,1.49],["South Dakota",4.2,1.91],["Tennessee",7,2.61],["Texas",6.25,1.95],["Utah",6.1,1.32],["Vermont",6,0.43],["Virginia",5.3,0.47],["Washington",6.5,3.07],["West Virginia",6,0.6],["Wisconsin",5,0.72],["Wyoming",4,1.39]]
print('countries',len(COUNTRIES),'states',len(STATES))

NAMES={'en':'Sales Tax, VAT & Tip Calculator by Country','zh-Hant':'各國稅率＋小費總價計算機','fr':'Calculateur TVA, taxes et pourboire par pays','de':'Mehrwertsteuer-, Verkaufssteuer- & Trinkgeld-Rechner nach Land','es':'Calculadora de IVA, impuestos y propina por país','pt':'Calculadora de IVA, impostos e gorjeta por país','it':'Calcolatore IVA, tasse e mancia per paese','nl':'Btw-, belasting- en fooicalculator per land','ja':'国別 消費税・VAT・チップ計算機','ko':'국가별 부가세·소비세·팁 계산기','zh-Hans':'各国税率＋小费总价计算器','ar':'حاسبة ضريبة القيمة المضافة والإكرامية حسب الدولة','hi':'देश अनुसार VAT, कर और टिप कैलकुलेटर','ru':'Калькулятор НДС, налога и чаевых по странам','id':'Kalkulator PPN, Pajak & Tip per Negara','tr':'Ülkeye Göre KDV, Vergi ve Bahşiş Hesaplayıcı'}
KEYS=['back','more','tourist','country','price','pre','inc','taxRate','tip','people','subtotal','tax','tipAmt','total','per','us','state','stateRate','avgLocal','combined','inclLocal','seller','dest','ship','duty','landed','buyer','noteNone','noteMulti','noteIncl','noteNotip','noteStd','dataNote','how','seo1','seo2','seo3']
UI={
'en':['French Listening Practice','More free tools','Tourist: tax + tip total','Country','Price','Before tax','Tax included','Tax rate (%)','Tip (%)','People','Subtotal','Tax','Tip','Total to pay','Per person','United States: sales tax by state','State','State rate','Avg. local','Combined','Include average local tax','Seller: landed cost estimate','Destination country','Shipping','Import duty (%)','Duty + VAT/GST','Buyer total cost','No VAT/GST in this country.','Several rates apply; this is a common standard rate — edit if needed.','Service is usually included in prices; extra tip is optional.','Tipping is not customary here.','Standard rate shown; reduced rates may apply to food, hotels and other items.','Rates checked 2026-12-23 (PwC Worldwide Tax Summaries; US states: Tax Foundation, 2026-07-01). Rates change and local taxes may apply. Estimate only, not tax advice.','How it works','Pick a country to load its standard VAT, GST or consumption tax rate and a typical restaurant tip. Enter the price, choose whether tax is already included, and see the tax, tip and total instantly. Tip is calculated on the pre-tax subtotal.','In the US there is no national VAT: each state sets its own sales tax and cities add local tax, so the combined rate is what you usually pay. Restaurant tips of 15%, 18% or 20% are customary. In Japan tipping is not customary, and in France service is included in menu prices.','Selling abroad? Customs duty depends on the product category, so enter your duty rate; the estimate adds duty on price + shipping, then destination VAT/GST on top. Always confirm HS code, de minimis thresholds and registration rules before shipping.'],
'zh-Hant':['法文聽力練習','更多免費工具','觀光客：稅＋小費總價','國家','價格','未稅','含稅','稅率 (%)','小費 (%)','人數','小計','稅金','小費','總共要付','每人','美國：各州銷售稅','州','州稅率','地方稅平均','合計','含地方稅平均','賣家：到岸成本估算','目的地國家','運費','進口關稅 (%)','關稅＋VAT/GST','買家總成本','此國無 VAT/GST。','此國有多種稅率，這是常見標準稅率，可自行修改。','服務費通常已含在價格裡，額外小費隨意。','此國沒有小費習慣。','顯示標準稅率；食品、住宿等可能適用較低稅率。','稅率於 2026-12-23 查證（PwC 全球稅務摘要；美國各州：Tax Foundation 2026-07-01）。稅率可能變動，地方稅另計。僅為估算，非稅務建議。','計算方式','選國家自動帶入標準 VAT、GST 或消費稅率與常見餐廳小費比例，輸入價格並選未稅或含稅，立刻算出稅金、小費與總價。小費以未稅小計計算。','美國沒有全國 VAT，各州自訂銷售稅，城市再加地方稅，實際多付合計稅率；餐廳小費習慣 15%、18% 或 20%。日本沒有小費習慣，法國菜單價已含服務費。','賣東西到國外？關稅依商品類別不同，請自行輸入關稅率；估算先對商品價＋運費課關稅，再加目的地 VAT/GST。出貨前請確認 HS 編碼、免稅門檻與稅務登記規定。'],
'fr':['Entraînement à la compréhension orale du français','Plus d’outils gratuits','Touriste : taxe + pourboire','Pays','Prix','Hors taxe','Taxe incluse','Taux de taxe (%)','Pourboire (%)','Personnes','Sous-total','Taxe','Pourboire','Total à payer','Par personne','États-Unis : taxe de vente par État','État','Taux de l’État','Taxe locale moy.','Combiné','Inclure la taxe locale moyenne','Vendeur : coût rendu estimé','Pays de destination','Livraison','Droits de douane (%)','Douane + TVA','Coût total acheteur','Pas de TVA dans ce pays.','Plusieurs taux existent ; taux standard courant, modifiable.','Le service est en général inclus ; pourboire libre.','Le pourboire n’est pas d’usage ici.','Taux standard ; taux réduits possibles (alimentation, hôtels…).','Taux vérifiés le 2026-12-23 (PwC ; États américains : Tax Foundation, 2026-07-01). Les taux changent, taxes locales en plus. Estimation, pas un conseil fiscal.','Comment ça marche','Choisissez un pays pour charger son taux standard de TVA/TPS et un pourboire typique, saisissez le prix, indiquez si la taxe est incluse, et voyez taxe, pourboire et total. Le pourboire se calcule sur le sous-total hors taxe.','Aux États-Unis, pas de TVA nationale : chaque État fixe sa taxe et les villes ajoutent la leur ; au restaurant, 15 %, 18 % ou 20 % sont d’usage. Au Japon, pas de pourboire ; en France, le service est inclus.','Vente à l’étranger ? Les droits dépendent du produit : saisissez votre taux ; l’estimation applique la douane sur prix + livraison, puis la TVA de destination. Vérifiez code HS, seuils et immatriculation.'],
'de':['Französisch-Hörverständnis üben','Weitere kostenlose Werkzeuge','Tourist: Steuer + Trinkgeld','Land','Preis','Ohne Steuer','Steuer enthalten','Steuersatz (%)','Trinkgeld (%)','Personen','Zwischensumme','Steuer','Trinkgeld','Gesamtbetrag','Pro Person','USA: Verkaufssteuer je Bundesstaat','Bundesstaat','Staatssatz','Lokale Steuer Ø','Kombiniert','Durchschnittliche lokale Steuer einbeziehen','Verkäufer: geschätzte Landed Costs','Zielland','Versand','Einfuhrzoll (%)','Zoll + MwSt.','Gesamtkosten Käufer','Keine MwSt. in diesem Land.','Mehrere Sätze; üblicher Standardsatz, änderbar.','Service meist im Preis enthalten; Trinkgeld freiwillig.','Trinkgeld hier nicht üblich.','Standardsatz; ermäßigte Sätze möglich (Lebensmittel, Hotels).','Sätze geprüft am 2026-12-23 (PwC; US-Staaten: Tax Foundation, 2026-07-01). Sätze ändern sich, lokale Steuern extra. Nur Schätzung, keine Steuerberatung.','So funktioniert es','Land wählen, Standardsatz und übliches Trinkgeld laden, Preis eingeben, mit/ohne Steuer wählen und Steuer, Trinkgeld und Gesamt sehen. Trinkgeld auf die Nettosumme.','In den USA gibt es keine nationale MwSt.: Staaten und Städte setzen eigene Sätze; im Restaurant sind 15 %, 18 % oder 20 % üblich. In Japan kein Trinkgeld, in Frankreich Service inklusive.','Verkauf ins Ausland? Zoll hängt von der Ware ab: Satz eingeben; Schätzung: Zoll auf Preis + Versand, dann MwSt. des Ziellands. HS-Code, Freigrenzen und Registrierung prüfen.'],
'es':['Práctica de comprensión auditiva en francés','Más herramientas gratuitas','Turista: impuesto + propina','País','Precio','Sin impuesto','Impuesto incluido','Tipo impositivo (%)','Propina (%)','Personas','Subtotal','Impuesto','Propina','Total a pagar','Por persona','EE. UU.: impuesto por estado','Estado','Tipo estatal','Impuesto local medio','Combinado','Incluir impuesto local medio','Vendedor: coste total estimado','País de destino','Envío','Arancel (%)','Arancel + IVA','Coste total comprador','Sin IVA en este país.','Varios tipos; tipo estándar habitual, editable.','Servicio normalmente incluido; propina libre.','La propina no es costumbre aquí.','Tipo estándar; tipos reducidos posibles (comida, hoteles).','Tipos comprobados el 2026-12-23 (PwC; estados de EE. UU.: Tax Foundation, 2026-07-01). Pueden cambiar; impuestos locales aparte. Estimación, no asesoramiento fiscal.','Cómo funciona','Elige un país para cargar su IVA estándar y propina típica, introduce el precio, indica si el impuesto está incluido y ve impuesto, propina y total. La propina va sobre el subtotal sin impuesto.','En EE. UU. no hay IVA nacional: cada estado y ciudad pone el suyo; en restaurantes se acostumbra 15 %, 18 % o 20 %. En Japón no se deja propina; en Francia el servicio está incluido.','¿Vendes al extranjero? El arancel depende del producto: introduce tu tipo; se aplica sobre precio + envío y luego el IVA de destino. Confirma código HS, umbrales y registro.'],
'pt':['Prática de compreensão oral em francês','Mais ferramentas gratuitas','Turista: imposto + gorjeta','País','Preço','Sem imposto','Imposto incluído','Taxa (%)','Gorjeta (%)','Pessoas','Subtotal','Imposto','Gorjeta','Total a pagar','Por pessoa','EUA: imposto por estado','Estado','Taxa estadual','Imposto local médio','Combinado','Incluir imposto local médio','Vendedor: custo total estimado','País de destino','Frete','Direito aduaneiro (%)','Aduana + IVA','Custo total do comprador','Sem IVA neste país.','Várias taxas; taxa padrão comum, editável.','Serviço normalmente incluído; gorjeta livre.','Gorjeta não é costume aqui.','Taxa padrão; taxas reduzidas possíveis (comida, hotéis).','Taxas verificadas em 2026-12-23 (PwC; estados dos EUA: Tax Foundation, 2026-07-01). Podem mudar; impostos locais à parte. Estimativa, não é aconselhamento fiscal.','Como funciona','Escolha um país para carregar o IVA padrão e a gorjeta típica, digite o preço, diga se o imposto está incluído e veja imposto, gorjeta e total. Gorjeta sobre o subtotal sem imposto.','Nos EUA não há IVA nacional: estados e cidades definem suas taxas; em restaurantes, 15 %, 18 % ou 20 % são costume. No Japão não há gorjeta; na França o serviço está incluído.','Vendendo para fora? O direito depende do produto: informe sua taxa; aplica-se sobre preço + frete e depois o IVA de destino. Confirme HS, limites e registro.'],
'it':['Esercizi di ascolto in francese','Altri strumenti gratuiti','Turista: tassa + mancia','Paese','Prezzo','Senza tassa','Tassa inclusa','Aliquota (%)','Mancia (%)','Persone','Subtotale','Tassa','Mancia','Totale da pagare','A persona','USA: tassa per Stato','Stato','Aliquota statale','Tassa locale media','Combinata','Includi tassa locale media','Venditore: costo totale stimato','Paese di destinazione','Spedizione','Dazio (%)','Dazio + IVA','Costo totale acquirente','Nessuna IVA in questo paese.','Più aliquote; standard comune, modificabile.','Servizio di solito incluso; mancia libera.','La mancia non è d’uso qui.','Aliquota standard; ridotte possibili (cibo, hotel).','Aliquote verificate il 2026-12-23 (PwC; Stati USA: Tax Foundation, 2026-07-01). Possono cambiare; tasse locali a parte. Stima, non consulenza fiscale.','Come funziona','Scegli un paese per caricare IVA standard e mancia tipica, inserisci il prezzo, indica se la tassa è inclusa e vedi tassa, mancia e totale. Mancia sul subtotale senza tassa.','Negli USA niente IVA nazionale: Stati e città fissano le aliquote; al ristorante 15 %, 18 % o 20 % sono d’uso. In Giappone niente mancia; in Francia servizio incluso.','Vendi all’estero? Il dazio dipende dal prodotto: inserisci la tua aliquota; si applica su prezzo + spedizione, poi IVA di destinazione. Verifica codice HS, soglie e registrazione.'],
'nl':['Frans luisteren oefenen','Meer gratis tools','Toerist: belasting + fooi','Land','Prijs','Excl. belasting','Incl. belasting','Tarief (%)','Fooi (%)','Personen','Subtotaal','Belasting','Fooi','Totaal te betalen','Per persoon','VS: belasting per staat','Staat','Staatstarief','Lokale belasting gem.','Gecombineerd','Gemiddelde lokale belasting meenemen','Verkoper: geschatte totale kosten','Bestemmingsland','Verzending','Invoerrecht (%)','Recht + btw','Totale kosten koper','Geen btw in dit land.','Meerdere tarieven; gangbaar standaardtarief, aanpasbaar.','Service meestal inbegrepen; fooi vrij.','Fooi hier niet gebruikelijk.','Standaardtarief; verlaagde tarieven mogelijk (eten, hotels).','Tarieven gecontroleerd op 2026-12-23 (PwC; VS-staten: Tax Foundation, 2026-07-01). Tarieven wijzigen; lokale belasting extra. Schatting, geen belastingadvies.','Hoe het werkt','Kies een land voor het standaard btw-tarief en gebruikelijke fooi, voer de prijs in, kies incl./excl. belasting en zie belasting, fooi en totaal. Fooi over subtotaal excl. belasting.','In de VS geen nationale btw: staten en steden bepalen tarieven; in restaurants is 15 %, 18 % of 20 % gebruikelijk. In Japan geen fooi; in Frankrijk service inbegrepen.','Verkoop je naar het buitenland? Recht hangt van product af: voer je tarief in; eerst recht over prijs + verzending, dan btw van bestemming. Controleer HS-code, drempels en registratie.'],
'ja':['フランス語リスニング練習','その他の無料ツール','旅行者：税＋チップ合計','国','価格','税抜き','税込み','税率（%）','チップ（%）','人数','小計','税金','チップ','支払い合計','1人あたり','アメリカ：州別売上税','州','州税率','地方税平均','合計税率','地方税平均を含める','販売者：着地コスト見積り','配送先の国','送料','輸入関税（%）','関税＋VAT/GST','購入者総コスト','この国にVAT/GSTはありません。','複数税率があります。一般的な標準税率です（変更可）。','サービス料は通常価格に含まれます。追加チップは任意です。','この国ではチップの習慣がありません。','標準税率です。食品・宿泊などは軽減税率の場合があります。','税率は2026-12-23確認（PwC；米各州：Tax Foundation 2026-07-01）。税率は変わることがあり地方税は別です。見積りであり税務助言ではありません。','計算方法','国を選ぶと標準VAT/GST/消費税率と一般的なチップ率が入ります。価格を入力し税抜き/税込みを選ぶと税金・チップ・合計がすぐ分かります。チップは税抜き小計で計算します。','アメリカに全国VATはなく州と市が税率を決めるため合計税率が実負担です。レストランのチップは15%・18%・20%が一般的。日本はチップなし、フランスはサービス料込みです。','海外販売では関税は商品分類で決まるため関税率を入力してください。商品価格＋送料に関税、その後配送先VAT/GSTを加えます。HSコード・免税枠・登録要否を必ず確認してください。'],
'ko':['프랑스어 듣기 연습','무료 도구 더 보기','여행자: 세금+팁 총액','국가','가격','세전','세금 포함','세율(%)','팁(%)','인원수','소계','세금','팁','총 지불액','1인당','미국: 주별 판매세','주','주 세율','지방세 평균','합산','지방세 평균 포함','판매자: 도착 비용 추정','목적지 국가','배송비','수입 관세(%)','관세+VAT/GST','구매자 총비용','이 나라에는 VAT/GST가 없습니다.','세율이 여러 개입니다. 일반적인 표준세율이며 수정할 수 있습니다.','서비스료가 보통 가격에 포함됩니다. 추가 팁은 선택입니다.','이 나라에는 팁 관습이 없습니다.','표준세율입니다. 음식·숙박 등은 낮은 세율이 적용될 수 있습니다.','세율은 2026-12-23 확인(PwC; 미국 주: Tax Foundation 2026-07-01). 세율은 바뀔 수 있고 지방세는 별도입니다. 추정치이며 세무 조언이 아닙니다.','계산 방법','국가를 선택하면 표준 VAT/GST/소비세율과 일반적인 팁 비율이 입력됩니다. 가격과 세전/세금 포함 여부를 고르면 세금·팁·총액을 바로 볼 수 있습니다. 팁은 세전 소계 기준입니다.','미국에는 전국 VAT가 없어 주와 도시가 세율을 정하므로 합산 세율이 실제 부담입니다. 식당 팁은 15%·18%·20%가 일반적입니다. 일본은 팁이 없고 프랑스는 서비스료가 포함됩니다.','해외 판매 시 관세는 상품 분류에 따라 달라지므로 관세율을 입력하세요. 상품가+배송비에 관세, 그 후 목적지 VAT/GST를 더합니다. HS 코드·면세 한도·등록 요건을 확인하세요.'],
'zh-Hans':['法语听力练习','更多免费工具','游客：税＋小费总价','国家','价格','未税','含税','税率 (%)','小费 (%)','人数','小计','税金','小费','总共要付','每人','美国：各州销售税','州','州税率','地方税平均','合计','含地方税平均','卖家：到岸成本估算','目的地国家','运费','进口关税 (%)','关税＋VAT/GST','买家总成本','此国无 VAT/GST。','此国有多种税率，这是常见标准税率，可自行修改。','服务费通常已含在价格里，额外小费随意。','此国没有小费习惯。','显示标准税率；食品、住宿等可能适用较低税率。','税率于 2026-12-23 查证（PwC 全球税务摘要；美国各州：Tax Foundation 2026-07-01）。税率可能变动，地方税另计。仅为估算，非税务建议。','计算方式','选国家自动带入标准 VAT、GST 或消费税率与常见餐厅小费比例，输入价格并选未税或含税，立刻算出税金、小费与总价。小费以未税小计计算。','美国没有全国 VAT，各州自订销售税，城市再加地方税，实际多付合计税率；餐厅小费习惯 15%、18% 或 20%。日本没有小费习惯，法国菜单价已含服务费。','卖东西到国外？关税依商品类别不同，请自行输入关税率；估算先对商品价＋运费课关税，再加目的地 VAT/GST。出货前请确认 HS 编码、免税门槛与税务登记规定。'],
'ar':['تدريب الاستماع للفرنسية','المزيد من الأدوات المجانية','سائح: الضريبة + الإكرامية','الدولة','السعر','قبل الضريبة','شامل الضريبة','نسبة الضريبة (%)','الإكرامية (%)','الأشخاص','المجموع الفرعي','الضريبة','الإكرامية','الإجمالي للدفع','لكل شخص','الولايات المتحدة: ضريبة كل ولاية','الولاية','ضريبة الولاية','متوسط الضريبة المحلية','المجموع','تضمين متوسط الضريبة المحلية','البائع: تقدير التكلفة النهائية','دولة الوجهة','الشحن','رسوم الاستيراد (%)','الرسوم + الضريبة','التكلفة الكلية للمشتري','لا توجد ضريبة قيمة مضافة في هذه الدولة.','توجد نسب متعددة؛ هذه نسبة قياسية شائعة وقابلة للتعديل.','الخدمة عادة مشمولة في السعر؛ الإكرامية الإضافية اختيارية.','الإكرامية ليست عادة هنا.','النسبة القياسية؛ قد تنطبق نسب مخفضة على الطعام والفنادق.','تم التحقق من النسب في 2026-12-23 (PwC؛ الولايات الأمريكية: Tax Foundation 2026-07-01). قد تتغير النسب والضرائب المحلية إضافية. تقدير فقط وليس مشورة ضريبية.','كيف يعمل','اختر دولة لتحميل نسبة الضريبة القياسية والإكرامية المعتادة، أدخل السعر واختر قبل/شامل الضريبة لترى الضريبة والإكرامية والإجمالي. تُحسب الإكرامية على المجموع قبل الضريبة.','لا توجد ضريبة وطنية في أمريكا: كل ولاية ومدينة تحدد نسبتها، والمجموع هو ما تدفعه عادة. إكرامية المطاعم 15% أو 18% أو 20%. في اليابان لا إكرامية، وفي فرنسا الخدمة مشمولة.','تبيع للخارج؟ الرسوم تعتمد على نوع المنتج: أدخل نسبتك؛ تُحسب على السعر + الشحن ثم ضريبة الوجهة. تأكد من رمز HS وحدود الإعفاء والتسجيل.'],
'hi':['फ्रेंच सुनने का अभ्यास','और मुफ़्त उपकरण','पर्यटक: कर + टिप कुल','देश','कीमत','कर से पहले','कर सहित','कर दर (%)','टिप (%)','लोग','उप-योग','कर','टिप','कुल भुगतान','प्रति व्यक्ति','अमेरिका: राज्य अनुसार बिक्री कर','राज्य','राज्य दर','औसत स्थानीय कर','संयुक्त','औसत स्थानीय कर शामिल करें','विक्रेता: कुल लागत अनुमान','गंतव्य देश','शिपिंग','आयात शुल्क (%)','शुल्क + VAT/GST','खरीदार की कुल लागत','इस देश में VAT/GST नहीं है।','कई दरें हैं; यह सामान्य मानक दर है, बदल सकते हैं।','सेवा आमतौर पर कीमत में शामिल है; अतिरिक्त टिप वैकल्पिक है।','यहाँ टिप का रिवाज नहीं है।','मानक दर; भोजन, होटल आदि पर कम दर हो सकती है।','दरें 2026-12-23 को जाँची गईं (PwC; अमेरिकी राज्य: Tax Foundation 2026-07-01)। दरें बदल सकती हैं, स्थानीय कर अलग। केवल अनुमान, कर सलाह नहीं।','यह कैसे काम करता है','देश चुनें तो मानक VAT/GST दर और सामान्य टिप भर जाएगी। कीमत डालें, कर सहित/रहित चुनें और कर, टिप व कुल तुरंत देखें। टिप कर-पूर्व उप-योग पर लगती है।','अमेरिका में राष्ट्रीय VAT नहीं है: हर राज्य व शहर अपनी दर तय करता है, संयुक्त दर ही आमतौर पर देनी पड़ती है। रेस्तरां टिप 15%, 18% या 20% सामान्य है। जापान में टिप नहीं, फ्रांस में सेवा शामिल है।','विदेश बेच रहे हैं? शुल्क उत्पाद श्रेणी पर निर्भर है: अपनी दर डालें; कीमत + शिपिंग पर शुल्क, फिर गंतव्य VAT/GST जुड़ेगा। HS कोड, छूट सीमा व पंजीकरण जाँचें।'],
'ru':['Практика аудирования на французском','Ещё бесплатные инструменты','Турист: налог + чаевые','Страна','Цена','Без налога','Налог включён','Ставка налога (%)','Чаевые (%)','Человек','Подытог','Налог','Чаевые','Итого к оплате','На человека','США: налог по штатам','Штат','Ставка штата','Средний местный налог','Итого ставка','Включить средний местный налог','Продавец: оценка полной стоимости','Страна назначения','Доставка','Импортная пошлина (%)','Пошлина + НДС','Итого для покупателя','В этой стране нет НДС.','Несколько ставок; обычная стандартная, можно изменить.','Обслуживание обычно включено в цену; чаевые по желанию.','Чаевые здесь не приняты.','Стандартная ставка; на еду, отели и др. могут быть сниженные.','Ставки проверены 2026-12-23 (PwC; штаты США: Tax Foundation, 2026-07-01). Ставки меняются, местные налоги отдельно. Оценка, не налоговая консультация.','Как это работает','Выберите страну — загрузятся стандартная ставка НДС и обычные чаевые. Введите цену, укажите, включён ли налог, и увидите налог, чаевые и итого. Чаевые считаются от суммы без налога.','В США нет национального НДС: штаты и города устанавливают свои ставки, платится обычно суммарная. В ресторанах принято 15 %, 18 % или 20 %. В Японии чаевых нет, во Франции обслуживание включено.','Продаёте за рубеж? Пошлина зависит от товара: введите ставку; сначала пошлина на цену + доставку, затем НДС страны назначения. Проверьте код HS, пороги и регистрацию.'],
'id':['Latihan Mendengarkan Bahasa Prancis','Alat gratis lainnya','Wisatawan: pajak + tip','Negara','Harga','Sebelum pajak','Termasuk pajak','Tarif pajak (%)','Tip (%)','Orang','Subtotal','Pajak','Tip','Total bayar','Per orang','AS: pajak penjualan per negara bagian','Negara bagian','Tarif negara bagian','Pajak lokal rata-rata','Gabungan','Sertakan pajak lokal rata-rata','Penjual: estimasi biaya total','Negara tujuan','Ongkir','Bea masuk (%)','Bea + PPN/GST','Total biaya pembeli','Tidak ada PPN/GST di negara ini.','Ada beberapa tarif; ini tarif standar umum, bisa diubah.','Layanan biasanya sudah termasuk harga; tip tambahan opsional.','Tip bukan kebiasaan di sini.','Tarif standar; tarif lebih rendah mungkin untuk makanan, hotel, dll.','Tarif diperiksa 2026-12-23 (PwC; negara bagian AS: Tax Foundation 2026-07-01). Tarif bisa berubah, pajak lokal terpisah. Hanya estimasi, bukan saran pajak.','Cara kerja','Pilih negara untuk memuat tarif PPN/GST standar dan tip umum, masukkan harga, pilih sebelum/termasuk pajak, lalu lihat pajak, tip, dan total. Tip dihitung dari subtotal sebelum pajak.','AS tidak punya PPN nasional: tiap negara bagian dan kota menetapkan tarif, total gabungan yang biasanya dibayar. Tip restoran 15%, 18%, atau 20% adalah kebiasaan. Di Jepang tidak ada tip, di Prancis layanan sudah termasuk.','Menjual ke luar negeri? Bea tergantung kategori produk: masukkan tarif Anda; bea atas harga + ongkir, lalu PPN/GST tujuan. Periksa kode HS, batas bebas bea, dan pendaftaran.'],
'tr':['Fransızca Dinleme Pratiği','Daha fazla ücretsiz araç','Turist: vergi + bahşiş toplamı','Ülke','Fiyat','Vergi hariç','Vergi dahil','Vergi oranı (%)','Bahşiş (%)','Kişi','Ara toplam','Vergi','Bahşiş','Ödenecek toplam','Kişi başı','ABD: eyalete göre satış vergisi','Eyalet','Eyalet oranı','Ortalama yerel vergi','Birleşik','Ortalama yerel vergiyi dahil et','Satıcı: toplam maliyet tahmini','Varış ülkesi','Kargo','İthalat vergisi (%)','Gümrük + KDV','Alıcı toplam maliyeti','Bu ülkede KDV yok.','Birden çok oran var; yaygın standart oran, değiştirilebilir.','Servis genellikle fiyata dahildir; ek bahşiş isteğe bağlıdır.','Burada bahşiş âdeti yoktur.','Standart oran; yemek, otel vb. için indirimli oran olabilir.','Oranlar 2026-12-23 tarihinde kontrol edildi (PwC; ABD eyaletleri: Tax Foundation 2026-07-01). Oranlar değişebilir, yerel vergiler ayrıdır. Tahmindir, vergi tavsiyesi değildir.','Nasıl çalışır','Ülke seçin, standart KDV oranı ve yaygın bahşiş yüklensin; fiyatı girin, vergi dahil/hariç seçin, vergi, bahşiş ve toplamı anında görün. Bahşiş vergi öncesi ara toplamdan hesaplanır.','ABD’de ulusal KDV yoktur: her eyalet ve şehir kendi oranını belirler, genellikle birleşik oran ödenir. Restoran bahşişi %15, %18 veya %20 âdettir. Japonya’da bahşiş yok, Fransa’da servis dahildir.','Yurt dışına mı satıyorsunuz? Gümrük ürün kategorisine bağlıdır: oranınızı girin; fiyat + kargoya gümrük, sonra varış KDV’si eklenir. HS kodu, muafiyet sınırları ve kaydı kontrol edin.'],
}
for c,v in UI.items(): assert len(v)==len(KEYS),(c,len(v))

GEN={c:(UI[c][0],UI[c][1]) for c,_ in LANGS}
def url_for(code): return 'https://toolingua.com/'+(dict(LANGS)[code]+'/' if dict(LANGS)[code] else '')+SLUG+'/'
def hreflangs():
    s=''.join(f'<link rel="alternate" hreflang="{c}" href="{url_for(c)}" />\n' for c,_ in LANGS)
    return s+f'<link rel="alternate" hreflang="x-default" href="{url_for("en")}" />\n'
# reuse CSS + core lang JS + nav JS from an existing tool page
tmpl=open(BASE+'/percentage-calculator/index.html').read()
CSS=re.search(r'<style>(.*?)</style>',tmpl,re.S).group(1)
NAV_JS=re.search(r'<script>\(function\(\)\{var CODE=.*?</script>',tmpl,re.S).group(0)
CORE_JS=re.search(r'(const LANGS=.*?speechSynthesis\.speak\(u\);return true;\})',tmpl,re.S).group(1)
CORE_JS=re.sub(r'const I18N=\{.*?\};\n','',CORE_JS,count=1,flags=re.S)
# existing slugs for more-tools nav (from calculators page)
calc=open(BASE+'/calculators.html').read()
ALL_SLUGS=sorted(set(re.findall(r'href="\./([a-z0-9-]+)/"',calc)))
def tool_name(code,slug):
    # read h1 from existing localized page if present
    path=dict(LANGS)[code]
    p=f"{BASE}/{path}/{slug}/index.html" if path else f"{BASE}/{slug}/index.html"
    if os.path.exists(p):
        m=re.search(r'<h1>(.*?)</h1>',open(p).read(),re.S)
        if m: return html.unescape(m.group(1))
    return slug.replace('-',' ').title()

BODY='''
<section class="calc"><h2 data-i18n="tourist"></h2>
<div class="grid">
<label class="f"><span data-i18n="country"></span><select id="cCountry"></select></label>
<label class="f"><span data-i18n="price"></span><input type="number" id="cPrice" value="100" step="any" min="0"></label>
<label class="f"><span data-i18n="taxRate"></span><input type="number" id="cRate" step="any" min="0"></label>
<label class="f"><span data-i18n="tip"></span><input type="number" id="cTip" step="any" min="0"></label>
<label class="f"><span data-i18n="people"></span><input type="number" id="cPeople" value="1" step="1" min="1"></label>
<label class="f"><span>&nbsp;</span><span class="speed-toggle"><button type="button" id="btnPre" class="on" data-i18n="pre"></button><button type="button" id="btnInc" data-i18n="inc"></button></span></label>
</div>
<div class="btnrow" id="tipQuick"></div>
<p class="muted" id="cNote"></p>
<div class="result" id="cOut"></div></section>

<section class="calc"><h2 data-i18n="us"></h2>
<div class="grid">
<label class="f"><span data-i18n="state"></span><select id="uState"></select></label>
<label class="f"><span data-i18n="price"></span><input type="number" id="uPrice" value="100" step="any" min="0"></label>
<label class="f"><span data-i18n="tip"></span><input type="number" id="uTip" value="18" step="any" min="0"></label>
<label class="f"><span>&nbsp;</span><label class="chk"><input type="checkbox" id="uLocal" checked> <span data-i18n="inclLocal"></span></label></label>
</div>
<div class="btnrow" id="uQuick"></div>
<p class="muted" id="uNote"></p>
<div class="result" id="uOut"></div>
<div class="scrollx"><table id="uTable"></table></div></section>

<section class="calc"><h2 data-i18n="seller"></h2>
<div class="grid">
<label class="f"><span data-i18n="dest"></span><select id="sCountry"></select></label>
<label class="f"><span data-i18n="price"></span><input type="number" id="sPrice" value="50" step="any" min="0"></label>
<label class="f"><span data-i18n="ship"></span><input type="number" id="sShip" value="10" step="any" min="0"></label>
<label class="f"><span data-i18n="duty"></span><input type="number" id="sDuty" value="0" step="any" min="0"></label>
<label class="f"><span data-i18n="taxRate"></span><input type="number" id="sRate" step="any" min="0"></label>
</div>
<p class="muted" id="sNote"></p>
<div class="result" id="sOut"></div></section>
<p class="muted" data-i18n="dataNote"></p>
'''
JS='''
const COUNTRIES=__COUNTRIES__;
const STATES=__STATES__;
let incTax=false;
const $=id=>document.getElementById(id);
const fmt=n=>(Math.round(n*100)/100).toLocaleString(undefined,{minimumFractionDigits:2,maximumFractionDigits:2});
function cname(iso){try{return new Intl.DisplayNames([curLang],{type:'region'}).of(iso)||iso;}catch(e){return iso;}}
function fillCountries(sel,def){const cur=sel.value||def;sel.innerHTML='';COUNTRIES.map(c=>[cname(c[0]),c]).sort((a,b)=>a[0].localeCompare(b[0],curLang)).forEach(([n,c])=>{const o=document.createElement('option');o.value=c[0];o.textContent=n+(c[1]===null?'':' — '+c[1]+'%');sel.appendChild(o);});sel.value=cur;}
function getC(iso){return COUNTRIES.find(c=>c[0]===iso)||COUNTRIES[0];}
function noteText(c){return t(c[3]==='none'?'noteNone':c[3]==='multi'?'noteMulti':c[3]==='incl'?'noteIncl':c[3]==='notip'?'noteNotip':'noteStd');}
function calcCountry(){const c=getC($('cCountry').value);const price=parseFloat($('cPrice').value)||0;const rate=parseFloat($('cRate').value)||0;const tipP=parseFloat($('cTip').value)||0;const people=Math.max(1,parseFloat($('cPeople').value)||1);
 const sub=incTax?price/(1+rate/100):price;const tax=sub*rate/100;const tip=sub*tipP/100;const total=sub+tax+tip;
 $('cNote').textContent=cname(c[0])+' · '+(c[1]===null?'—':c[1]+'%')+' · '+noteText(c);
 $('cOut').innerHTML=t('subtotal')+': '+fmt(sub)+'<br>'+t('tax')+' ('+rate+'%): '+fmt(tax)+'<br>'+t('tipAmt')+' ('+tipP+'%): '+fmt(tip)+'<br><b>'+t('total')+': '+fmt(total)+'</b>'+(people>1?'<br>'+t('per')+': '+fmt(total/people):'');}
function onCountry(){const c=getC($('cCountry').value);if(c[0]==='US'){$('uState').scrollIntoView({behavior:'smooth'});} $('cRate').value=c[1]===null?0:c[1];$('cTip').value=c[2];calcCountry();}
function calcUS(){const s=STATES[+$('uState').value];const price=parseFloat($('uPrice').value)||0;const tipP=parseFloat($('uTip').value)||0;const local=$('uLocal').checked?s[2]:0;const rate=s[1]+local;const tax=price*rate/100;const tip=price*tipP/100;
 $('uNote').textContent=s[0]+' · '+t('stateRate')+' '+s[1]+'% · '+t('avgLocal')+' '+s[2]+'% · '+t('combined')+' '+(Math.round((s[1]+s[2])*100)/100)+'%';
 $('uOut').innerHTML=t('subtotal')+': '+fmt(price)+'<br>'+t('tax')+' ('+(Math.round(rate*100)/100)+'%): '+fmt(tax)+'<br>'+t('tipAmt')+' ('+tipP+'%): '+fmt(tip)+'<br><b>'+t('total')+': '+fmt(price+tax+tip)+'</b>';}
function calcSeller(){const c=getC($('sCountry').value);const price=parseFloat($('sPrice').value)||0;const ship=parseFloat($('sShip').value)||0;const dutyP=parseFloat($('sDuty').value)||0;const rate=parseFloat($('sRate').value)||0;
 const duty=(price+ship)*dutyP/100;const vat=(price+ship+duty)*rate/100;const total=price+ship+duty+vat;
 $('sNote').textContent=cname(c[0])+' · '+(c[1]===null?'—':c[1]+'%')+' · '+noteText(c);
 $('sOut').innerHTML=t('price')+': '+fmt(price)+'<br>'+t('ship')+': '+fmt(ship)+'<br>'+t('duty')+': '+fmt(duty)+'<br>'+t('tax')+' ('+rate+'%): '+fmt(vat)+'<br>'+t('landed')+': '+fmt(duty+vat)+'<br><b>'+t('buyer')+': '+fmt(total)+'</b>';}
function onSeller(){const c=getC($('sCountry').value);$('sRate').value=c[1]===null?0:c[1];calcSeller();}
function quick(el,vals,fn){el.innerHTML='';vals.forEach(v=>{const b=document.createElement('button');b.type='button';b.className='ghost';b.textContent=v+'%';b.onclick=()=>fn(v);el.appendChild(b);});}
function buildTable(){$('uTable').innerHTML='<tr><th>'+t('state')+'</th><th>'+t('stateRate')+'</th><th>'+t('avgLocal')+'</th><th>'+t('combined')+'</th></tr>'+STATES.map(s=>'<tr><td>'+s[0]+'</td><td>'+s[1]+'%</td><td>'+s[2]+'%</td><td>'+(Math.round((s[1]+s[2])*100)/100)+'%</td></tr>').join('');}
function initTax(){fillCountries($('cCountry'),'JP');fillCountries($('sCountry'),'DE');
 const us=$('uState');const cur=us.value;us.innerHTML='';STATES.forEach((s,i)=>{const o=document.createElement('option');o.value=i;o.textContent=s[0]+' — '+s[1]+'%';us.appendChild(o);});us.value=cur||'4';
 quick($('tipQuick'),[0,5,10,15,18,20],v=>{$('cTip').value=v;calcCountry();});
 quick($('uQuick'),[15,18,20,25],v=>{$('uTip').value=v;calcUS();});
 buildTable();calcCountry();calcUS();calcSeller();}
$('cCountry').addEventListener('change',onCountry);
$('sCountry').addEventListener('change',onSeller);
['cPrice','cRate','cTip','cPeople'].forEach(id=>$(id).addEventListener('input',calcCountry));
['uPrice','uTip'].forEach(id=>$(id).addEventListener('input',calcUS));
$('uState').addEventListener('change',calcUS);$('uLocal').addEventListener('change',calcUS);
['sPrice','sShip','sDuty','sRate'].forEach(id=>$(id).addEventListener('input',calcSeller));
$('btnPre').onclick=()=>{incTax=false;$('btnPre').classList.add('on');$('btnInc').classList.remove('on');calcCountry();};
$('btnInc').onclick=()=>{incTax=true;$('btnInc').classList.add('on');$('btnPre').classList.remove('on');calcCountry();};
window.__onLang=function(){initTax();};
initTax();
'''.replace('__COUNTRIES__',json.dumps(COUNTRIES)).replace('__STATES__',json.dumps(STATES))

for code,path in LANGS:
    name=NAMES[code]; u=dict(zip(KEYS,UI[code]))
    sub=u['seo1'].split('.')[0]+'.'
    title=f"{name} | Toolingua"
    meta=(u['seo1']+' '+u['dataNote'])[:300]
    i18n={c:dict(zip(KEYS,UI[c])) for c,_ in LANGS}
    # CORE_JS expects backPractice/moreTools keys
    for c in i18n: i18n[c]['backPractice']=i18n[c]['back']; i18n[c]['moreTools']=i18n[c]['more']
    nav=''.join(f'<a href="../{s}/">{html.escape(tool_name(code,s))}</a>' for s in ALL_SLUGS if s!=SLUG)
    up='../../' if path else '../'
    seo=f"<h2>{html.escape(u['how'])}</h2><p>{html.escape(u['seo1'])}</p><p>{html.escape(u['seo2'])}</p><p>{html.escape(u['seo3'])}</p>"
    ld=json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":name,"applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"inLanguage":[c for c,_ in LANGS],"url":url_for(code)},ensure_ascii=False)
    nav_js=NAV_JS.replace('CODE="en"',f'CODE="{code}"').replace('SLUG="percentage-calculator"',f'SLUG="{SLUG}"')
    page=f'''<!doctype html>
<html lang="{code}" dir="{'rtl' if code=='ar' else 'ltr'}">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="color-scheme" content="light dark" />
<link rel="icon" href="data:," />
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(meta,quote=True)}" />
<meta property="og:type" content="website" />
<meta property="og:title" content="{html.escape(title,quote=True)}" />
<meta property="og:description" content="{html.escape(meta,quote=True)}" />
<meta name="twitter:card" content="summary" />
<link rel="canonical" href="{url_for(code)}" />
{hreflangs()}<script type="application/ld+json">{ld}</script>
<style>{CSS}</style></head>
<body>
<div class="wrap">
<header>
<h1>{html.escape(name)}</h1>
<p class="sub">{html.escape(sub)}</p>
<div class="langbar">
<select id="langSel" aria-label="Language"></select>
<a href="{up}" data-i18n="backPractice" style="color:var(--blue-deep)"></a>
</div>
</header>
{BODY}
<section class="calc" lang="{code}">
{seo}
</section>
<h2 style="text-align:center" data-i18n="moreTools"></h2>
<nav class="toc" aria-label="More tools">{nav}</nav>
<footer><a href="{up}">French Listening Practice</a> · <a href="{up}calculators.html">All Calculators</a> · <a href="{up}privacy.html">Privacy</a> · <a href="{up}about.html">About</a></footer>
</div>
<script>
const I18N={json.dumps(i18n,ensure_ascii=False)};
{CORE_JS}
</script>
<script>
{JS}
</script>
{nav_js}
</body>
</html>
'''
    out=f'{BASE}/{path}/{SLUG}' if path else f'{BASE}/{SLUG}'
    os.makedirs(out,exist_ok=True); open(out+'/index.html','w').write(page)
print('pages done')

# --- shared listings (idempotent; preserves other batches) ---
idx=open(BASE+'/index.html').read()
if SLUG not in idx:
    m=re.search(r'All free tools \((\d+)\)',idx)
    if m: idx=idx.replace(m.group(0),f'All free tools ({int(m.group(1))+1})')
    idx=idx.replace('</div></details>',f' · <a href="./{SLUG}/">{html.escape(NAMES["en"])}</a></div></details>',1)
    open(BASE+'/index.html','w').write(idx); print('homepage +1')
for code,path in LANGS:
    p=f'{BASE}/{path}/calculators.html' if path else BASE+'/calculators.html'
    page=open(p).read()
    if SLUG not in page:
        link=f'<a href="./{SLUG}/">{html.escape(NAMES[code])}</a>'
        page,n=re.subn(r'(<nav class="toc" aria-label="Calculator pages">.*?)</nav>',lambda m:m.group(1)+link+'</nav>',page,count=1,flags=re.S)
        assert n==1,p; open(p,'w').write(page)
    if path:
        p2=f'{BASE}/{path}/index.html'; page=open(p2).read()
        if SLUG not in page:
            link=f'<a href="./{SLUG}/">{html.escape(NAMES[code])}</a>'
            page,n=re.subn(r'(<nav class="toc" aria-label="Tools">.*?)</nav>',lambda m:m.group(1)+link+'</nav>',page,count=1,flags=re.S)
            if n==1: open(p2,'w').write(page)
print('calculators/landings updated')
total=0
for code,path in LANGS:
    p=f'{BASE}/sitemap-{path or "en"}.xml'; sm=open(p).read()
    if SLUG not in sm:
        sm=sm.replace('</urlset>',f'  <url><loc>{url_for(code)}</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>')
        open(p,'w').write(sm)
    total+=sm.count('<loc>')
smi=open(BASE+'/sitemap.xml').read()
smi=re.sub(r'<lastmod>[^<]*</lastmod>',f'<lastmod>{TODAY}</lastmod>',smi)
open(BASE+'/sitemap.xml','w').write(smi)
print('sitemap total',total)
# i18n json entries
for code,path in LANGS:
    fn='source.json' if code=='en' else code+'.json'
    p=ROOT+'/i18n/'+fn
    if not os.path.exists(p): continue
    d=json.load(open(p)); u=dict(zip(KEYS,UI[code]))
    d.setdefault('tools',{})[SLUG]=dict(title=f"{NAMES[code]} | Toolingua",meta=(u['seo1']+' '+u['dataNote'])[:300],h1=NAMES[code],sub=u['seo1'].split('.')[0]+'.',seo_html=f"<h2>{u['how']}</h2><p>{u['seo1']}</p><p>{u['seo2']}</p><p>{u['seo3']}</p>")
    json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
print('i18n json updated')
