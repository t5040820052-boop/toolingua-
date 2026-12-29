#!/usr/bin/env python3
# Batch 7 (2026-12-29): Financial statement red-flag checker x16 languages.
# Beneish M-Score + cash quality + non-financial footprint + governance flags + Benford.
# Auto mode: Taiwan stock code -> FinMind client-side fetch (visitor's browser,
# optional visitor's own token) -> TTM vs prior TTM. Manual mode always available.
import re
_src = open('/home/hatch/workspace/toolingua-repo/i18n/add_batch4.py').read()
_src = _src.replace("TODAY = '2026-12-23'", "TODAY = '2026-12-29'")
exec(_src.split('TOOLS = []')[0])
exec(re.search(r"(def fld\(.*?\n\n)TOOLS\.append", _src, re.S).group(1))

CODES = ['en','zh-Hant','fr','de','es','pt','it','nl','ja','ko','zh-Hans','ar','hi','ru','id','tr']
def L(*vals):
    assert len(vals) == 16, vals
    return dict(zip(CODES, vals))

LABELS.update({
 'autoTitle': L('Automatic check — Taiwan listed / OTC stocks','全自動檢查 — 台灣上市櫃股票','Contrôle automatique — actions taïwanaises','Automatische Prüfung — Taiwan-Aktien','Control automático — acciones de Taiwán','Verificação automática — ações de Taiwan','Controllo automatico — azioni Taiwan','Automatische controle — Taiwan-aandelen','自動チェック — 台湾上場・店頭株','자동 검사 — 대만 상장·OTC 주식','全自动检查 — 台湾上市柜股票','فحص تلقائي — أسهم تايوان','स्वचालित जाँच — ताइवान शेयर','Автопроверка — акции Тайваня','Cek otomatis — saham Taiwan','Otomatik kontrol — Tayvan hisseleri'),
 'stockCode': L('Stock code (e.g. 2330)','股票代號（例如 2330）','Code boursier (ex. 2330)','Aktienkürzel (z. B. 2330)','Código bursátil (ej. 2330)','Código da ação (ex. 2330)','Codice azionario (es. 2330)','Aandelencode (bijv. 2330)','銘柄コード（例 2330）','종목 코드(예: 2330)','股票代码（例如 2330）','رمز السهم (مثال 2330)','स्टॉक कोड (जैसे 2330)','Код акции (напр. 2330)','Kode saham (mis. 2330)','Hisse kodu (örn. 2330)'),
 'fetchBtn': L('Fetch & check automatically','自動抓財報並檢查','Récupérer et vérifier','Abrufen & prüfen','Obtener y comprobar','Buscar e verificar','Recupera e verifica','Ophalen & controleren','自動取得してチェック','자동 조회 및 검사','自动抓财报并检查','جلب وفحص تلقائيًا','स्वतः लाएँ और जाँचें','Загрузить и проверить','Ambil & cek otomatis','Otomatik getir ve kontrol et'),
 'tokenLabel': L('Your FinMind token (optional)','你的 FinMind token（選填）','Votre jeton FinMind (optionnel)','Ihr FinMind-Token (optional)','Tu token FinMind (opcional)','Seu token FinMind (opcional)','Token FinMind (facoltativo)','Je FinMind-token (optioneel)','FinMind トークン（任意）','FinMind 토큰(선택)','你的 FinMind token（选填）','رمز FinMind الخاص بك (اختياري)','आपका FinMind टोकन (वैकल्पिक)','Ваш токен FinMind (необязательно)','Token FinMind Anda (opsional)','FinMind tokenınız (isteğe bağlı)'),
 'autoNote': L('Data is fetched in your browser from FinMind (Taiwan financial statements) and scored as latest 12 months vs previous 12 months. Nothing is uploaded to Toolingua. Financial companies (banks, insurers) are not suitable for this model.','資料由你的瀏覽器向 FinMind 抓取台灣財報，以最近 12 個月對比前 12 個月計算，不會上傳到 Toolingua。金融業（銀行、保險）不適用此模型。','Les données sont récupérées dans votre navigateur via FinMind et comparées sur 12 mois. Rien n’est envoyé à Toolingua.','Die Daten werden in Ihrem Browser von FinMind geladen (letzte 12 Monate vs. vorherige 12). Nichts wird hochgeladen.','Los datos se obtienen en tu navegador desde FinMind (últimos 12 meses vs. anteriores). Nada se sube a Toolingua.','Os dados são buscados no seu navegador via FinMind (últimos 12 meses vs. anteriores). Nada é enviado ao Toolingua.','I dati sono recuperati nel browser da FinMind (ultimi 12 mesi vs precedenti). Nulla viene caricato.','Gegevens worden in je browser opgehaald via FinMind (laatste 12 maanden vs vorige). Niets wordt geüpload.','データはブラウザから FinMind を取得し、直近12か月と前12か月を比較します。Toolingua へ送信されません。','데이터는 브라우저에서 FinMind로 조회하며 최근 12개월과 이전 12개월을 비교합니다.','数据由你的浏览器向 FinMind 抓取，以最近 12 个月对比前 12 个月计算，不会上传。','تُجلب البيانات في متصفحك من FinMind وتُقارن آخر 12 شهرًا بالسابقة.','डेटा आपके ब्राउज़र में FinMind से लिया जाता है (पिछले 12 माह बनाम उससे पहले के 12 माह)।','Данные загружаются в браузере из FinMind: последние 12 месяцев против предыдущих 12.','Data diambil di browser Anda dari FinMind: 12 bulan terakhir vs 12 bulan sebelumnya.','Veriler tarayıcınızda FinMind’den alınır: son 12 ay, önceki 12 ay ile karşılaştırılır.'),
 'manualTitle': L('Financial data (auto-filled, or type your own)','財報數字（自動填入，也可手動輸入）','Données financières (auto ou manuelles)','Finanzdaten (auto oder manuell)','Datos financieros (auto o manual)','Dados financeiros (auto ou manual)','Dati finanziari (auto o manuali)','Financiële gegevens (auto of handmatig)','財務データ（自動入力・手入力可）','재무 데이터(자동 입력 또는 직접 입력)','财报数字（自动填入，也可手动输入）','البيانات المالية (تلقائي أو يدوي)','वित्तीय डेटा (स्वतः या मैन्युअल)','Финансовые данные (авто или вручную)','Data keuangan (otomatis atau manual)','Finansal veriler (otomatik veya manuel)'),
 'curPeriod': L('Current','本期','Actuel','Aktuell','Actual','Atual','Attuale','Huidig','当期','당기','本期','الحالي','वर्तमान','Текущий','Saat ini','Güncel'),
 'prevPeriod': L('Previous','上期','Précédent','Vorherig','Anterior','Anterior','Precedente','Vorig','前期','전기','上期','السابق','पिछला','Предыдущий','Sebelumnya','Önceki'),
 'sampleBtn': L('Load suspicious sample','載入可疑公司範例','Charger un exemple suspect','Verdächtiges Beispiel laden','Cargar ejemplo sospechoso','Carregar exemplo suspeito','Carica esempio sospetto','Verdacht voorbeeld laden','疑わしい例を読み込む','의심 사례 불러오기','载入可疑公司范例','تحميل مثال مشبوه','संदिग्ध उदाहरण लोड करें','Загрузить подозрительный пример','Muat contoh mencurigakan','Şüpheli örneği yükle'),
 'rev': L('Revenue','營業收入','Chiffre d’affaires','Umsatz','Ingresos','Receita','Ricavi','Omzet','売上高','매출액','营业收入','الإيرادات','आय','Выручка','Pendapatan','Hasılat'),
 'cogs': L('Cost of goods sold','營業成本','Coût des ventes','Umsatzkosten','Costo de ventas','Custo das mercadorias','Costo del venduto','Kostprijs van de omzet','売上原価','매출원가','营业成本','تكلفة المبيعات','बिक्री की लागत','Себестоимость','Harga pokok penjualan','Satışların maliyeti'),
 'rec': L('Receivables (notes + accounts)','應收票據及帳款','Créances clients','Forderungen','Cuentas por cobrar','Contas a receber','Crediti commerciali','Vorderingen','受取手形・売掛金','매출채권','应收票据及账款','الذمم المدينة','प्राप्य खाते','Дебиторская задолженность','Piutang usaha','Alacaklar'),
 'inv': L('Inventory','存貨','Stocks','Vorräte','Inventario','Estoque','Magazzino','Voorraad','棚卸資産','재고자산','存货','المخزون','इन्वेंटरी','Запасы','Persediaan','Stoklar'),
 'ca': L('Current assets','流動資產合計','Actifs courants','Umlaufvermögen','Activos corrientes','Ativo circulante','Attività correnti','Vlottende activa','流動資産合計','유동자산','流动资产合计','الأصول المتداولة','चालू परिसंपत्तियाँ','Оборотные активы','Aset lancar','Dönen varlıklar'),
 'cash': L('Cash & equivalents','現金及約當現金','Trésorerie','Zahlungsmittel','Efectivo','Caixa','Liquidità','Geldmiddelen','現金及び現金同等物','현금및현금성자산','现金及约当现金','النقد','नकद','Денежные средства','Kas','Nakit'),
 'ppe': L('Property, plant & equipment','不動產、廠房及設備','Immobilisations corporelles','Sachanlagen','Propiedad, planta y equipo','Imobilizado','Immobili, impianti e macchinari','Materiële vaste activa','有形固定資産','유형자산','不动产、厂房及设备','الممتلكات والمعدات','संपत्ति, संयंत्र और उपकरण','Основные средства','Aset tetap','Maddi duran varlıklar'),
 'ta': L('Total assets','資產總計','Total des actifs','Gesamtvermögen','Activos totales','Ativos totais','Totale attività','Totale activa','資産合計','자산총계','资产总计','إجمالي الأصول','कुल परिसंपत्तियाँ','Итого активы','Total aset','Toplam varlıklar'),
 'cl': L('Current liabilities','流動負債合計','Passifs courants','Kurzfristige Verbindlichkeiten','Pasivos corrientes','Passivo circulante','Passività correnti','Kortlopende schulden','流動負債合計','유동부채','流动负债合计','الخصوم المتداولة','चालू देनदारियाँ','Краткосрочные обязательства','Liabilitas jangka pendek','Kısa vadeli yükümlülükler'),
 'ncl': L('Non-current liabilities','非流動負債合計','Passifs non courants','Langfristige Verbindlichkeiten','Pasivos no corrientes','Passivo não circulante','Passività non correnti','Langlopende schulden','固定負債合計','비유동부채','非流动负债合计','الخصوم غير المتداولة','गैर-चालू देनदारियाँ','Долгосрочные обязательства','Liabilitas jangka panjang','Uzun vadeli yükümlülükler'),
 'sga': L('Operating expenses (SG&A + R&D)','營業費用（推銷+管理+研發）','Charges d’exploitation','Betriebsaufwand','Gastos operativos','Despesas operacionais','Costi operativi','Bedrijfskosten','営業費用','영업비용','营业费用','المصروفات التشغيلية','परिचालन व्यय','Операционные расходы','Beban operasional','Faaliyet giderleri'),
 'dep': L('Depreciation','折舊費用','Amortissement','Abschreibung','Depreciación','Depreciação','Ammortamento','Afschrijving','減価償却費','감가상각비','折旧费用','الإهلاك','मूल्यह्रास','Амортизация','Penyusutan','Amortisman'),
 'ni': L('Net income','本期淨利','Résultat net','Nettogewinn','Beneficio neto','Lucro líquido','Utile netto','Nettowinst','当期純利益','당기순이익','本期净利','صافي الدخل','शुद्ध आय','Чистая прибыль','Laba bersih','Net kâr'),
 'cfo': L('Operating cash flow','營業活動現金流量','Flux de trésorerie d’exploitation','Operativer Cashflow','Flujo de caja operativo','Fluxo de caixa operacional','Flusso di cassa operativo','Operationele kasstroom','営業キャッシュフロー','영업활동현금흐름','营业活动现金流量','التدفق النقدي التشغيلي','परिचालन नकदी प्रवाह','Операционный денежный поток','Arus kas operasi','Faaliyet nakit akışı'),
 'otherRec': L('Other receivables','其他應收款','Autres créances','Sonstige Forderungen','Otras cuentas por cobrar','Outros recebíveis','Altri crediti','Overige vorderingen','その他の未収金','기타수취채권','其他应收款','ذمم أخرى','अन्य प्राप्य','Прочая дебиторская задолженность','Piutang lain-lain','Diğer alacaklar'),
 'prepay': L('Prepayments','預付款項','Charges payées d’avance','Vorauszahlungen','Pagos anticipados','Pagamentos antecipados','Pagamenti anticipati','Vooruitbetalingen','前払金','선급금','预付款项','مدفوعات مقدمة','पूर्व भुगतान','Предоплаты','Pembayaran di muka','Ön ödemeler'),
 'contract': L('Contract assets','合約資產','Actifs sur contrats','Vertragsvermögenswerte','Activos por contrato','Ativos de contrato','Attività contrattuali','Contractactiva','契約資産','계약자산','合约资产','أصول العقود','अनुबंध परिसंपत्तियाँ','Контрактные активы','Aset kontrak','Sözleşme varlıkları'),
 'relatedSales': L('Related-party sales','關係人銷貨收入','Ventes aux parties liées','Umsatz mit verbundenen Unternehmen','Ventas a partes relacionadas','Vendas a partes relacionadas','Vendite a parti correlate','Verkoop aan verbonden partijen','関連当事者への売上','특수관계자 매출','关系人销货收入','مبيعات للأطراف ذات العلاقة','संबंधित पक्ष बिक्री','Продажи связанным сторонам','Penjualan pihak berelasi','İlişkili taraf satışları'),
 'footTitle': L('Non-financial footprint (growth % vs last year)','非財務足跡（與去年相比成長 %）','Empreinte non financière (croissance %)','Nicht-finanzielle Spuren (Wachstum %)','Huella no financiera (crecimiento %)','Pegada não financeira (crescimento %)','Impronta non finanziaria (crescita %)','Niet-financiële voetafdruk (groei %)','非財務フットプリント（前年比 %）','비재무 발자국(전년 대비 %)','非财务足迹（与去年相比成长 %）','البصمة غير المالية (النمو %)','गैर-वित्तीय पदचिह्न (वृद्धि %)','Нефинансовый след (рост %)','Jejak non-keuangan (pertumbuhan %)','Finansal olmayan iz (büyüme %)'),
 'empGrowth': L('Employees growth %','員工人數成長 %','Croissance des employés %','Mitarbeiterwachstum %','Crecimiento de empleados %','Crescimento de funcionários %','Crescita dipendenti %','Groei werknemers %','従業員数成長 %','직원 수 성장 %','员工人数成长 %','نمو الموظفين %','कर्मचारी वृद्धि %','Рост сотрудников %','Pertumbuhan karyawan %','Çalışan büyümesi %'),
 'elecGrowth': L('Electricity use growth %','用電量成長 %','Croissance de l’électricité %','Stromverbrauchswachstum %','Crecimiento de electricidad %','Crescimento de eletricidade %','Crescita elettricità %','Groei elektriciteitsverbruik %','電力使用量成長 %','전력 사용 성장 %','用电量成长 %','نمو الكهرباء %','बिजली उपयोग वृद्धि %','Рост потребления электроэнергии %','Pertumbuhan listrik %','Elektrik kullanımı büyümesi %'),
 'storeGrowth': L('Stores / capacity growth %','門市／產能成長 %','Croissance magasins/capacité %','Filial-/Kapazitätswachstum %','Crecimiento tiendas/capacidad %','Crescimento lojas/capacidade %','Crescita negozi/capacità %','Groei winkels/capaciteit %','店舗・生産能力成長 %','매장/생산능력 성장 %','门市／产能成长 %','نمو المتاجر/الطاقة %','स्टोर/क्षमता वृद्धि %','Рост магазинов/мощностей %','Pertumbuhan toko/kapasitas %','Mağaza/kapasite büyümesi %'),
 'searchGrowth': L('Product search growth % (Google Trends)','產品搜尋量成長 %（Google Trends）','Croissance des recherches produit %','Produkt-Suchwachstum %','Crecimiento de búsquedas %','Crescimento de buscas %','Crescita ricerche prodotto %','Groei productzoekopdrachten %','製品検索量成長 %','제품 검색량 성장 %','产品搜寻量成长 %','نمو بحث المنتج %','उत्पाद खोज वृद्धि %','Рост поиска продукта %','Pertumbuhan pencarian produk %','Ürün arama büyümesi %'),
 'jobGrowth': L('Job postings growth %','招聘職缺成長 %','Croissance des offres d’emploi %','Stellenanzeigenwachstum %','Crecimiento de ofertas de empleo %','Crescimento de vagas %','Crescita offerte di lavoro %','Groei vacatures %','求人数成長 %','채용 공고 성장 %','招聘职缺成长 %','نمو إعلانات الوظائف %','नौकरी पोस्टिंग वृद्धि %','Рост вакансий %','Pertumbuhan lowongan %','İş ilanı büyümesi %'),
 'govTitle': L('Governance red flags (tick if present)','治理紅旗（有就勾選）','Signaux de gouvernance','Governance-Warnsignale','Señales de gobernanza','Sinais de governança','Segnali di governance','Governance-waarschuwingen','ガバナンスの危険信号','지배구조 위험 신호','治理红旗（有就勾选）','إشارات حوكمة','शासन लाल झंडे','Управленческие красные флаги','Tanda bahaya tata kelola','Yönetişim kırmızı bayrakları'),
 'gov1': L('Auditor changed unexpectedly','會計師異常更換','Changement d’auditeur inattendu','Unerwarteter Prüferwechsel','Cambio inesperado de auditor','Troca inesperada de auditor','Cambio revisore inatteso','Onverwachte accountantswissel','監査人の予期せぬ交代','감사인 예상 외 교체','会计师异常更换','تغيير مدقق غير متوقع','लेखा परीक्षक का अप्रत्याशित बदलाव','Неожиданная смена аудитора','Auditor berganti tak terduga','Denetçi beklenmedik değişti'),
 'gov2': L('CFO / chief accountant resigned','財務長／主辦會計離職','Directeur financier démissionnaire','Finanzchef zurückgetreten','Renuncia del director financiero','Saída do diretor financeiro','Dimissioni del CFO','CFO vertrokken','CFO・経理責任者の退職','CFO/회계책임자 사임','财务长／主办会计离职','استقالة المدير المالي','CFO का इस्तीफ़ा','Уход финансового директора','CFO mengundurkan diri','CFO istifa etti'),
 'gov3': L('Statements restated or filed late','財報更正／重編／延遲申報','États retraités ou en retard','Abschluss korrigiert/verspätet','Estados reformulados o tardíos','Demonstrações reapresentadas/atrasadas','Bilancio rettificato/in ritardo','Jaarrekening herzien/laat','財務諸表の訂正・遅延','재무제표 정정/지연 제출','财报更正／重编／延迟申报','إعادة إصدار أو تأخير','वित्तीय विवरण संशोधित/देरी','Пересмотр или задержка отчётности','Laporan direstatement/terlambat','Finansal tablolar düzeltildi/gecikti'),
 'gov4': L('Qualified opinion / going-concern doubt','保留意見／繼續經營疑慮','Opinion avec réserve / continuité douteuse','Eingeschränktes Testat / Fortführung zweifelhaft','Opinión calificada / empresa en marcha','Opinião qualificada / continuidade','Giudizio con rilievi / continuità','Verklaring met beperking / continuïteit','限定付意見・継続企業疑義','한정의견/계속기업 불확실성','保留意见／继续经营疑虑','رأي متحفظ / شك الاستمرارية','योग्य राय / चालू व्यवसाय संदेह','Оговорка / сомнение в непрерывности','Opini wajar dengan pengecualian','Şartlı görüş / süreklilik şüphesi'),
 'gov5': L('Directors pledged >50% of shares','董監持股質押 >50%','Administrateurs ont nanti >50 %','Vorstand verpfändete >50 %','Directores pignoraron >50 %','Diretores penhoraram >50 %','Amministratori hanno pegnato >50 %','Bestuurders verpandden >50 %','取締役が株式50%超を担保','이사 지분 담보 >50%','董监持股质押 >50%','رهن المديرين >50٪','निदेशकों ने >50% गिरवी रखे','Директора заложили >50%','Direksi menggadaikan >50%','Yöneticiler %50’den fazlasını rehin verdi'),
 'gov6': L('Frequent capital raises, profit not improving','頻繁增資／可轉債，獲利未改善','Levées fréquentes, profit stagnant','Häufige Kapitalerhöhungen ohne Gewinn','Ampliaciones frecuentes sin mejora','Captações frequentes sem melhora','Aumenti frequenti senza utili','Frequente emissies zonder winst','頻繁な増資、利益改善なし','잦은 증자, 이익 개선 없음','频繁增资／可转债，获利未改善','زيادات رأس مال متكررة دون تحسن','बार-बार पूंजी जुटाना, लाभ नहीं','Частые допэмиссии без прибыли','Sering rights issue, laba tak membaik','Sık sermaye artırımı, kâr iyileşmiyor'),
 'gov7': L('Large related-party deals, vague pricing','重大關係人交易且定價含糊','Transactions liées opaques','Undurchsichtige Nahestehenden-Geschäfte','Operaciones vinculadas opacas','Transações com partes relacionadas opacas','Operazioni correlate opache','Ondoorzichtige verbonden transacties','関連当事者取引が大きく価格不透明','특수관계자 거래 크고 가격 불투명','重大关系人交易且定价含糊','صفقات أطراف ذات علاقة غامضة','संबंधित पक्ष सौदे अपारदर्शी','Непрозрачные сделки со связанными сторонами','Transaksi berelasi besar, harga kabur','İlişkili taraf işlemleri şeffaf değil'),
 'gov8': L('Tax-haven subsidiaries with large flows','租稅天堂子公司交易金額大','Filiales en paradis fiscaux, gros flux','Steueroasen-Tochter mit großen Strömen','Filiales en paraísos fiscales','Subsidiárias em paraísos fiscais','Controllate in paradisi fiscali','Belastingparadijs-dochter, grote stromen','タックスヘイブン子会社の大口取引','조세피난처 자회사 대규모 거래','租税天堂子公司交易金额大','شركات في ملاذات ضريبية','टैक्स हेवन सहायक कंपनियाँ','Дочерние компании в офшорах','Anak perusahaan tax haven','Vergi cenneti iştirakleri'),
 'benfordTitle': L('Benford check (paste 300+ raw amounts)','班佛檢查（貼上 300 筆以上原始金額）','Test de Benford (300+ montants)','Benford-Test (300+ Beträge)','Prueba de Benford (300+ importes)','Teste de Benford (300+ valores)','Test di Benford (300+ importi)','Benford-test (300+ bedragen)','ベンフォード検定（300件以上）','벤포드 검사(300건 이상)','班佛检查（贴上 300 笔以上原始金额）','فحص بنفورد (300+ مبلغ)','बेनफोर्ड जाँच (300+ राशियाँ)','Проверка Бенфорда (300+ сумм)','Cek Benford (300+ nominal)','Benford kontrolü (300+ tutar)'),
 'benfordBtn': L('Run Benford check','執行班佛檢查','Lancer le test','Benford prüfen','Ejecutar Benford','Executar Benford','Esegui Benford','Benford uitvoeren','ベンフォード実行','벤포드 실행','执行班佛检查','تشغيل بنفورد','बेनफोर्ड चलाएँ','Проверить Бенфорда','Jalankan Benford','Benford çalıştır'),
 'resultTitle': L('Result','檢查結果','Résultat','Ergebnis','Resultado','Resultado','Risultato','Resultaat','結果','결과','检查结果','النتيجة','परिणाम','Результат','Hasil','Sonuç'),
 'mscore': L('Beneish M-Score','Beneish M-Score','Score M de Beneish','Beneish M-Score','M-Score de Beneish','M-Score de Beneish','M-Score di Beneish','Beneish M-Score','Beneish Mスコア','Beneish M-Score','Beneish M-Score','درجة Beneish M','Beneish M-Score','Beneish M-Score','Skor M Beneish','Beneish M-Skoru'),
 'finLayer': L('Financial layer','財報層','Couche financière','Finanzebene','Capa financiera','Camada financeira','Livello finanziario','Financiële laag','財務層','재무 층','财报层','الطبقة المالية','वित्तीय परत','Финансовый слой','Lapisan keuangan','Finansal katman'),
 'footLayer': L('Footprint layer','足跡層','Couche empreinte','Spuren-Ebene','Capa huella','Camada pegada','Livello impronta','Voetafdruklaag','フットプリント層','발자국 층','足迹层','طبقة البصمة','पदचिह्न परत','Слой следа','Lapisan jejak','İz katmanı'),
 'govLayer': L('Governance layer','治理層','Couche gouvernance','Governance-Ebene','Capa gobernanza','Camada governança','Livello governance','Governance-laag','ガバナンス層','지배구조 층','治理层','طبقة الحوكمة','शासन परत','Слой управления','Lapisan tata kelola','Yönetişim katmanı'),
 'totalScore': L('Total red-flag score','紅旗總分','Score total','Gesamtwert','Puntuación total','Pontuação total','Punteggio totale','Totale score','合計スコア','총점','红旗总分','النتيجة الإجمالية','कुल स्कोर','Итоговый балл','Skor total','Toplam skor'),
 'verdictLow': L('Low alert — no obvious anomaly (not a guarantee)','低警示 — 未見明顯異常（不保證沒問題）','Alerte faible','Niedrige Warnung','Alerta baja','Alerta baixo','Allerta bassa','Laag alarm','低警戒','낮은 경보','低警示 — 未见明显异常','تنبيه منخفض','कम चेतावनी','Низкий уровень','Peringatan rendah','Düşük uyarı'),
 'verdictMid': L('Medium alert — watch next quarter','中警示 — 列入觀察，下一季追蹤','Alerte moyenne — à surveiller','Mittlere Warnung — beobachten','Alerta media — vigilar','Alerta médio — acompanhar','Allerta media — monitorare','Middel alarm — volgen','中警戒 — 次四半期も確認','중간 경보 — 다음 분기 관찰','中警示 — 列入观察，下一季追踪','تنبيه متوسط','मध्यम चेतावनी','Средний уровень','Peringatan sedang','Orta uyarı'),
 'verdictHigh': L('High alert — find an explanation for every flag','高警示 — 每一項紅旗都要找到合理解釋','Alerte élevée','Hohe Warnung','Alerta alta','Alerta alto','Allerta alta','Hoog alarm','高警戒','높은 경보','高警示 — 每一项红旗都要找到合理解释','تنبيه مرتفع','उच्च चेतावनी','Высокий уровень','Peringatan tinggi','Yüksek uyarı'),
 'verdictTop': L('Priority deep-dive — read notes & related parties','優先深挖 — 逐項讀附註與關係人交易','Priorité — lire les notes','Priorität — Anhang lesen','Prioridad — leer notas','Prioridade — ler notas','Priorità — leggere le note','Prioriteit — lees toelichting','優先調査 — 注記を読む','우선 심층 조사 — 주석 확인','优先深挖 — 逐项读附注与关系人交易','أولوية قصوى','प्राथमिकता गहन जाँच','Приоритетная проверка','Prioritas pendalaman','Öncelikli inceleme'),
 'loading': L('Fetching financial statements…','正在抓取財報…','Récupération des états…','Lade Abschlüsse…','Obteniendo estados…','Buscando demonstrações…','Recupero bilanci…','Ophalen…','財務諸表を取得中…','재무제표 조회 중…','正在抓取财报…','جارٍ الجلب…','वित्तीय विवरण ला रहे हैं…','Загрузка отчётности…','Mengambil laporan…','Finansal tablolar alınıyor…'),
 'fetchFail': L('Automatic fetch failed (code, quota or network). You can type the numbers manually below.','自動抓取失敗（代號、額度或網路問題），可改在下方手動輸入數字。','Échec de récupération. Saisie manuelle possible.','Abruf fehlgeschlagen. Manuelle Eingabe möglich.','Fallo de obtención. Entrada manual disponible.','Falha na busca. Entrada manual disponível.','Recupero fallito. Inserimento manuale possibile.','Ophalen mislukt. Handmatig invoeren kan.','自動取得に失敗。手入力できます。','자동 조회 실패. 직접 입력하세요.','自动抓取失败，可改在下方手动输入数字。','فشل الجلب. الإدخال اليدوي متاح.','स्वतः प्राप्ति विफल। मैन्युअल 입력 संभव।','Загрузка не удалась. Введите вручную.','Gagal mengambil. Input manual tersedia.','Getirme başarısız. Manuel giriş yapın.'),
 'disclaimer': L('A high score means “worth investigating”, not proof of fraud. Growth, mergers and industry swings cause false alarms. Always check the original filings before drawing conclusions.','分數高代表「值得深挖」，不是造假證據。高成長、併購、景氣反轉都會誤報，下結論前務必回到原始財報附註核對。','Un score élevé signifie « à investiguer », pas une preuve de fraude.','Ein hoher Wert heißt „prüfen“, nicht Betrugsbeweis.','Una puntuación alta significa «investigar», no prueba de fraude.','Pontuação alta significa “investigar”, não prova de fraude.','Un punteggio alto significa “da verificare”, non prova di frode.','Een hoge score betekent “onderzoeken”, geen bewijs van fraude.','高スコアは「要調査」であって不正の証明ではありません。','높은 점수는 조사 필요를 뜻하며 사기의 증거가 아닙니다.','分数高代表「值得深挖」，不是造假证据。下结论前务必核对原始财报。','النتيجة المرتفعة تعني التحقيق، لا إثبات الاحتيال.','उच्च स्कोर का अर्थ जाँच है, धोखाधड़ी का प्रमाण नहीं।','Высокий балл — повод проверить, а не доказательство мошенничества.','Skor tinggi berarti perlu diteliti, bukan bukti penipuan.','Yüksek skor araştırma gerekir demektir, dolandırıcılık kanıtı değildir.'),
})

FIELDS = ['rev','cogs','rec','inv','ca','cash','ppe','ta','cl','ncl','sga','dep','ni','cfo','otherRec','prepay','contract','relatedSales']
rows = ''.join(
    f'<tr><td data-i18n="{k}"></td>'
    f'<td><input type="number" step="any" id="f_{k}_c" style="width:100%"></td>'
    f'<td><input type="number" step="any" id="f_{k}_p" style="width:100%"></td></tr>'
    for k in FIELDS)
gov = ''.join(
    f'<label class="chk"><input type="checkbox" class="govchk" data-score="{s}"> <span data-i18n="gov{i}"></span></label>'
    for i, s in enumerate([6,6,8,8,6,5,6,5], 1))
foot = ''.join(
    f'<label class="f"><span data-i18n="{k}"></span><input type="number" step="any" id="foot_{k}"></label>'
    for k in ['empGrowth','elecGrowth','storeGrowth','searchGrowth','jobGrowth'])
hidden_keys = ''.join(f'<span hidden data-i18n="{k}"></span>' for k in
    ['verdictLow','verdictMid','verdictHigh','verdictTop','loading','fetchFail'])

BODY = f'''
<section class="calc">
<h2 data-i18n="autoTitle"></h2>
<div class="grid">
<label class="f"><span data-i18n="stockCode"></span><input type="text" id="stockCode" value="2330" inputmode="numeric"></label>
<label class="f"><span data-i18n="tokenLabel"></span><input type="password" id="fmToken" autocomplete="off" style="font:inherit;color:var(--ink);background:var(--card);border:1.5px solid var(--line);border-radius:10px;padding:10px 12px;min-height:44px;width:100%"></label>
</div>
<div class="btnrow"><button id="fetchBtn" data-i18n="fetchBtn"></button><button class="ghost" id="sampleBtn" data-i18n="sampleBtn"></button></div>
<p class="muted" data-i18n="autoNote"></p>
<div id="fetchStatus" class="muted" role="status"></div>
</section>
<section class="calc">
<h2 data-i18n="manualTitle"></h2>
<div class="scrollx"><table><thead><tr><th></th><th data-i18n="curPeriod"></th><th data-i18n="prevPeriod"></th></tr></thead>
<tbody>{rows}</tbody></table></div>
</section>
<section class="calc">
<h2 data-i18n="footTitle"></h2>
<div class="grid">{foot}</div>
<h2 style="margin-top:18px" data-i18n="govTitle"></h2>
<div style="display:grid;gap:10px">{gov}</div>
</section>
<section class="calc">
<h2 data-i18n="resultTitle"></h2>
<div class="statgrid">
<div class="stat"><span data-i18n="mscore"></span><b id="rM">—</b></div>
<div class="stat"><span data-i18n="finLayer"></span><b id="rFin">—</b></div>
<div class="stat"><span data-i18n="footLayer"></span><b id="rFoot">—</b></div>
<div class="stat"><span data-i18n="govLayer"></span><b id="rGov">—</b></div>
<div class="stat"><span data-i18n="totalScore"></span><b id="rTotal">—</b></div>
</div>
<div class="result"><b id="rVerdict"></b></div>
<div class="scrollx"><table><tbody id="indTable"></tbody></table></div>
<div class="warn" data-i18n="disclaimer"></div>
</section>
<section class="calc">
<h2 data-i18n="benfordTitle"></h2>
<textarea id="benfordInput" placeholder="1234 567 89012 ..."></textarea>
<div class="btnrow"><button id="benfordBtn" data-i18n="benfordBtn"></button></div>
<div id="benfordOut" class="result" style="display:none"></div>
</section>
{hidden_keys}
'''

JS = r'''
const FIELDS=['rev','cogs','rec','inv','ca','cash','ppe','ta','cl','ncl','sga','dep','ni','cfo','otherRec','prepay','contract','relatedSales'];
function gv(k,s){const e=document.getElementById('f_'+k+'_'+s);const v=parseFloat(e.value);return isFinite(v)?v:null;}
function div(a,b){return (a===null||b===null||b===0)?null:a/b;}
function fmt(n,d){return (n===null||n===undefined||!isFinite(n))?'—':n.toFixed(d===undefined?2:d);}
function pct(n){return (n===null||!isFinite(n))?'—':(n*100).toFixed(1)+'%';}
function compute(){
  const c={},p={};FIELDS.forEach(k=>{c[k]=gv(k,'c');p[k]=gv(k,'p');});
  const dsri=div(div(c.rec,c.rev),div(p.rec,p.rev));
  const gmC=div(c.rev-c.cogs,c.rev),gmP=div(p.rev-p.cogs,p.rev);
  const gmi=div(gmP,gmC);
  const aqi=div(1-div(c.ca+c.ppe,c.ta),1-div(p.ca+p.ppe,p.ta));
  const sgi=div(c.rev,p.rev);
  const depi=div(div(p.dep,p.dep+p.ppe),div(c.dep,c.dep+c.ppe));
  const sgai=div(div(c.sga,c.rev),div(p.sga,p.rev));
  const lvgi=div(div(c.cl+c.ncl,c.ta),div(p.cl+p.ncl,p.ta));
  const tata=div(c.ni-c.cfo,c.ta);
  let m=null;
  if([dsri,gmi,aqi,sgi,depi,sgai,lvgi,tata].every(v=>v!==null&&isFinite(v))){
    m=-4.84+0.920*dsri+0.528*gmi+0.404*aqi+0.892*sgi+0.115*depi-0.172*sgai+4.679*tata-0.327*lvgi;
  }
  const accrual=div(c.ni-c.cfo,(c.ta+p.ta)/2);
  const cfoNi=div(c.cfo,c.ni);
  const recGap=(c.rec!==null&&p.rec)?(c.rec/p.rec-(c.rev/p.rev)):null;
  const invGap=(c.inv!==null&&p.inv)?(c.inv/p.inv-(c.rev/p.rev)):null;
  const soft=(c.ca!==null&&c.ppe!==null&&c.ta)?1-(c.ca+c.ppe)/c.ta:null;
  const hideC=(c.otherRec||0)+(c.prepay||0)+(c.contract||0);
  const hideP=(p.otherRec||0)+(p.prepay||0)+(p.contract||0);
  const hideGrowth=hideP>0?hideC/hideP-1:null;
  const relRatio=div(c.relatedSales,c.rev);
  const gmJump=(gmC!==null&&gmP!==null)?gmC-gmP:null;
  let fin=0;
  if(m!==null)fin+=m>-1.78?19:(m>-2.22?9:0);
  if(accrual!==null)fin+=accrual>0.10?15:(accrual>0.05?8:(accrual>0?3:0));
  if(c.ni>0&&cfoNi!==null)fin+=cfoNi<0?15:(cfoNi<0.5?10:(cfoNi<0.8?4:0));
  if(recGap!==null)fin+=recGap>0.20?15:(recGap>0.10?8:(recGap>0.05?3:0));
  if(invGap!==null)fin+=invGap>0.20?10:(invGap>0.10?5:0);
  if(soft!==null)fin+=soft>0.60?10:(soft>0.45?5:0);
  if(hideGrowth!==null)fin+=(hideGrowth>0.50&&c.ta&&hideC/c.ta>0.05)?10:(hideGrowth>0.30?4:0);
  if(relRatio!==null)fin+=relRatio>0.30?10:(relRatio>0.15?5:0);
  if(gmJump!==null)fin+=gmJump>0.08?6:(gmJump>0.05?3:0);
  const revGrowth=(c.rev&&p.rev)?c.rev/p.rev-1:null;
  let foot=0;
  ['empGrowth','elecGrowth','storeGrowth','searchGrowth','jobGrowth'].forEach(k=>{
    const v=parseFloat(document.getElementById('foot_'+k).value);
    if(revGrowth!==null&&isFinite(v)){const gap=revGrowth-v/100;foot+=gap>0.20?6:(gap>0.10?3:0);}
  });
  foot=Math.min(24,foot);
  let gov=0;document.querySelectorAll('.govchk').forEach(e=>{if(e.checked)gov+=parseFloat(e.dataset.score);});
  gov=Math.min(30,gov);
  const total=fin+foot+gov;
  document.getElementById('rM').textContent=fmt(m);
  document.getElementById('rFin').textContent=fin;
  document.getElementById('rFoot').textContent=foot;
  document.getElementById('rGov').textContent=gov;
  document.getElementById('rTotal').textContent=total;
  const zh=(typeof curLang!=='undefined'&&curLang==='zh-Hant');
  document.getElementById('rVerdict').textContent=
    total>=75?t('verdictTop'):total>=50?t('verdictHigh'):total>=25?t('verdictMid'):t('verdictLow');
  const rows=[
    ['DSRI',fmt(dsri),zh?'應收相對營收膨脹程度，>1.46 強警示':'Receivables vs sales, >1.46 strong flag'],
    ['GMI',fmt(gmi),zh?'毛利率惡化程度':'Gross margin deterioration'],
    ['AQI',fmt(aqi),zh?'軟性資產占比變化':'Soft-asset share change'],
    ['SGI',fmt(sgi),zh?'營收成長倍數':'Sales growth multiple'],
    ['DEPI',fmt(depi),zh?'折舊放慢程度':'Depreciation slowdown'],
    ['SGAI',fmt(sgai),zh?'營業費用率變化':'SG&A ratio change'],
    ['LVGI',fmt(lvgi),zh?'槓桿變化':'Leverage change'],
    ['TATA',fmt(tata,3),zh?'淨利與現金流差距／總資產，權重最高':'Accruals / total assets, highest weight'],
    [zh?'應計比率':'Accrual ratio',pct(accrual),zh?'帳面賺錢但現金沒進來':'Profit without cash'],
    ['CFO / '+(zh?'淨利':'Net income'),fmt(cfoNi),zh?'獲利品質，<0.5 警示':'Earnings quality, <0.5 flag'],
    [zh?'應收成長−營收成長':'Receivables gap',pct(recGap),zh?'虛增營收通常先堆應收':'Inflated sales pile into receivables'],
    [zh?'存貨成長−營收成長':'Inventory gap',pct(invGap),zh?'塞貨或成本藏存貨':'Channel stuffing / hidden costs'],
    [zh?'軟性資產占比':'Soft assets',pct(soft),zh?'商譽與無形資產減損空間':'Goodwill / intangible impairment room'],
    [zh?'藏匿科目成長':'Hidden-account growth',pct(hideGrowth),zh?'其他應收+預付+合約資產':'Other receivables + prepayments + contract assets'],
    [zh?'關係人銷貨占比':'Related-party sales',pct(relRatio),zh?'循環交易溫床':'Round-tripping risk'],
    [zh?'毛利率變化':'Gross margin change',pct(gmJump),zh?'突然跳升要問成本去哪了':'Sudden jump: where did costs go?']
  ];
  document.getElementById('indTable').innerHTML=rows.map(r=>
    '<tr><td><b>'+r[0]+'</b></td><td>'+r[1]+'</td><td class="muted">'+r[2]+'</td></tr>').join('');
}
FIELDS.forEach(k=>['c','p'].forEach(s=>document.getElementById('f_'+k+'_'+s).addEventListener('input',compute)));
['empGrowth','elecGrowth','storeGrowth','searchGrowth','jobGrowth'].forEach(k=>
  document.getElementById('foot_'+k).addEventListener('input',compute));
document.querySelectorAll('.govchk').forEach(e=>e.addEventListener('change',compute));
document.getElementById('sampleBtn').addEventListener('click',()=>{
  const cur=[1500,1050,600,500,1400,100,400,3000,900,600,250,30,180,-50,300,200,100,450];
  const prev=[1000,750,250,300,900,150,420,2200,600,500,200,35,80,90,80,60,20,50];
  FIELDS.forEach((k,i)=>{document.getElementById('f_'+k+'_c').value=cur[i];
    document.getElementById('f_'+k+'_p').value=prev[i];});
  document.getElementById('foot_empGrowth').value=2;
  document.getElementById('foot_elecGrowth').value=0;
  document.getElementById('foot_jobGrowth').value=-10;
  compute();
});
function pivot(rows){
  const by={};
  rows.forEach(r=>{if(!by[r.date])by[r.date]={};by[r.date][r.type]=r.value;
    if(r.origin_name)by[r.date]['@'+r.origin_name]=r.value;});
  return by;
}
function pick(obj,types,origins){
  if(!obj)return null;
  for(const ty of types){if(obj[ty]!==undefined&&obj[ty]!==null)return obj[ty];}
  for(const o of origins){if(obj['@'+o]!==undefined&&obj['@'+o]!==null)return obj['@'+o];}
  return null;
}
function sumPick(obj,pairs){
  let s=0,found=false;
  pairs.forEach(pr=>{const v=pick(obj,pr[0],pr[1]);if(v!==null){s+=v;found=true;}});
  return found?s:null;
}
async function fetchDataset(ds,code,token,start){
  const url='https://api.finmindtrade.com/api/v4/data?dataset='+ds+'&data_id='+
    encodeURIComponent(code)+'&start_date='+start;
  const opt=token?{headers:{'Authorization':'Bearer '+token}}:{};
  const r=await fetch(url,opt);
  if(!r.ok)throw new Error(ds+' '+r.status);
  const j=await r.json();
  if(!j.data||!j.data.length)throw new Error(ds+' empty');
  return j.data;
}
document.getElementById('fetchBtn').addEventListener('click',async()=>{
  const code=document.getElementById('stockCode').value.trim();
  const token=document.getElementById('fmToken').value.trim();
  const st=document.getElementById('fetchStatus');
  if(!code)return;
  st.textContent=t('loading');
  try{
    const start=(new Date().getFullYear()-3)+'-01-01';
    const [inc,bal,cf]=await Promise.all([
      fetchDataset('TaiwanStockFinancialStatements',code,token,start),
      fetchDataset('TaiwanStockBalanceSheet',code,token,start),
      fetchDataset('TaiwanStockCashFlowsStatement',code,token,start)]);
    const I=pivot(inc),B=pivot(bal),C=pivot(cf);
    const iDates=Object.keys(I).sort().slice(-8);
    if(iDates.length<8)throw new Error('quarters');
    const last4=iDates.slice(-4),prev4=iDates.slice(0,4);
    function incSum(dates,types,origins){
      let s=0;dates.forEach(d=>{const v=pick(I[d],types,origins);if(v!==null)s+=v;});return s;
    }
    function sgaSum(dates){
      let s=0;
      dates.forEach(d=>{
        const total=pick(I[d],['OperatingExpenses'],['營業費用合計','營業費用']);
        if(total!==null){s+=total;return;}
        const parts=sumPick(I[d],[
          [['SellingExpenses'],['推銷費用']],
          [['AdministrativeExpenses','GeneralAndAdministrativeExpenses'],['管理費用']],
          [['ResearchAndDevelopmentExpenses'],['研究發展費用']]]);
        if(parts!==null)s+=parts;
      });
      return s;
    }
    const bDates=Object.keys(B).sort();
    const bLatest=bDates[bDates.length-1];
    const ly=bLatest.replace(/^\d{4}/,y=>String(parseInt(y)-1));
    const bPrev=B[ly]?ly:bDates[bDates.length-5];
    function balField(date,k){
      const o=B[date];
      const map={
        rec:()=>sumPick(o,[[['AccountsReceivableNet'],['應收帳款淨額']],
          [['NotesReceivableNet'],['應收票據淨額']],
          [['AccountsReceivableDuefromRelatedPartiesNet'],['應收帳款－關係人淨額']]]),
        inv:()=>pick(o,['Inventories','Inventory'],['存貨']),
        ca:()=>pick(o,['CurrentAssets'],['流動資產合計']),
        cash:()=>pick(o,['CashAndCashEquivalents'],['現金及約當現金']),
        ppe:()=>pick(o,['PropertyPlantAndEquipment'],['不動產、廠房及設備']),
        ta:()=>pick(o,['TotalAssets'],['資產總計']),
        cl:()=>pick(o,['CurrentLiabilities'],['流動負債合計']),
        ncl:()=>{const v=pick(o,['NonCurrentLiabilities'],['非流動負債合計']);
          if(v!==null)return v;
          const liab=pick(o,['Liabilities'],['負債總計']);
          const cl=pick(o,['CurrentLiabilities'],['流動負債合計']);
          return (liab!==null&&cl!==null)?liab-cl:null;},
        otherRec:()=>pick(o,['OtherReceivables'],['其他應收款']),
        prepay:()=>pick(o,['Prepayments'],['預付款項']),
        contract:()=>pick(o,['ContractAssetsCurrent','CurrentContractAssets'],['合約資產－流動','合約資產'])
      };
      return map[k]?map[k]():null;
    }
    function cfTTM(types,origins,shiftYears){
      const dates=Object.keys(C).sort();
      let latest=dates[dates.length-1];
      if(shiftYears){const y=parseInt(latest.slice(0,4))-shiftYears;
        latest=y+latest.slice(4);if(!C[latest])return null;}
      const y=parseInt(latest.slice(0,4));
      const cur=pick(C[latest],types,origins);
      if(cur===null)return null;
      if(latest.slice(5)==='12-31')return cur;
      const fyPrev=pick(C[(y-1)+'-12-31'],types,origins);
      const samePrev=pick(C[(y-1)+latest.slice(4)],types,origins);
      if(fyPrev===null||samePrev===null)return cur;
      return cur+fyPrev-samePrev;
    }
    const vals={
      rev:[incSum(last4,['Revenue'],['營業收入合計','營業收入']),incSum(prev4,['Revenue'],['營業收入合計','營業收入'])],
      cogs:[incSum(last4,['CostOfGoodsSold'],['營業成本合計','營業成本']),incSum(prev4,['CostOfGoodsSold'],['營業成本合計','營業成本'])],
      sga:[sgaSum(last4),sgaSum(prev4)],
      ni:[incSum(last4,['IncomeAfterTaxes'],['本期淨利（淨損）','本期淨利']),incSum(prev4,['IncomeAfterTaxes'],['本期淨利（淨損）','本期淨利'])],
      cfo:[cfTTM(['CashFlowsFromOperatingActivities'],['營業活動之淨現金流入（流出）'],0),
           cfTTM(['CashFlowsFromOperatingActivities'],['營業活動之淨現金流入（流出）'],1)],
      dep:[cfTTM(['DepreciationExpense','Depreciation'],['折舊費用'],0),
           cfTTM(['DepreciationExpense','Depreciation'],['折舊費用'],1)]
    };
    ['rec','inv','ca','cash','ppe','ta','cl','ncl','otherRec','prepay','contract'].forEach(k=>{
      vals[k]=[balField(bLatest,k),balField(bPrev,k)];
    });
    FIELDS.forEach(k=>{
      if(vals[k]){
        document.getElementById('f_'+k+'_c').value=vals[k][0]===null?'':Math.round(vals[k][0]);
        document.getElementById('f_'+k+'_p').value=vals[k][1]===null?'':Math.round(vals[k][1]);
      }
    });
    compute();
    st.textContent=code+' · TTM '+last4[0]+' ~ '+last4[3]+' vs '+prev4[0]+' ~ '+prev4[3]+
      ' · Balance '+bLatest+' vs '+bPrev+' · FinMind';
  }catch(e){
    st.textContent=t('fetchFail');
  }
});
document.getElementById('benfordBtn').addEventListener('click',()=>{
  const txt=document.getElementById('benfordInput').value;
  const nums=txt.split(/[\s;]+/).map(s=>parseFloat(s.replace(/,/g,'')))
    .filter(v=>isFinite(v)&&v!==0);
  const out=document.getElementById('benfordOut');out.style.display='block';
  if(nums.length<300){out.textContent='n = '+nums.length+' (< 300) — '+
    ((typeof curLang!=='undefined'&&curLang==='zh-Hant')?'樣本太小，不要判讀':'Sample too small, do not interpret');return;}
  const counts=Array(10).fill(0);
  nums.forEach(v=>{const d=parseInt(Math.abs(v).toExponential(2)[0]);counts[d]++;});
  let mad=0,parts=[];
  for(let d=1;d<=9;d++){
    const obs=counts[d]/nums.length,exp=Math.log10(1+1/d);
    mad+=Math.abs(obs-exp);
    parts.push(d+': '+(obs*100).toFixed(1)+'% / '+(exp*100).toFixed(1)+'%');
  }
  mad/=9;
  const zh=(typeof curLang!=='undefined'&&curLang==='zh-Hant');
  const verdict=mad<=0.006?(zh?'接近班佛分布':'Close conformity'):
    mad<=0.012?(zh?'可接受':'Acceptable'):
    mad<=0.014?(zh?'邊際，值得看哪個數字異常':'Marginal, inspect digits'):
    (zh?'明顯偏離，逐筆查異常數字':'Nonconformity, drill down');
  out.innerHTML='<b>n = '+nums.length+' · MAD = '+mad.toFixed(4)+' · '+verdict+'</b><br>'+parts.join(' · ');
});
window.__onLang=compute;
compute();
'''

TOOLS = []
def N(en,zh,fr,de,es,pt,it,nl,ja,ko,zhs,ar,hi,ru,id_,tr):
    return {'en':en,'zh-Hant':zh,'fr':fr,'de':de,'es':es,'pt':pt,'it':it,'nl':nl,'ja':ja,'ko':ko,
            'zh-Hans':zhs,'ar':ar,'hi':hi,'ru':ru,'id':id_,'tr':tr}

TOOLS.append(T('financial-statement-red-flag-checker',
 N('Beneish M-Score & Financial Red Flag Checker','財報異常警示檢查器（Beneish M-Score）','Score M de Beneish et signaux financiers','Beneish M-Score & Finanz-Warnsignale','M-Score de Beneish y señales financieras','M-Score de Beneish e sinais financeiros','M-Score di Beneish e segnali finanziari','Beneish M-Score & financiële waarschuwingen','Beneish Mスコア・財務レッドフラッグ','Beneish M-Score 재무 위험 신호','财报异常警示检查器（Beneish M-Score）','درجة Beneish M وإشارات مالية','Beneish M-Score वित्तीय लाल झंडे','Beneish M-Score и финансовые красные флаги','Skor M Beneish & tanda bahaya keuangan','Beneish M-Skoru ve finansal kırmızı bayraklar'),
 'Beneish M-Score Calculator & Financial Statement Red Flag Checker | Toolingua','財報異常警示檢查器 — Beneish M-Score 自動抓台股財報 | Toolingua',
 'Enter a Taiwan stock code to fetch statements automatically, or type any company numbers: Beneish M-Score, cash quality, non-financial footprint, governance flags and Benford check in one score.',
 '輸入台股代號自動抓財報，或手動輸入任何公司數字：Beneish M-Score、現金品質、非財務足跡、治理紅旗與班佛檢查，一次算出警示分數。',
 'Free Beneish M-Score calculator with automatic Taiwan stock statement fetch, accrual and receivables red flags, non-financial footprint divergence, governance checklist and Benford law test. M-Score above -1.78 flags manipulation risk.',
 '免費財報異常警示檢查器：輸入台股代號自動抓財報算 Beneish M-Score，應計與應收紅旗、非財務足跡背離、治理清單與班佛檢查。M-Score 高於 -1.78 為操縱風險警示。',
 'M = -4.84 + 0.920·DSRI + 0.528·GMI + 0.404·AQI + 0.892·SGI + 0.115·DEPI - 0.172·SGAI + 4.679·TATA - 0.327·LVGI',
 'M-Score > -1.78 = manipulation risk flag',
 '<h2>How the red-flag system works</h2><p>The Beneish M-Score combines eight ratios — receivables vs sales (DSRI), gross margin (GMI), asset quality (AQI), sales growth (SGI), depreciation (DEPI), overhead (SGAI), leverage (LVGI) and accruals (TATA) — into one score; above -1.78 resembles known earnings manipulators, below -2.22 is relatively clean. This checker adds what accountants can most easily make balance: cash quality (profit vs operating cash flow), hidden accounts (other receivables, prepayments, contract assets), related-party sales, plus two layers outside the ledger — non-financial footprint divergence (revenue growth vs employees, electricity, stores and product searches) and governance behaviour (auditor changes, restatements, director pledges). A Benford first-digit test is included for large raw datasets of 300+ amounts; it is not meaningful on a handful of statement lines. A high total score means “worth investigating”, never proof of fraud.</p>',
 '<h2>這套警示系統怎麼運作</h2><p>Beneish M-Score 把 8 個比率合成一個分數：應收對營收（DSRI）、毛利率（GMI）、資產品質（AQI）、營收成長（SGI）、折舊（DEPI）、費用率（SGAI）、槓桿（LVGI）與應計項目（TATA）；高於 -1.78 接近已知盈餘操縱公司，低於 -2.22 相對乾淨。本檢查器再加上帳面最容易做平、卻最難同時偽造的層次：現金品質（淨利對營業現金流）、藏匿科目（其他應收款、預付款、合約資產）、關係人銷貨，以及帳本外的兩層——非財務足跡背離（營收成長對員工、用電、門市、產品搜尋量）與治理行為（會計師更換、財報重編、董監質押）。班佛第一位數字檢查適用於 300 筆以上的原始金額，拿幾十個財報科目來跑沒有意義。總分高代表「值得深挖」，永遠不是造假證據。</p>',
 BODY, JS))

gen = _src.split('# localized unit labels')[1]
gen = '# localized unit labels' + gen
gen = gen.replace("idx = idx.replace('All free tools (39)', 'All free tools (51)')",
                  "idx = re.sub(r'All free tools \\(\\d+\\)', 'All free tools (%d)' % (len(ALL_SLUGS)+1), idx)")
gen = gen.replace("'cm-to-inches-converter'", "'financial-statement-red-flag-checker'")
gen = gen.replace("page = page.replace('38 ', '51 ').replace('38種', '51種').replace('38개', '51개')",
                  "page = re.sub(r'\\b\\d+ (?=outils|kostenlose|herramientas|ferramentas|strumenti|gratis|أداة|मुफ़्त|бесплатных|alat|ücretsiz|個免費|个免费)', '%d ' % (len(ALL_SLUGS)+1), page); page = re.sub(r'\\d+(種|개)', r'%d\\1' % (len(ALL_SLUGS)+1), page)")
gen = gen.replace("""idx = idx.replace('<a href="./loan-calculator/">Loan Calculator</a></div></details>',
                      '<a href="./loan-calculator/">Loan Calculator</a>' + add + '</div></details>')""",
"""idx = idx.replace('</div></details>', add + '</div></details>', 1)""")
exec(gen)
