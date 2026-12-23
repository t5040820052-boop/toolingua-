#!/usr/bin/env python3
# Add plant-care-guide (home plant guide: easy plants, city climate, watering ml, pests) x16 langs.
import os, re, json, html
ROOT='/home/hatch/workspace/toolingua-repo'; BASE=ROOT+'/public'; SLUG='plant-care-guide'; TODAY='2026-12-23'
LANGS=[('en',''),('zh-Hant','zh-hant'),('fr','fr'),('de','de'),('es','es'),('pt','pt'),('it','it'),('nl','nl'),('ja','ja'),('ko','ko'),('zh-Hans','zh-hans'),('ar','ar'),('hi','hi'),('ru','ru'),('id','id'),('tr','tr')]

# plant: [id, latin, en, zh-Hant, zh-Hans, fr, difficulty1-5, place in/out/both, light low/med/high/full,
#         tempMin, tempMax, waterLevel1dry-5wet, intervalDays, method, spacingCm, depthCm, fertWeeks, edible]
PLANTS=[
["pothos","Epipremnum aureum","Golden Pothos","黃金葛","绿萝","Pothos doré",1,"in","med",18,32,3,7,"cutting",20,5,6,0],
["snake-plant","Sansevieria trifasciata","Snake Plant","虎尾蘭","虎尾兰","Langue de belle-mère",1,"in","low",15,32,1,21,"division",20,5,8,0],
["zz-plant","Zamioculcas zamiifolia","ZZ Plant","金錢樹","金钱树","Plante ZZ",1,"in","low",18,30,1,21,"division",25,8,8,0],
["spider-plant","Chlorophytum comosum","Spider Plant","吊蘭","吊兰","Plante araignée",1,"in","med",15,28,3,7,"division",20,5,6,0],
["monstera","Monstera deliciosa","Monstera","龜背芋","龟背竹","Monstera",2,"in","med",18,30,3,7,"cutting",60,8,6,0],
["basil","Ocimum basilicum","Basil","羅勒","罗勒","Basilic",2,"both","full",20,35,4,2,"seed",25,0.5,3,1],
["mint","Mentha spicata","Mint","薄荷","薄荷","Menthe",1,"both","high",15,30,4,3,"cutting",30,5,4,1],
["tomato","Solanum lycopersicum","Tomato","番茄","番茄","Tomate",3,"out","full",20,32,4,2,"seedling",50,10,2,1],
["chili","Capsicum annuum","Chili Pepper","辣椒","辣椒","Piment",2,"both","full",20,35,3,3,"seedling",40,5,3,1],
["lettuce","Lactuca sativa","Lettuce","萵苣","生菜","Laitue",2,"both","high",12,24,4,2,"seed",20,0.5,2,1],
["green-onion","Allium fistulosum","Green Onion","蔥","葱","Ciboule",1,"both","high",12,28,3,3,"division",10,3,3,1],
["aloe","Aloe vera","Aloe Vera","蘆薈","芦荟","Aloe vera",1,"both","high",18,35,1,21,"division",25,5,8,0],
["succulent","Echeveria spp.","Succulent (Echeveria)","多肉植物","多肉植物","Plante succulente",1,"both","high",15,30,1,14,"cutting",10,3,8,0],
["money-tree","Pachira aquatica","Money Tree","發財樹","发财树","Arbre à argent",2,"in","med",18,32,2,10,"seedling",40,8,6,0],
["peace-lily","Spathiphyllum wallisii","Peace Lily","白鶴芋","白掌","Fleur de lune",2,"in","low",18,30,4,4,"division",30,5,6,0],
["philodendron","Philodendron hederaceum","Philodendron","蔓綠絨","蔓绿绒","Philodendron",1,"in","med",18,32,3,7,"cutting",25,5,6,0],
["fern","Nephrolepis exaltata","Boston Fern","蕨類","蕨类","Fougère de Boston",3,"in","low",16,28,5,3,"division",30,5,6,0],
["strawberry","Fragaria × ananassa","Strawberry","草莓","草莓","Fraisier",3,"both","full",15,28,4,2,"seedling",30,5,2,1],
["cucumber","Cucumis sativus","Cucumber","小黃瓜","黄瓜","Concombre",3,"out","full",20,35,5,1,"seed",60,2,2,1],
["beans","Phaseolus vulgaris","Beans","豆類","豆类","Haricot",2,"out","full",18,32,3,3,"seed",30,3,4,1],
["potato","Solanum tuberosum","Potato","馬鈴薯","土豆","Pomme de terre",2,"out","full",12,25,3,4,"tuber",35,10,4,1],
["garlic","Allium sativum","Garlic","大蒜","大蒜","Ail",2,"both","full",8,25,2,5,"tuber",12,5,4,1],
["ginger","Zingiber officinale","Ginger","薑","姜","Gingembre",2,"both","med",22,35,4,3,"tuber",25,5,4,1],
["turmeric","Curcuma longa","Turmeric","薑黃","姜黄","Curcuma",2,"both","high",22,35,4,3,"tuber",30,5,4,1],
["papaya","Carica papaya","Papaya","木瓜","木瓜","Papayer",3,"out","full",22,38,4,2,"seedling",200,20,4,1],
["banana","Musa acuminata","Banana","香蕉","香蕉","Bananier",3,"out","full",22,38,5,2,"division",250,30,4,1],
["taro","Colocasia esculenta","Taro","芋頭","芋头","Taro",2,"both","high",20,35,5,2,"tuber",50,10,4,1],
["lemon","Citrus × limon","Lemon Tree","檸檬","柠檬","Citronnier",3,"both","full",18,35,3,4,"seedling",150,20,4,1],
["rosemary","Salvia rosmarinus","Rosemary","迷迭香","迷迭香","Romarin",2,"both","full",15,35,2,7,"cutting",40,5,6,1],
["thyme","Thymus vulgaris","Thyme","百里香","百里香","Thym",2,"both","full",12,32,2,7,"seedling",25,3,6,1],
["jade-plant","Crassula ovata","Jade Plant","玉樹","玉树","Arbre de jade",1,"in","high",15,30,1,14,"cutting",20,5,8,0],
["kalanchoe","Kalanchoe blossfeldiana","Kalanchoe","長壽花","长寿花","Kalanchoé",1,"in","high",16,30,2,10,"cutting",15,3,6,0],
]
# plant-specific common pests (codes)
PLANT_PESTS={
"pothos":["mealybug","rootrot"],"snake-plant":["mealybug","rootrot"],"zz-plant":["rootrot","mealybug"],
"spider-plant":["aphid","spidermite"],"monstera":["spidermite","scale","rootrot"],"basil":["aphid","whitefly","downymildew"],
"mint":["aphid","rust"],"tomato":["whitefly","aphid","blight","hornworm"],"chili":["aphid","thrips","anthracnose"],
"lettuce":["aphid","slug","downymildew"],"green-onion":["thrips","rust"],"aloe":["mealybug","rootrot"],
"succulent":["mealybug","rootrot"],"money-tree":["scale","spidermite"],"peace-lily":["mealybug","rootrot"],
"philodendron":["mealybug","spidermite"],"fern":["scale","mealybug"],"strawberry":["aphid","slug","powderymildew"],
"cucumber":["powderymildew","aphid","cucumberbeetle"],"beans":["aphid","rust","beanbeetle"],
"potato":["blight","aphid"],"garlic":["rust","thrips"],"ginger":["rootrot","scale"],"turmeric":["rootrot","leafspot"],
"papaya":["aphid","anthracnose","fruitfly"],"banana":["aphid","leafspot"],"taro":["aphid","leafspot"],
"lemon":["scale","aphid","sootymold"],"rosemary":["spidermite","powderymildew"],"thyme":["rootrot","aphid"],
"jade-plant":["mealybug","rootrot"],"kalanchoe":["aphid","powderymildew"],
}
# climate zone pests
ZONE_PESTS={
"tropical":["aphid","whitefly","scale","mealybug","rootrot","anthracnose"],
"subtropical":["aphid","whitefly","scale","powderymildew","rootrot"],
"temperate":["aphid","slug","powderymildew","spidermite"],
"mediterranean":["aphid","spidermite","powderymildew","scale"],
"arid":["spidermite","mealybug","scale"],
"cold":["aphid","powderymildew","slug"],
}
# city: [en, zh alias, country en, zone, hemisphere N/S, monthly mean temp Jan-Dec, humidity low/med/high, rainy code]
CITIES=[
["Taipei","台北","Taiwan","subtropical","N",[16,17,19,23,26,28,30,29,28,25,21,18],"high","summer"],
["Kaohsiung","高雄","Taiwan","tropical","N",[19,20,23,26,28,29,30,29,28,27,24,20],"high","summer"],
["Taichung","台中","Taiwan","subtropical","N",[16,17,19,23,26,28,29,29,28,25,21,17],"med","summer"],
["Bora Bora","波拉波拉","French Polynesia","tropical","S",[28,28,28,27,26,25,25,25,26,26,27,28],"high","summer"],
["Papeete","帕皮提","French Polynesia","tropical","S",[27,27,27,27,26,25,25,25,26,26,27,27],"high","summer"],
["Paris","巴黎","France","temperate","N",[5,6,9,12,16,19,21,21,18,14,9,6],"med","all"],
["Tokyo","東京","Japan","temperate","N",[6,7,10,15,19,22,26,27,24,19,14,9],"med","summer"],
["Seoul","首爾","South Korea","temperate","N",[-2,0,6,13,18,22,25,26,21,15,7,0],"med","summer"],
["Bangkok","曼谷","Thailand","tropical","N",[27,28,30,31,30,29,29,29,29,29,28,27],"high","summer"],
["Singapore","新加坡","Singapore","tropical","N",[27,27,28,28,28,28,28,28,28,28,27,27],"high","all"],
["Sydney","雪梨","Australia","temperate","S",[23,23,22,19,16,13,12,13,16,18,20,22],"med","all"],
["Los Angeles","洛杉磯","USA","mediterranean","N",[14,15,16,17,19,21,23,24,23,20,16,14],"low","winter"],
["New York","紐約","USA","temperate","N",[1,2,6,12,18,23,26,25,21,15,9,3],"med","all"],
["London","倫敦","UK","temperate","N",[5,6,8,10,14,17,19,19,16,12,8,6],"med","all"],
["Berlin","柏林","Germany","temperate","N",[0,1,5,10,15,18,20,20,15,10,5,2],"med","all"],
["Hong Kong","香港","China","subtropical","N",[17,18,20,24,27,29,30,30,29,26,22,18],"high","summer"],
["Shanghai","上海","China","subtropical","N",[5,7,11,16,21,25,29,29,25,20,13,7],"med","summer"],
["Beijing","北京","China","temperate","N",[-3,-1,6,14,20,25,27,26,21,14,5,-2],"low","summer"],
["Guangzhou","廣州","China","subtropical","N",[14,15,18,23,27,29,30,30,28,25,20,15],"high","summer"],
["Kuala Lumpur","吉隆坡","Malaysia","tropical","N",[27,27,28,28,28,28,28,28,27,27,27,27],"high","all"],
["Jakarta","雅加達","Indonesia","tropical","S",[27,27,27,28,28,28,28,28,28,28,28,27],"high","winter"],
["Manila","馬尼拉","Philippines","tropical","N",[26,26,27,29,30,29,29,29,28,28,27,26],"high","summer"],
["Ho Chi Minh City","胡志明市","Vietnam","tropical","N",[26,27,28,29,29,28,28,28,27,27,27,26],"high","summer"],
["Hanoi","河內","Vietnam","subtropical","N",[17,18,21,24,28,30,30,29,28,25,21,18],"high","summer"],
["Mumbai","孟買","India","tropical","N",[24,25,27,29,30,29,27,27,28,29,27,25],"high","summer"],
["Delhi","德里","India","subtropical","N",[14,17,23,29,33,34,31,30,29,26,20,15],"med","summer"],
["Dubai","杜拜","UAE","arid","N",[19,21,24,29,34,36,37,37,35,31,26,21],"low","winter"],
["Cairo","開羅","Egypt","arid","N",[14,16,19,23,28,31,32,32,30,26,20,15],"low","winter"],
["Madrid","馬德里","Spain","mediterranean","N",[6,8,12,14,19,24,28,27,22,16,10,7],"low","winter"],
["Rome","羅馬","Italy","mediterranean","N",[8,9,12,14,19,23,26,26,22,18,12,9],"med","winter"],
["Athens","雅典","Greece","mediterranean","N",[10,11,13,16,21,26,29,29,24,19,14,11],"low","winter"],
["Amsterdam","阿姆斯特丹","Netherlands","temperate","N",[4,4,7,10,14,17,19,19,15,12,7,5],"med","all"],
["Stockholm","斯德哥爾摩","Sweden","cold","N",[-2,-2,1,6,11,15,18,17,12,7,2,-1],"med","all"],
["Moscow","莫斯科","Russia","cold","N",[-8,-7,-2,6,13,17,19,17,11,5,-2,-6],"med","summer"],
["Toronto","多倫多","Canada","cold","N",[-4,-3,1,8,14,20,23,22,17,11,4,-2],"med","all"],
["Vancouver","溫哥華","Canada","temperate","N",[5,6,8,11,14,17,19,19,16,11,7,5],"med","winter"],
["San Francisco","舊金山","USA","mediterranean","N",[11,12,13,14,15,16,17,17,18,17,13,11],"med","winter"],
["Miami","邁阿密","USA","tropical","N",[20,21,23,25,27,28,29,29,28,27,24,21],"high","summer"],
["Honolulu","檀香山","USA","tropical","N",[24,24,24,25,26,27,27,28,27,27,26,24],"med","winter"],
["Mexico City","墨西哥市","Mexico","subtropical","N",[13,15,17,19,19,18,17,17,17,16,14,13],"med","summer"],
["São Paulo","聖保羅","Brazil","subtropical","S",[22,22,22,20,17,15,15,16,18,20,21,22],"med","summer"],
["Buenos Aires","布宜諾斯艾利斯","Argentina","temperate","S",[25,24,22,18,14,11,11,12,14,17,20,23],"med","all"],
["Santiago","聖地牙哥","Chile","mediterranean","S",[21,20,18,14,11,8,8,10,12,15,18,20],"low","winter"],
["Lima","利馬","Peru","arid","S",[22,23,23,21,19,17,16,16,17,18,19,20],"med","winter"],
["Auckland","奧克蘭","New Zealand","temperate","S",[20,20,19,16,13,11,10,11,13,15,17,19],"med","winter"],
["Perth","伯斯","Australia","mediterranean","S",[25,25,23,19,16,13,12,13,15,17,20,23],"low","winter"],
["Brisbane","布里斯本","Australia","subtropical","S",[26,26,25,22,19,16,15,16,19,22,24,25],"med","summer"],
["Cape Town","開普敦","South Africa","mediterranean","S",[21,21,20,17,14,12,12,13,15,17,19,20],"med","winter"],
["Nairobi","奈洛比","Kenya","tropical","S",[20,21,21,20,19,17,16,16,18,19,19,19],"med","all"],
["Istanbul","伊斯坦堡","Turkey","temperate","N",[6,7,9,13,18,23,25,25,21,16,11,7],"med","winter"],
["Tehran","德黑蘭","Iran","arid","N",[3,5,10,16,23,29,32,31,26,19,11,5],"low","winter"],
["Riyadh","利雅德","Saudi Arabia","arid","N",[14,17,22,28,34,38,40,40,36,29,21,15],"low","winter"],
["Phoenix","鳳凰城","USA","arid","N",[13,16,19,24,30,35,37,36,33,27,18,13],"low","all"],
["Chicago","芝加哥","USA","cold","N",[-4,-2,3,10,16,22,24,23,19,12,5,-2],"med","all"],
["Osaka","大阪","Japan","temperate","N",[6,7,10,15,20,23,27,28,24,19,13,8],"med","summer"],
["Busan","釜山","South Korea","temperate","N",[3,5,9,14,18,22,25,27,22,17,11,5],"med","summer"],
["Chiang Mai","清邁","Thailand","tropical","N",[21,24,28,30,29,28,28,27,27,26,24,21],"med","summer"],
["Bali (Denpasar)","峇里島","Indonesia","tropical","S",[27,27,27,27,27,26,26,26,26,27,27,27],"high","winter"],
["Nouméa","努美阿","New Caledonia","tropical","S",[26,26,26,25,23,21,20,20,21,23,24,25],"med","summer"],
["Suva","蘇瓦","Fiji","tropical","S",[26,26,26,25,24,23,22,22,23,24,25,26],"high","summer"],
["Reykjavik","雷克雅維克","Iceland","cold","N",[0,0,1,3,6,9,11,11,8,5,2,1],"med","all"],
["Ulaanbaatar","烏蘭巴托","Mongolia","cold","N",[-22,-18,-8,2,10,16,19,17,10,1,-11,-19],"low","summer"],
["Anchorage","安克拉治","USA","cold","N",[-8,-6,-3,3,9,13,15,14,9,2,-4,-7],"med","summer"],
]
print('plants',len(PLANTS),'cities',len(CITIES))

NAMES={'en':'Home Plant Care Guide & Watering Calculator','zh-Hant':'家庭植物種植指南＋澆水計算機','fr':'Guide des plantes d’intérieur et calculateur d’arrosage','de':'Pflanzenpflege-Ratgeber & Gießrechner für zu Hause','es':'Guía de plantas en casa y calculadora de riego','pt':'Guia de plantas em casa e calculadora de rega','it':'Guida alle piante in casa e calcolatore di irrigazione','nl':'Plantenverzorgingsgids & watercalculator voor thuis','ja':'家庭菜園・観葉植物ガイド＆水やり計算機','ko':'가정 식물 재배 가이드 & 물주기 계산기','zh-Hans':'家庭植物种植指南＋浇水计算器','ar':'دليل زراعة النباتات المنزلية وحاسبة الري','hi':'घरेलू पौधों की देखभाल गाइड और पानी कैलकुलेटर','ru':'Гuide по домашним растениям и калькулятор полива','id':'Panduan Tanaman Rumahan & Kalkulator Penyiraman','tr':'Ev Bitkisi Bakım Rehberi ve Sulama Hesaplayıcı'}
NAMES['ru']='Гид по домашним растениям и калькулятор полива'
KEYS=['back','more','where','city','cityPh','climate','hemi','place','sun','month','curTemp','pot','plant','easy','diff','light','tempRange','watering','result','score','verdictGreat','verdictOk','verdictHard','verdictNo','method','spacing','depth','fert','perWater','everyDays','perDay','soilNote','pestsHere','plantPests','prevent','edibleWarn','topHere','climateInfo','avgTemp','humidity','rainy','indoor','balcony','garden','north','south','in','out','both','low','med','high','full','tropical','subtropical','temperate','mediterranean','arid','cold','summer','winter','all','seed','seedling','cutting','division','tuber','weeks','days','cm','how','seo1','seo2','seo3','dataNote','pestNames','preventText','fertText','methodText']
# pestNames: dict code->name ; preventText/fertText/methodText handled separately below per lang (not in UI lists)
UI_KEYS=KEYS[:-4]
UI={
'en':['French Listening Practice','More free tools','Where do you live?','City (type to search)','e.g. Taipei, Paris, Bora Bora','Climate zone','Hemisphere','Growing place','Sunlight (hours/day)','Month','Current temperature °C (optional)','Pot diameter (cm)','Plant','Easiest plants to grow','Difficulty','Light','Ideal temp','Watering','Your planting plan','Suitability score','Great time to grow it here','It can grow here with some care','Hard right now — extra protection needed','Not suitable now; wait for a better season or grow indoors','Best way to plant','Spacing','Planting depth','Fertilizer','Water each time','Water every','Average per day','Check the soil first: water only when the top 2–3 cm feel dry (succulents: fully dry). Amounts are estimates for the pot size — adjust to your soil and drainage.','Common pests & diseases in this climate','Watch out on this plant','Prevention & treatment','Edible plant: stop any pesticide well before harvest and wash before eating.','Easiest plants for your place now','Your climate (monthly average, not live weather)','Average temp this month','Humidity','Rainy season','Indoors','Balcony','Garden / outdoors','Northern','Southern','Indoor','Outdoor','Indoor / outdoor','Low light','Medium light','Bright light','Full sun','Tropical','Subtropical','Temperate','Mediterranean','Dry / arid','Cold','Summer','Winter','Year-round','Sow seeds','Buy a seedling','Stem cutting','Divide offsets','Plant tuber / bulb','weeks','days','cm','How it works','Pick your city (or climate zone), growing place and sunlight, then choose a plant. The guide scores how suitable it is this month, how to plant it, and how much water to give in ml for your pot size.','In hot tropical places like Bora Bora, basil, chili, ginger and taro thrive, but aphids, whitefly and root rot are common — space plants for airflow and avoid wet leaves at night. In cold winters, tomatoes and basil need to wait or move indoors.','Watering rule of thumb: most houseplants want the soil to dry slightly between waterings; overwatering kills more plants than underwatering. Always use pots with drainage holes.','Climate figures are long-term monthly averages (approx.), not live weather. Plant needs vary by variety and microclimate — observe your plant and adjust.'],
'zh-Hant':['法文聽力練習','更多免費工具','你住在哪裡？','城市（輸入搜尋）','例如：台北、巴黎、波拉波拉','氣候區','半球','種植地點','日照（小時/天）','月份','目前溫度 °C（可不填）','盆徑（公分）','植物','最容易種的植物','難度','光照','適溫','澆水','你的種植計畫','適合度評分','現在很適合在這裡種','可以種，需要多照顧','現在比較難，需要額外保護','現在不適合，等對的季節或改室內種','最佳種植方式','間距','種植深度','施肥','每次澆水','澆水間隔','平均每天','先摸土：表土 2–3 公分乾了再澆（多肉等全乾）。水量依盆徑估算，請依土壤與排水調整。','這個氣候常見病蟲害','這株植物要留意','預防與處理','食用植物：採收前務必停藥，食用前清洗乾淨。','現在最適合你住處的植物','你的氣候（月平均值，非即時天氣）','本月平均溫度','濕度','雨季','室內','陽台','庭院／戶外','北半球','南半球','室內','室外','室內／室外皆可','低光','中光','明亮光','全日照','熱帶','亞熱帶','溫帶','地中海型','乾燥','寒帶','夏季','冬季','全年','播種','買苗種植','扦插','分株','種塊莖／球莖','週','天','公分','使用方式','選你的城市（或氣候區）、種植地點與日照，再選植物。指南會評分這個月適不適合、怎麼種最好，並依盆徑算出每次澆多少 ml。','波拉波拉這類熱帶地區，羅勒、辣椒、薑、芋頭長得好，但蚜蟲、粉蝨、根腐常見——保持通風間距，夜晚不要弄濕葉片。寒冷冬天番茄和羅勒要等季節或移到室內。','澆水原則：多數植物喜歡土微乾再澆，澆太多比澆太少更容易死。盆子一定要有排水孔。','氣候數字為長期月平均約值，非即時天氣。品種與微氣候不同，請觀察植物狀態調整。'],
'fr':['Entraînement à la compréhension orale du français','Plus d’outils gratuits','Où habitez-vous ?','Ville (tapez pour chercher)','ex. Taipei, Paris, Bora Bora','Zone climatique','Hémisphère','Lieu de culture','Ensoleillement (h/jour)','Mois','Température actuelle °C (optionnel)','Diamètre du pot (cm)','Plante','Plantes les plus faciles','Difficulté','Lumière','Température idéale','Arrosage','Votre plan de plantation','Note d’adaptation','Excellent moment pour la cultiver ici','Possible ici avec quelques soins','Difficile en ce moment — protection nécessaire','Pas adapté maintenant ; attendez la saison ou cultivez en intérieur','Meilleure façon de planter','Espacement','Profondeur','Engrais','Eau à chaque arrosage','Arroser tous les','Moyenne par jour','Touchez la terre : arrosez quand les 2–3 premiers cm sont secs (succulentes : complètement sec). Quantités estimées selon le pot, à ajuster.','Ravageurs et maladies fréquents sous ce climat','À surveiller sur cette plante','Prévention et traitement','Plante comestible : arrêtez tout pesticide bien avant la récolte et lavez avant de manger.','Plantes les plus faciles chez vous maintenant','Votre climat (moyenne mensuelle, pas la météo en direct)','Température moyenne ce mois-ci','Humidité','Saison des pluies','Intérieur','Balcon','Jardin / extérieur','Nord','Sud','Intérieur','Extérieur','Intérieur / extérieur','Peu de lumière','Lumière moyenne','Lumière vive','Plein soleil','Tropical','Subtropical','Tempéré','Méditerranéen','Aride','Froid','Été','Hiver','Toute l’année','Semer des graines','Acheter un plant','Bouture','Division','Planter tubercule / bulbe','semaines','jours','cm','Comment ça marche','Choisissez votre ville (ou zone climatique), le lieu et l’ensoleillement, puis une plante. Le guide note l’adaptation ce mois-ci, la meilleure plantation et l’eau en ml selon votre pot.','Sous les tropiques comme à Bora Bora, basilic, piment, gingembre et taro prospèrent, mais pucerons, aleurodes et pourriture des racines sont fréquents : espacez pour l’air et évitez les feuilles mouillées la nuit. En hiver froid, tomate et basilic attendent ou rentrent.','Règle d’arrosage : la plupart des plantes préfèrent un sol légèrement sec entre deux arrosages ; trop d’eau tue plus que pas assez. Pot toujours percé.','Climat : moyennes mensuelles approximatives, pas la météo en direct. Ajustez selon la variété et votre microclimat.'],
}
UI['de']=['Französisch-Hörverständnis üben','Weitere kostenlose Werkzeuge','Wo wohnen Sie?','Stadt (tippen zum Suchen)','z. B. Taipeh, Paris, Bora Bora','Klimazone','Halbkugel','Anbauort','Sonne (Std./Tag)','Monat','Aktuelle Temperatur °C (optional)','Topfdurchmesser (cm)','Pflanze','Am leichtesten zu ziehen','Schwierigkeit','Licht','Idealtemperatur','Gießen','Ihr Pflanzplan','Eignung','Jetzt hier sehr gut geeignet','Geht hier mit etwas Pflege','Jetzt schwierig — extra Schutz nötig','Jetzt nicht geeignet; Saison abwarten oder drinnen ziehen','Beste Pflanzart','Abstand','Pflanztiefe','Dünger','Wasser pro Gießen','Gießen alle','Ø pro Tag','Erde prüfen: erst gießen, wenn die oberen 2–3 cm trocken sind (Sukkulenten ganz trocken). Mengen sind Schätzwerte nach Topfgröße.','Häufige Schädlinge & Krankheiten in diesem Klima','Bei dieser Pflanze beachten','Vorbeugung & Behandlung','Essbare Pflanze: Pestizide lange vor der Ernte stoppen, vor dem Essen waschen.','Leichteste Pflanzen für Ihren Ort jetzt','Ihr Klima (Monatsmittel, kein Live-Wetter)','Durchschnittstemperatur diesen Monat','Luftfeuchtigkeit','Regenzeit','Drinnen','Balkon','Garten / draußen','Nördlich','Südlich','Innen','Außen','Innen / außen','Wenig Licht','Mittleres Licht','Helles Licht','Volle Sonne','Tropisch','Subtropisch','Gemäßigt','Mediterran','Trocken','Kalt','Sommer','Winter','Ganzjährig','Samen säen','Jungpflanze kaufen','Steckling','Teilen','Knolle / Zwiebel pflanzen','Wochen','Tage','cm','So funktioniert es','Stadt (oder Klimazone), Ort und Sonne wählen, dann Pflanze. Der Ratgeber bewertet die Eignung diesen Monat, die Pflanzart und die Wassermenge in ml für Ihren Topf.','In den Tropen wie Bora Bora gedeihen Basilikum, Chili, Ingwer und Taro, aber Blattläuse, Weiße Fliege und Wurzelfäule sind häufig — Abstand für Luft lassen, Blätter nachts trocken halten. Im kalten Winter warten Tomaten und Basilikum oder kommen ins Haus.','Gießregel: Die meisten Pflanzen mögen leicht trockene Erde dazwischen; zu viel Wasser tötet mehr als zu wenig. Topf immer mit Abflussloch.','Klimawerte sind langfristige Monatsmittel (ca.), kein Live-Wetter. Nach Sorte und Mikroklima anpassen.']
UI['es']=['Práctica de comprensión auditiva en francés','Más herramientas gratuitas','¿Dónde vives?','Ciudad (escribe para buscar)','ej. Taipéi, París, Bora Bora','Zona climática','Hemisferio','Lugar de cultivo','Sol (horas/día)','Mes','Temperatura actual °C (opcional)','Diámetro de maceta (cm)','Planta','Plantas más fáciles','Dificultad','Luz','Temperatura ideal','Riego','Tu plan de siembra','Puntuación de idoneidad','Gran momento para cultivarla aquí','Puede crecer aquí con cuidados','Difícil ahora — necesita protección','No apta ahora; espera la temporada o cultiva en interior','Mejor forma de plantar','Espaciado','Profundidad','Fertilizante','Agua cada vez','Regar cada','Media por día','Toca la tierra: riega solo si los primeros 2–3 cm están secos (suculentas: totalmente seca). Cantidades estimadas según maceta.','Plagas y enfermedades comunes en este clima','Vigila en esta planta','Prevención y tratamiento','Planta comestible: suspende pesticidas mucho antes de cosechar y lava antes de comer.','Plantas más fáciles para tu lugar ahora','Tu clima (media mensual, no tiempo en vivo)','Temperatura media este mes','Humedad','Temporada de lluvias','Interior','Balcón','Jardín / exterior','Norte','Sur','Interior','Exterior','Interior / exterior','Poca luz','Luz media','Luz brillante','Sol pleno','Tropical','Subtropical','Templado','Mediterráneo','Árido','Frío','Verano','Invierno','Todo el año','Sembrar semillas','Comprar plantín','Esqueje','División','Plantar tubérculo / bulbo','semanas','días','cm','Cómo funciona','Elige tu ciudad (o zona climática), lugar y sol, luego una planta. La guía puntúa la idoneidad este mes, cómo plantar y cuánta agua en ml según tu maceta.','En trópicos como Bora Bora prosperan albahaca, chile, jengibre y taro, pero pulgones, mosca blanca y pudrición de raíz son comunes: deja aire entre plantas y hojas secas de noche. En invierno frío, tomate y albahaca esperan o entran.','Regla de riego: la mayoría prefiere tierra algo seca entre riegos; el exceso de agua mata más que la falta. Maceta siempre con drenaje.','Clima: medias mensuales aproximadas, no tiempo en vivo. Ajusta según variedad y microclima.']
UI['pt']=['Prática de compreensão oral em francês','Mais ferramentas gratuitas','Onde você mora?','Cidade (digite para buscar)','ex. Taipei, Paris, Bora Bora','Zona climática','Hemisfério','Local de cultivo','Sol (horas/dia)','Mês','Temperatura atual °C (opcional)','Diâmetro do vaso (cm)','Planta','Plantas mais fáceis','Dificuldade','Luz','Temperatura ideal','Rega','Seu plano de plantio','Pontuação de adequação','Ótimo momento para cultivar aqui','Pode crescer aqui com cuidados','Difícil agora — precisa de proteção','Não adequada agora; espere a estação ou cultive dentro de casa','Melhor forma de plantar','Espaçamento','Profundidade','Fertilizante','Água por vez','Regar a cada','Média por dia','Toque a terra: regue só se os primeiros 2–3 cm estiverem secos (suculentas: totalmente seca). Quantidades estimadas pelo vaso.','Pragas e doenças comuns neste clima','Observe nesta planta','Prevenção e tratamento','Planta comestível: pare pesticidas bem antes da colheita e lave antes de comer.','Plantas mais fáceis para seu local agora','Seu clima (média mensal, não tempo ao vivo)','Temperatura média deste mês','Umidade','Estação chuvosa','Interior','Varanda','Jardim / exterior','Norte','Sul','Interior','Exterior','Interior / exterior','Pouca luz','Luz média','Luz forte','Sol pleno','Tropical','Subtropical','Temperado','Mediterrâneo','Árido','Frio','Verão','Inverno','Ano todo','Semear sementes','Comprar muda','Estaca','Divisão','Plantar tubérculo / bulbo','semanas','dias','cm','Como funciona','Escolha cidade (ou zona climática), local e sol, depois a planta. O guia pontua a adequação neste mês, como plantar e quanta água em ml pelo vaso.','Nos trópicos como Bora Bora, manjericão, pimenta, gengibre e taro vão bem, mas pulgões, mosca-branca e podridão de raiz são comuns: espaçe para ventilar e folhas secas à noite. No inverno frio, tomate e manjericão esperam ou entram.','Regra de rega: a maioria prefere terra levemente seca entre regas; excesso de água mata mais que falta. Vaso sempre com drenagem.','Clima: médias mensais aproximadas, não tempo ao vivo. Ajuste por variedade e microclima.']
UI['it']=['Comprensione orale del francese','Altri strumenti gratuiti','Dove abiti?','Città (digita per cercare)','es. Taipei, Parigi, Bora Bora','Zona climatica','Emisfero','Luogo di coltivazione','Sole (ore/giorno)','Mese','Temperatura attuale °C (opzionale)','Diametro vaso (cm)','Pianta','Piante più facili','Difficoltà','Luce','Temperatura ideale','Irrigazione','Il tuo piano di semina','Punteggio di idoneità','Ottimo momento per coltivarla qui','Può crescere qui con cure','Difficile ora — serve protezione','Non adatta ora; aspetta la stagione o coltiva in casa','Modo migliore per piantare','Distanza','Profondità','Fertilizzante','Acqua ogni volta','Annaffiare ogni','Media al giorno','Tocca la terra: annaffia solo se i primi 2–3 cm sono secchi (succulente: del tutto secca). Quantità stimate per vaso.','Parassiti e malattie comuni in questo clima','Attenzione su questa pianta','Prevenzione e trattamento','Pianta commestibile: stop pesticidi ben prima del raccolto, lava prima di mangiare.','Piante più facili per te ora','Il tuo clima (media mensile, non meteo live)','Temperatura media questo mese','Umidità','Stagione delle piogge','Interno','Balcone','Giardino / esterno','Nord','Sud','Interno','Esterno','Interno / esterno','Poca luce','Luce media','Luce forte','Pieno sole','Tropicale','Subtropicale','Temperato','Mediterraneo','Arido','Freddo','Estate','Inverno','Tutto l’anno','Seminare','Comprare piantina','Talea','Divisione','Piantare tubero / bulbo','settimane','giorni','cm','Come funziona','Scegli città (o zona climatica), luogo e sole, poi la pianta. La guida valuta l’idoneità questo mese, come piantare e quanta acqua in ml per il vaso.','Ai tropici come Bora Bora basilico, peperoncino, zenzero e taro prosperano, ma afidi, mosca bianca e marciume radicale sono comuni: spazio per l’aria, foglie asciutte di notte. In inverno freddo pomodoro e basilico aspettano o entrano.','Regola: la maggior parte preferisce terra un po’ secca tra un’annaffiatura e l’altra; troppa acqua uccide più di poca. Vaso sempre con drenaggio.','Clima: medie mensili approssimative, non meteo live. Adatta a varietà e microclima.']
UI['nl']=['Frans luisteroefening','Meer gratis tools','Waar woon je?','Stad (typ om te zoeken)','bijv. Taipei, Parijs, Bora Bora','Klimaatzone','Halfrond','Kweekplek','Zon (uur/dag)','Maand','Huidige temperatuur °C (optioneel)','Potdiameter (cm)','Plant','Makkelijkste planten','Moeilijkheid','Licht','Ideale temperatuur','Water geven','Je plantplan','Geschiktheidsscore','Geweldig moment om hier te kweken','Kan hier groeien met zorg','Nu moeilijk — extra bescherming nodig','Nu niet geschikt; wacht op seizoen of kweek binnen','Beste manier om te planten','Afstand','Plantdiepte','Mest','Water per keer','Water elke','Gemiddeld per dag','Voel de grond: geef pas water als de bovenste 2–3 cm droog zijn (vetplanten helemaal droog). Hoeveelheden zijn schattingen per pot.','Veelvoorkomende plagen & ziekten in dit klimaat','Let op bij deze plant','Preventie & behandeling','Eetbare plant: stop pesticiden ruim voor oogst, was voor eten.','Makkelijkste planten voor jouw plek nu','Jouw klimaat (maandgemiddelde, geen live weer)','Gemiddelde temperatuur deze maand','Vochtigheid','Regenseizoen','Binnen','Balkon','Tuin / buiten','Noordelijk','Zuidelijk','Binnen','Buiten','Binnen / buiten','Weinig licht','Gemiddeld licht','Fel licht','Volle zon','Tropisch','Subtropisch','Gematigd','Mediterraan','Droog','Koud','Zomer','Winter','Hele jaar','Zaden zaaien','Zaailing kopen','Stek','Delen','Knol / bol planten','weken','dagen','cm','Hoe het werkt','Kies stad (of klimaatzone), plek en zon, dan een plant. De gids scoort geschiktheid deze maand, plantwijze en water in ml voor je pot.','In tropen als Bora Bora doen basilicum, chili, gember en taro het goed, maar bladluis, witte vlieg en wortelrot zijn gewoon — ruimte voor lucht, bladeren ’s nachts droog. In koude winter wachten tomaat en basilicum of gaan naar binnen.','Waterregel: de meeste planten willen licht droge grond tussendoor; te veel water doodt meer dan te weinig. Pot altijd met drainage.','Klimaat: maandgemiddelden bij benadering, geen live weer. Pas aan per soort en microklimaat.']
UI['ja']=['フランス語リスニング練習','無料ツールをもっと見る','どこに住んでいますか？','都市（入力して検索）','例：台北、パリ、ボラボラ','気候区分','半球','育てる場所','日照（時間/日）','月','現在の気温 °C（任意）','鉢の直径（cm）','植物','最も育てやすい植物','難易度','光','適温','水やり','あなたの栽培プラン','適性スコア','今ここで育てるのに最適','手入れすれば育ちます','今は難しい — 保護が必要です','今は不向き。季節を待つか室内で','最適な植え方','間隔','植える深さ','肥料','1回の水量','水やり間隔','1日平均','土を触って確認：表面2–3cmが乾いてから水やり（多肉は完全に乾いてから）。水量は鉢サイズによる目安です。','この気候で多い病害虫','この植物で注意','予防と対処','食用植物：収穫前に農薬を止め、食べる前に洗ってください。','今あなたの場所で育てやすい植物','あなたの気候（月平均、リアルタイム天気ではありません）','今月の平均気温','湿度','雨季','室内','ベランダ','庭／屋外','北半球','南半球','室内','屋外','室内／屋外','弱い光','中程度の光','明るい光','直射日光','熱帯','亜熱帯','温帯','地中海性','乾燥','寒冷','夏','冬','一年中','種まき','苗を買う','挿し木','株分け','塊茎／球根を植える','週間','日','cm','使い方','都市（または気候区分）、場所、日照を選び、植物を選んでください。今月の適性、植え方、鉢に合わせた水量mlを計算します。','ボラボラのような熱帯ではバジル、唐辛子、生姜、タロイモがよく育ちますが、アブラムシ、コナジラミ、根腐れが多いので風通しを確保し、夜は葉を濡らさないで。寒い冬はトマトとバジルは待つか室内へ。','水やりの原則：多くの植物は土が少し乾いてからが好き。水のやり過ぎは不足より枯らします。鉢には排水穴を。','気候は長期の月平均の目安で、リアルタイム天気ではありません。品種と環境に合わせて調整を。']
UI['ko']=['프랑스어 듣기 연습','무료 도구 더 보기','어디에 사세요?','도시 (입력해 검색)','예: 타이베이, 파리, 보라보라','기후대','반구','재배 장소','햇빛 (시간/일)','월','현재 온도 °C (선택)','화분 지름 (cm)','식물','가장 키우기 쉬운 식물','난이도','빛','적정 온도','물주기','당신의 재배 계획','적합도 점수','지금 여기서 키우기 좋아요','돌보면 키울 수 있어요','지금은 어려워요 — 보호 필요','지금은 부적합; 계절을 기다리거나 실내에서','최적의 심는 방법','간격','심는 깊이','비료','한 번 물량','물주기 간격','하루 평균','흙을 만져보세요: 표면 2–3cm가 마르면 물주기 (다육이는 완전히 마른 뒤). 물량은 화분 크기 기준 추정입니다.','이 기후의 흔한 병해충','이 식물에서 주의','예방과 처리','식용 식물: 수확 전에 농약을 중단하고 먹기 전에 씻으세요.','지금 당신 장소에 쉬운 식물','당신의 기후 (월평균, 실시간 날씨 아님)','이번 달 평균 온도','습도','우기','실내','발코니','정원 / 실외','북반구','남반구','실내','실외','실내 / 실외','약한 빛','중간 빛','밝은 빛','직사광선','열대','아열대','온대','지중해성','건조','한랭','여름','겨울','연중','씨앗 파종','모종 구매','삽목','포기나누기','덩이줄기 / 구근 심기','주','일','cm','사용법','도시(또는 기후대), 장소, 햇빛을 고르고 식물을 선택하세요. 이번 달 적합도, 심는 법, 화분 크기별 물량 ml를 계산합니다.','보라보라 같은 열대에서는 바질, 고추, 생강, 토란이 잘 자라지만 진딧물, 온실가루이, 뿌리썩음이 흔합니다 — 통풍 간격을 두고 밤에는 잎을 적시지 마세요. 추운 겨울 토마토와 바질은 기다리거나 실내로.','물주기 원칙: 대부분 흙이 살짝 마른 뒤가 좋아요. 과습이 부족보다 더 죽입니다. 화분 배수구 필수.','기후는 장기 월평균 근사값이며 실시간 날씨가 아닙니다. 품종과 환경에 맞게 조정하세요.']
UI['zh-Hans']=['法语听力练习','更多免费工具','你住在哪里？','城市（输入搜索）','例如：台北、巴黎、波拉波拉','气候区','半球','种植地点','日照（小时/天）','月份','目前温度 °C（可不填）','盆径（公分）','植物','最容易种的植物','难度','光照','适温','浇水','你的种植计划','适合度评分','现在很适合在这里种','可以种，需要多照顾','现在比较难，需要额外保护','现在不适合，等对的季节或改室内种','最佳种植方式','间距','种植深度','施肥','每次浇水','浇水间隔','平均每天','先摸土：表土 2–3 公分干了再浇（多肉等全干）。水量依盆径估算，请依土壤与排水调整。','这个气候常见病虫害','这株植物要留意','预防与处理','食用植物：采收前务必停药，食用前清洗干净。','现在最适合你住处的植物','你的气候（月平均值，非即时天气）','本月平均温度','湿度','雨季','室内','阳台','庭院／户外','北半球','南半球','室内','室外','室内／室外皆可','低光','中光','明亮光','全日照','热带','亚热带','温带','地中海型','干燥','寒带','夏季','冬季','全年','播种','买苗种植','扦插','分株','种块茎／球茎','周','天','公分','使用方式','选你的城市（或气候区）、种植地点与日照，再选植物。指南会评分这个月适不适合、怎么种最好，并依盆径算出每次浇多少 ml。','波拉波拉这类热带地区，罗勒、辣椒、姜、芋头长得好，但蚜虫、粉虱、根腐常见——保持通风间距，夜晚不要弄湿叶片。寒冷冬天番茄和罗勒要等季节或移到室内。','浇水原则：多数植物喜欢土微干再浇，浇太多比浇太少更容易死。盆子一定要有排水孔。','气候数字为长期月平均约值，非即时天气。品种与微气候不同，请观察植物状态调整。']
UI['ar']=['تدريب الاستماع للفرنسية','المزيد من الأدوات المجانية','أين تسكن؟','المدينة (اكتب للبحث)','مثال: تايبيه، باريس، بورا بورا','المنطقة المناخية','نصف الكرة','مكان الزراعة','الشمس (ساعة/يوم)','الشهر','الحرارة الحالية °C (اختياري)','قطر الأصيص (سم)','النبات','أسهل النباتات للزراعة','الصعوبة','الضوء','الحرارة المثالية','الري','خطة الزراعة الخاصة بك','درجة الملاءمة','وقت ممتاز لزراعته هنا','يمكن زراعته هنا مع العناية','صعب الآن — يحتاج حماية','غير مناسب الآن؛ انتظر الموسم أو ازرع داخل المنزل','أفضل طريقة للزراعة','المسافة','عمق الزراعة','السماد','الماء في كل مرة','الري كل','المتوسط يوميًا','المس التربة: اسقِ فقط عندما تجف أول 2–3 سم (العصاريات: جافة تمامًا). الكميات تقديرية حسب الأصيص.','الآفات والأمراض الشائعة في هذا المناخ','انتبه في هذا النبات','الوقاية والعلاج','نبات صالح للأكل: أوقف المبيدات قبل الحصاد بوقت كافٍ واغسل قبل الأكل.','أسهل النباتات لمكانك الآن','مناخك (متوسط شهري، ليس طقسًا مباشرًا)','متوسط حرارة هذا الشهر','الرطوبة','موسم المطر','داخلي','شرفة','حديقة / خارجي','شمالي','جنوبي','داخلي','خارجي','داخلي / خارجي','ضوء قليل','ضوء متوسط','ضوء ساطع','شمس كاملة','استوائي','شبه استوائي','معتدل','متوسطي','جاف','بارد','صيف','شتاء','طوال العام','زرع البذور','شراء شتلة','عقلة','تقسيم','زرع درنة / بصلة','أسابيع','أيام','سم','كيف يعمل','اختر مدينتك (أو المنطقة المناخية) والمكان والشمس، ثم نباتًا. يقيم الدليل الملاءمة هذا الشهر وطريقة الزراعة وكمية الماء بالمل حسب الأصيص.','في المناطق الاستوائية مثل بورا بورا يزدهر الريحان والفلفل والزنجبيل والقلقاس، لكن المن والذبابة البيضاء وتعفن الجذور شائعة — اترك مسافة للهواء وأوراقًا جافة ليلًا. في الشتاء البارد تنتظر الطماطم والريحان أو تدخل المنزل.','قاعدة الري: معظم النباتات تحب تربة جافة قليلًا بين الريات؛ الماء الزائد يقتل أكثر من القليل. أصيص بفتحات تصريف دائمًا.','المناخ متوسطات شهرية تقريبية، ليس طقسًا مباشرًا. عدّل حسب الصنف والمناخ المحلي.']
UI['hi']=['फ़्रेंच सुनने का अभ्यास','और मुफ़्त उपकरण','आप कहाँ रहते हैं?','शहर (खोजने के लिए लिखें)','जैसे ताइपे, पेरिस, बोरा बोरा','जलवायु क्षेत्र','गोलार्ध','उगाने की जगह','धूप (घंटे/दिन)','महीना','वर्तमान तापमान °C (वैकल्पिक)','गमले का व्यास (cm)','पौधा','सबसे आसान पौधे','कठिनाई','रोशनी','आदर्श तापमान','पानी देना','आपकी बागवानी योजना','उपयुक्तता स्कोर','यहाँ उगाने का बढ़िया समय','देखभाल से यहाँ उग सकता है','अभी कठिन — extra सुरक्षा चाहिए','अभी उपयुक्त नहीं; मौसम का इंतज़ार करें या घर के अंदर उगाएँ','लगाने का सबसे अच्छा तरीका','दूरी','लगाने की गहराई','खाद','हर बार पानी','पानी हर','रोज़ औसत','मिट्टी छूकर देखें: ऊपर के 2–3 cm सूखने पर ही पानी दें (रसदार पौधे पूरी तरह सूखने पर)। मात्रा गमले के आकार का अनुमान है।','इस जलवायु के आम कीट व रोग','इस पौधे पर ध्यान दें','रोकथाम और उपचार','खाने योग्य पौधा: कटाई से काफी पहले कीटनाशक बंद करें, खाने से पहले धोएँ।','आपकी जगह के लिए अभी सबसे आसान पौधे','आपकी जलवायु (मासिक औसत, लाइव मौसम नहीं)','इस महीने औसत तापमान','नमी','बरसात का मौसम','घर के अंदर','बालकनी','बगीचा / बाहर','उत्तरी','दक्षिणी','अंदर','बाहर','अंदर / बाहर','कम रोशनी','मध्यम रोशनी','तेज़ रोशनी','पूरी धूप','उष्णकटिबंधीय','उपोष्ण','समशीतोष्ण','भूमध्यसागरीय','शुष्क','ठंडा','गर्मी','सर्दी','साल भर','बीज बोना','पौध खरीदना','कलम','विभाजन','कंद / बल्ब लगाना','सप्ताह','दिन','cm','कैसे काम करता है','अपना शहर (या जलवायु क्षेत्र), जगह और धूप चुनें, फिर पौधा। गाइड इस महीने की उपयुक्तता, लगाने का तरीका और गमले के अनुसार ml में पानी बताती है।','बोरा बोरा जैसे उष्ण क्षेत्रों में तुलसी/बेसिल, मिर्च, अदरक, अरबी अच्छी होती है, पर माहू, सफ़ेद मक्खी और जड़ सड़न आम है — हवा के लिए दूरी रखें, रात को पत्ते गीले न करें। ठंडी सर्दी में टमाटर और बेसिल इंतज़ार करें या अंदर आएँ।','पानी का नियम: ज़्यादातर पौधे बीच में हल्की सूखी मिट्टी पसंद करते हैं; ज़्यादा पानी कम से ज़्यादा मारता है। गमले में निकास छेद ज़रूर हो।','जलवायु दीर्घकालिक मासिक औसत (लगभग) है, लाइव मौसम नहीं। किस्म और स्थानीय माहौल अनुसार बदलें।']
UI['ru']=['Практика аудирования на французском','Ещё бесплатные инструменты','Где вы живёте?','Город (введите для поиска)','напр. Тайбэй, Париж, Бора-Бора','Климатическая зона','Полушарие','Место выращивания','Солнце (часов/день)','Месяц','Текущая температура °C (необязательно)','Диаметр горшка (см)','Растение','Самые лёгкие растения','Сложность','Свет','Идеальная температура','Полив','Ваш план посадки','Оценка пригодности','Отличное время выращивать здесь','Может расти здесь с уходом','Сейчас сложно — нужна защита','Сейчас не подходит; подождите сезон или выращивайте дома','Лучший способ посадки','Расстояние','Глубина посадки','Удобрение','Вода за раз','Поливать каждые','В среднем в день','Проверьте землю: поливайте, когда верхние 2–3 см сухие (суккуленты — полностью сухая). Объём — оценка по горшку.','Частые вредители и болезни в этом климате','Следите на этом растении','Профилактика и лечение','Съедобное растение: прекратите пестициды задолго до сбора, мойте перед едой.','Самые лёгкие растения для вашего места сейчас','Ваш климат (среднее за месяц, не погода в реальном времени)','Средняя температура в этом месяце','Влажность','Сезон дождей','В помещении','Балкон','Сад / улица','Северное','Южное','Внутри','Снаружи','Внутри / снаружи','Мало света','Средний свет','Яркий свет','Полное солнце','Тропический','Субтропический','Умеренный','Средиземноморский','Сухой','Холодный','Лето','Зима','Круглый год','Посев семян','Купить рассаду','Черенок','Деление','Посадить клубень / луковицу','недель','дней','см','Как это работает','Выберите город (или климатическую зону), место и солнце, затем растение. Гид оценит пригодность в этом месяце, способ посадки и воду в мл по вашему горшку.','В тропиках, как Бора-Бора, базилик, перец, имбирь и таро процветают, но тля, белокрылка и корневая гниль обычны — оставляйте воздух, листья ночью сухие. Холодной зимой томат и базилик ждут или переезжают в дом.','Правило полива: большинство любит слегка сухую землю между поливами; перелив убивает чаще недолива. Горшок всегда с дренажом.','Климат — долгосрочные месячные средние (примерно), не живая погода. Подстраивайте под сорт и микроклимат.']
UI['id']=['Latihan Mendengarkan Bahasa Prancis','Alat gratis lainnya','Anda tinggal di mana?','Kota (ketik untuk mencari)','mis. Taipei, Paris, Bora Bora','Zona iklim','Belahan bumi','Tempat tanam','Matahari (jam/hari)','Bulan','Suhu saat ini °C (opsional)','Diameter pot (cm)','Tanaman','Tanaman paling mudah','Kesulitan','Cahaya','Suhu ideal','Penyiraman','Rencana tanam Anda','Skor kesesuaian','Waktu bagus menanam di sini','Bisa tumbuh di sini dengan perawatan','Sulit sekarang — perlu perlindungan','Tidak cocok sekarang; tunggu musim atau tanam di dalam','Cara tanam terbaik','Jarak','Kedalaman tanam','Pupuk','Air tiap siram','Siram tiap','Rata-rata per hari','Sentuh tanah: siram hanya jika 2–3 cm teratas kering (sukulen: kering total). Jumlah perkiraan menurut pot.','Hama & penyakit umum di iklim ini','Waspadai pada tanaman ini','Pencegahan & penanganan','Tanaman pangan: hentikan pestisida jauh sebelum panen, cuci sebelum makan.','Tanaman termudah untuk tempat Anda sekarang','Iklim Anda (rata-rata bulanan, bukan cuaca langsung)','Suhu rata-rata bulan ini','Kelembapan','Musim hujan','Dalam ruangan','Balkon','Kebun / luar','Utara','Selatan','Dalam','Luar','Dalam / luar','Cahaya rendah','Cahaya sedang','Cahaya terang','Matahari penuh','Tropis','Subtropis','Sedang','Mediterania','Kering','Dingin','Musim panas','Musim dingin','Sepanjang tahun','Tabur benih','Beli bibit','Stek','Pembagian rumpun','Tanam umbi','minggu','hari','cm','Cara kerja','Pilih kota (atau zona iklim), tempat dan matahari, lalu tanaman. Panduan menilai kesesuaian bulan ini, cara tanam, dan air ml menurut pot Anda.','Di tropis seperti Bora Bora, basil, cabai, jahe, talas subur, tetapi kutu daun, kutu kebul, busuk akar umum — beri jarak udara, daun kering malam hari. Musim dingin, tomat dan basil menunggu atau masuk rumah.','Aturan siram: kebanyakan suka tanah agak kering di antara siraman; kebanyakan air lebih mematikan daripada kekurangan. Pot selalu berlubang drainase.','Iklim rata-rata bulanan jangka panjang (kira-kira), bukan cuaca langsung. Sesuaikan varietas dan iklim mikro.']
UI['tr']=['Fransızca Dinleme Pratiği','Daha fazla ücretsiz araç','Nerede yaşıyorsunuz?','Şehir (aramak için yazın)','örn. Taipei, Paris, Bora Bora','İklim kuşağı','Yarım küre','Yetiştirme yeri','Güneş (saat/gün)','Ay','Şu anki sıcaklık °C (isteğe bağlı)','Saksı çapı (cm)','Bitki','Yetiştirmesi en kolay bitkiler','Zorluk','Işık','İdeal sıcaklık','Sulama','Dikim planınız','Uygunluk puanı','Burada yetiştirmek için harika zaman','Bakımla burada büyüyebilir','Şimdi zor — ekstra koruma gerek','Şimdi uygun değil; mevsimi bekleyin veya içerde yetiştirin','En iyi dikim yolu','Aralık','Dikim derinliği','Gübre','Her sulamada su','Sulama aralığı','Günde ortalama','Toprağa dokunun: üst 2–3 cm kuruysa sulayın (sukulentler tamamen kuru). Miktarlar saksıya göre tahmindir.','Bu iklimde yaygın zararlı ve hastalıklar','Bu bitkide dikkat','Önleme ve tedavi','Yenilebilir bitki: hasattan çok önce ilacı bırakın, yemeden yıkayın.','Şimdi yeriniz için en kolay bitkiler','İkliminiz (aylık ortalama, canlı hava değil)','Bu ay ortalama sıcaklık','Nem','Yağmur mevsimi','İç mekân','Balkon','Bahçe / dışarı','Kuzey','Güney','İç','Dış','İç / dış','Az ışık','Orta ışık','Parlak ışık','Tam güneş','Tropikal','Subtropikal','Ilıman','Akdeniz','Kurak','Soğuk','Yaz','Kış','Yıl boyu','Tohum ekin','Fide alın','Çelik','Ayırma','Yumru / soğan dikin','hafta','gün','cm','Nasıl çalışır','Şehrinizi (veya iklim kuşağını), yeri ve güneşi seçin, sonra bitkiyi. Rehber bu ay uygunluğu, dikim yolunu ve saksınıza göre ml suyu puanlar.','Bora Bora gibi tropiklerde fesleğen, biber, zencefil, taro iyi olur ama yaprak biti, beyaz sinek, kök çürümesi yaygındır — hava için aralık bırakın, yapraklar gece kuru olsun. Soğuk kışta domates ve fesleğen bekler veya içeri girer.','Sulama kuralı: çoğu arada hafif kuru toprak sever; fazla su azdan daha çok öldürür. Saksı her zaman drenajlı olsun.','İklim uzun dönem aylık ortalamalardır (yaklaşık), canlı hava değildir. Çeşit ve mikro iklime göre ayarlayın.']
for c,v in UI.items(): assert len(v)==len(UI_KEYS),(c,len(v),len(UI_KEYS))
assert set(UI)=={c for c,_ in LANGS}

# pest names per lang (fallback en)
PESTS=['aphid','whitefly','scale','mealybug','spidermite','thrips','slug','rootrot','powderymildew','downymildew','anthracnose','blight','rust','leafspot','sootymold','fruitfly','hornworm','cucumberbeetle','beanbeetle']
PEST_NAMES={
'en':['aphids','whitefly','scale insects','mealybugs','spider mites','thrips','slugs/snails','root rot','powdery mildew','downy mildew','anthracnose','blight','rust','leaf spot','sooty mold','fruit flies','hornworms','cucumber beetles','bean beetles'],
'zh-Hant':['蚜蟲','粉蝨','介殼蟲','粉介殼蟲','紅蜘蛛','薊馬','蝸牛/蛞蝓','根腐病','白粉病','露菌病','炭疽病','疫病','鏽病','葉斑病','煤煙病','果實蠅','天蛾幼蟲','瓜葉蟲','豆象'],
'zh-Hans':['蚜虫','粉虱','介壳虫','粉介壳虫','红蜘蛛','蓟马','蜗牛/蛞蝓','根腐病','白粉病','霜霉病','炭疽病','疫病','锈病','叶斑病','煤烟病','果实蝇','天蛾幼虫','瓜叶虫','豆象'],
'fr':['pucerons','aleurodes','cochenilles','cochenilles farineuses','araignées rouges','thrips','limaces/escargots','pourriture des racines','oïdium','mildiou','anthracnose','mildiou tardif','rouille','taches foliaires','fumagine','mouches des fruits','sphinx','chrysomèles du concombre','chrysomèles du haricot'],
'de':['Blattläuse','Weiße Fliege','Schildläuse','Wollläuse','Spinnmilben','Thripse','Schnecken','Wurzelfäule','Echter Mehltau','Falscher Mehltau','Anthraknose','Kraut- und Braunfäule','Rost','Blattflecken','Rußtau','Fruchtfliegen','Schwärmerraupen','Gurkenkäfer','Bohnenkäfer'],
'es':['pulgones','mosca blanca','cochinillas','cochinilla algodonosa','araña roja','trips','babosas/caracoles','pudrición de raíz','oídio','mildiu','antracnosis','tizón','roya','mancha foliar','negrilla','moscas de la fruta','gusanos cuerno','escarabajos del pepino','escarabajos del frijol'],
'pt':['pulgões','mosca-branca','cochonilhas','cochonilha-farinhenta','ácaro-aranha','tripes','lesmas/caracóis','podridão de raiz','oídio','míldio','antracnose','requeima','ferrugem','mancha foliar','fumagina','moscas-das-frutas','lagartas','vaquinhas','vaquinhas-do-feijão'],
'it':['afidi','mosca bianca','cocciniglie','cocciniglia cotonosa','ragnetto rosso','tripidi','lumache','marciume radicale','oidio','peronospora','antracnosi','peronospora tardiva','ruggine','macchie fogliari','fumaggine','mosche della frutta','sfingi','coleotteri del cetriolo','coleotteri del fagiolo'],
'nl':['bladluizen','witte vlieg','schildluizen','wolluizen','spint','trips','slakken','wortelrot','echte meeldauw','valse meeldauw','anthracnose','phytophthora','roest','bladvlekken','roetdauw','fruitvliegen','pijlstaartrupsen','komkommerkevers','bonenkevers'],
'ja':['アブラムシ','コナジラミ','カイガラムシ','コナカイガラムシ','ハダニ','アザミウマ','ナメクジ/カタツムリ','根腐れ','うどんこ病','べと病','炭疽病','疫病','さび病','葉斑病','すす病','ミバエ','スズメガ幼虫','ウリハムシ','マメコガネ'],
'ko':['진딧물','온실가루이','깍지벌레','가루깍지벌레','응애','총채벌레','달팽이','뿌리썩음병','흰가루병','노균병','탄저병','역병','녹병','잎무늬병','그을음병','과실파리','박각시나방 애벌레','오이잎벌레','콩잎벌레'],
'ar':['المن','الذبابة البيضاء','الحشرات القشرية','البق الدقيقي','العناكب الحمراء','التربس','القواقع','تعفن الجذور','البياض الدقيقي','البياض الزغبي','الأنثراكنوز','اللفحة','الصدأ','تبقع الأوراق','العفن الأسود','ذباب الفاكهة','يرقات العث','خنافس الخيار','خنافس الفاصوليا'],
'hi':['माहू','सफ़ेद मक्खी','शल्क कीट','मीलिबग','मकड़ी घुन','थ्रिप्स','घोंघे','जड़ सड़न','चूर्णिल आसिता','मृदुरोमिल आसिता','एन्थ्रेक्नोज','झुलसा','रतुआ','पत्ती धब्बा','काली फफूंद','फल मक्खी','हॉर्नवर्म','खीरा भृंग','सेम भृंग'],
'ru':['тля','белокрылка','щитовки','мучнистый червец','паутинный клещ','трипсы','слизни/улитки','корневая гниль','мучнистая роса','ложная мучнистая роса','антракноз','фитофтороз','ржавчина','пятнистость листьев','сажистый гриб','плодовые мухи','гусеницы бражника','огуречные жуки','фасолевые жуки'],
'id':['kutu daun','kutu kebul','kutu sisik','kutu putih','tungau laba-laba','thrips','siput','busuk akar','embun tepung','embun bulu','antraknosa','hawar','karat daun','bercak daun','jelaga','lalat buah','ulat tanduk','kumbang mentimun','kumbang kacang'],
'tr':['yaprak biti','beyaz sinek','kabuklu bit','unlubit','kırmızı örümcek','trips','sümüklü böcek','kök çürümesi','külleme','mildiyö','antrakoz','mildiyö (geç)','pas','yaprak lekesi','isli küf','meyve sineği','boynuzlu tırtıl','salatalık böceği','fasulye böceği'],
}
for c,v in PEST_NAMES.items(): assert len(v)==len(PESTS),c
# prevention / fertilizer / method detail texts
EXTRA={
'en':{'prevent':'Space plants for airflow, water the soil not the leaves, remove sick leaves, check leaf undersides weekly. Wash insects off with water or insecticidal soap; use sticky traps for whitefly; copper/sulfur sprays only as label directs.','fert':'Feed every {n} weeks in growing season (half-strength balanced fertilizer); pause in winter dormancy.','method':'{m}: depth about {d} cm, spacing {s} cm, loose well-draining soil with compost. Water in after planting.'},
'zh-Hant':{'prevent':'保持間距通風、澆土不澆葉、剪除病葉、每週檢查葉背。蟲可用水沖或肥皂水（殺蟲皂）處理，粉蝨用黃色黏蟲板；銅劑/硫磺依標籤使用。','fert':'生長季每 {n} 週施肥一次（均衡肥半濃度），冬季休眠期暫停。','method':'{m}：深度約 {d} 公分、間距 {s} 公分，疏鬆排水好的土加堆肥，種後澆透定根水。'},
'fr':{'prevent':'Espacez pour l’air, arrosez la terre pas les feuilles, retirez les feuilles malades, vérifiez le dessous chaque semaine. Lavez les insectes à l’eau ou au savon insecticide ; pièges jaunes pour aleurodes ; cuivre/soufre selon étiquette.','fert':'Nourrissez toutes les {n} semaines en saison (engrais équilibré demi-dose) ; pause en dormance hivernale.','method':'{m} : profondeur environ {d} cm, espacement {s} cm, terre meuble drainante avec compost. Arrosez après plantation.'},
'de':{'prevent':'Abstand für Luft, Erde statt Blätter gießen, kranke Blätter entfernen, Blattunterseiten wöchentlich prüfen. Insekten mit Wasser oder Insektizidseife abwaschen; Gelbtafeln gegen Weiße Fliege; Kupfer/Schwefel nur nach Etikett.','fert':'In der Wachstumszeit alle {n} Wochen düngen (halbe Dosis), im Winter pausieren.','method':'{m}: Tiefe ca. {d} cm, Abstand {s} cm, lockere drainierte Erde mit Kompost. Nach dem Pflanzen angießen.'},
'es':{'prevent':'Deja aire entre plantas, riega la tierra no las hojas, retira hojas enfermas, revisa el envés cada semana. Lava insectos con agua o jabón insecticida; trampas amarillas para mosca blanca; cobre/azufre según etiqueta.','fert':'Abona cada {n} semanas en temporada (media dosis), pausa en dormancia invernal.','method':'{m}: profundidad unos {d} cm, distancia {s} cm, tierra suelta con drenaje y compost. Riega tras plantar.'},
'pt':{'prevent':'Espaçe para ventilar, regue a terra não as folhas, retire folhas doentes, veja o verso semanalmente. Lave insetos com água ou sabão inseticida; armadilhas amarelas para mosca-branca; cobre/enxofre conforme rótulo.','fert':'Adube a cada {n} semanas na estação (meia dose), pause no inverno.','method':'{m}: profundidade cerca de {d} cm, espaçamento {s} cm, terra solta com drenagem e composto. Regue após plantar.'},
'it':{'prevent':'Spazio per l’aria, annaffia la terra non le foglie, rimuovi foglie malate, controlla il retro ogni settimana. Lava insetti con acqua o sapone insetticida; trappole gialle per mosca bianca; rame/zolfo da etichetta.','fert':'Concima ogni {n} settimane in stagione (mezza dose), pausa in inverno.','method':'{m}: profondità circa {d} cm, distanza {s} cm, terra sciolta drenante con compost. Annaffia dopo aver piantato.'},
'nl':{'prevent':'Ruimte voor lucht, geef grond water geen bladeren, verwijder zieke bladeren, controleer onderkant wekelijks. Was insecten weg met water of insectenzeep; gele vallen voor witte vlieg; koper/zwavel volgens etiket.','fert':'Voed elke {n} weken in groeiseizoen (halve dosis), pauze in winterrust.','method':'{m}: diepte ongeveer {d} cm, afstand {s} cm, losse drainerende grond met compost. Water na planten.'},
'ja':{'prevent':'風通しの間隔、水は葉でなく土へ、病葉を除去、週1回葉裏確認。虫は水や殺虫石鹸で洗い流し、コナジラミには黄色粘着板。銅・硫黄剤はラベル通り。','fert':'生育期は{n}週間ごとに施肥（半量）、冬の休眠期は休止。','method':'{m}：深さ約{d}cm、間隔{s}cm、水はけのよい土に堆肥。植えたらたっぷり水やり。'},
'ko':{'prevent':'통풍 간격, 잎이 아닌 흙에 물주기, 병든 잎 제거, 매주 잎 뒷면 확인. 벌레는 물이나 살충비누로 씻고, 온실가루이는 노란 끈끈이 트랩. 구리/유황은 라벨대로.','fert':'생육기 {n}주마다 시비(절반 농도), 겨울 휴면기 중단.','method':'{m}: 깊이 약 {d}cm, 간격 {s}cm, 배수 좋은 흙에 퇴비. 심은 뒤 물주기.'},
'zh-Hans':{'prevent':'保持间距通风、浇土不浇叶、剪除病叶、每周检查叶背。虫可用水冲或肥皂水处理，粉虱用黄色粘虫板；铜剂/硫磺依标签使用。','fert':'生长季每 {n} 周施肥一次（均衡肥半浓度），冬季休眠期暂停。','method':'{m}：深度约 {d} 公分、间距 {s} 公分，疏松排水好的土加堆肥，种后浇透定根水。'},
'ar':{'prevent':'اترك مسافة للهواء، اسقِ التربة لا الأوراق، أزل الأوراق المريضة، افحص أسفل الأوراق أسبوعيًا. اغسل الحشرات بالماء أو صابون مبيد؛ مصائد صفراء للذبابة البيضاء؛ النحاس/الكبريت حسب الملصق.','fert':'سمّد كل {n} أسابيع في موسم النمو (نصف الجرعة)، وتوقف في سكون الشتاء.','method':'{m}: عمق نحو {d} سم، مسافة {s} سم، تربة خفيفة جيدة الصرف مع سماد عضوي. اسقِ بعد الزراعة.'},
'hi':{'prevent':'हवा के लिए दूरी, पत्तों पर नहीं मिट्टी में पानी, बीमार पत्ते हटाएँ, हर हफ़्ते पत्तों के नीचे देखें। कीट पानी या कीटनाशक साबुन से धोएँ; सफ़ेद मक्खी के लिए पीले ट्रैप; तांबा/गंधक लेबल अनुसार।','fert':'वृद्धि मौसम में हर {n} सप्ताह खाद (आधी मात्रा), सर्दी में रोकें।','method':'{m}: गहराई लगभग {d} cm, दूरी {s} cm, ढीली निकास वाली मिट्टी खाद सहित। लगाने के बाद पानी दें।'},
'ru':{'prevent':'Расстояние для воздуха, поливайте землю не листья, удаляйте больные листья, проверяйте низ листьев еженедельно. Смывайте насекомых водой или инсектицидным мылом; жёлтые ловушки от белокрылки; медь/сера по этикетке.','fert':'Подкармливайте каждые {n} недель в сезон (половина дозы), зимой пауза.','method':'{m}: глубина около {d} см, расстояние {s} см, рыхлая дренированная земля с компостом. Полейте после посадки.'},
'id':{'prevent':'Beri jarak udara, siram tanah bukan daun, buang daun sakit, periksa bawah daun tiap minggu. Cuci serangga dengan air atau sabun insektisida; perangkap kuning untuk kutu kebul; tembaga/belerang sesuai label.','fert':'Pupuk tiap {n} minggu musim tumbuh (setengah dosis), berhenti musim dingin.','method':'{m}: kedalaman sekitar {d} cm, jarak {s} cm, tanah gembur berdrainase dengan kompos. Siram setelah tanam.'},
'tr':{'prevent':'Hava için aralık, yaprağa değil toprağa su, hasta yaprakları alın, yaprak altını haftalık kontrol edin. Böcekleri su veya böcek sabunuyla yıkayın; beyaz sineğe sarı tuzak; bakır/kükürt etikete göre.','fert':'Büyüme mevsiminde {n} haftada bir gübre (yarı doz), kışın ara.','method':'{m}: derinlik yaklaşık {d} cm, aralık {s} cm, kompostlu gevşek drenajlı toprak. Diktikten sonra sulayın.'},
}

def url_for(code): return 'https://toolingua.com/'+(dict(LANGS)[code]+'/' if dict(LANGS)[code] else '')+SLUG+'/'
def hreflangs():
    s=''.join(f'<link rel="alternate" hreflang="{c}" href="{url_for(c)}" />\n' for c,_ in LANGS)
    return s+f'<link rel="alternate" hreflang="x-default" href="{url_for("en")}" />\n'
tmpl=open(BASE+'/percentage-calculator/index.html').read()
CSS=re.search(r'<style>(.*?)</style>',tmpl,re.S).group(1)
NAV_JS=re.search(r'<script>\(function\(\)\{var CODE=.*?</script>',tmpl,re.S).group(0)
CORE_JS=re.search(r'(const LANGS=.*?speechSynthesis\.speak\(u\);return true;\})',tmpl,re.S).group(1)
CORE_JS=re.sub(r'const I18N=\{.*?\};\n','',CORE_JS,count=1,flags=re.S)
calc=open(BASE+'/calculators.html').read()
ALL_SLUGS=sorted(set(re.findall(r'href="\./([a-z0-9-]+)/"',calc)))
def tool_name(code,slug):
    path=dict(LANGS)[code]
    p=f"{BASE}/{path}/{slug}/index.html" if path else f"{BASE}/{slug}/index.html"
    if os.path.exists(p):
        m=re.search(r'<h1>(.*?)</h1>',open(p).read(),re.S)
        if m: return html.unescape(m.group(1))
    return slug.replace('-',' ').title()

BODY='''
<section class="calc"><h2 data-i18n="where"></h2>
<div class="grid">
<label class="f"><span data-i18n="city"></span><input type="text" id="citySearch" list="cityList" autocomplete="off"><datalist id="cityList"></datalist></label>
<label class="f"><span data-i18n="city"></span><select id="citySel"></select></label>
<label class="f"><span data-i18n="climate"></span><select id="zoneSel"></select></label>
<label class="f"><span data-i18n="hemi"></span><select id="hemiSel"><option value="N"></option><option value="S"></option></select></label>
<label class="f"><span data-i18n="place"></span><select id="placeSel"><option value="indoor"></option><option value="balcony"></option><option value="garden"></option></select></label>
<label class="f"><span data-i18n="sun"></span><input type="number" id="sunH" value="6" step="0.5" min="0" max="14"></label>
<label class="f"><span data-i18n="month"></span><select id="monthSel"></select></label>
<label class="f"><span data-i18n="curTemp"></span><input type="number" id="curTemp" step="any" placeholder="—"></label>
<label class="f"><span data-i18n="pot"></span><input type="number" id="potD" value="20" step="1" min="5" max="100"></label>
<label class="f"><span data-i18n="plant"></span><select id="plantSel"></select></label>
</div>
<p class="muted" id="climateInfo"></p>
<div class="result" id="out"></div>
<p class="muted" id="soilNote"></p>
</section>
<section class="calc"><h2 data-i18n="topHere"></h2><div id="topList"></div></section>
<section class="calc"><h2 data-i18n="easy"></h2><div class="scrollx"><table id="plantTable"></table></div></section>
<p class="muted" data-i18n="dataNote"></p>
'''
JS=r'''
const PLANTS=__PLANTS__,CITIES=__CITIES__,PLANT_PESTS=__PP__,ZONE_PESTS=__ZP__,PEST_NAMES=__PN__,EXTRA=__EXTRA__;
const $=id=>document.getElementById(id);
const ZONES=['tropical','subtropical','temperate','mediterranean','arid','cold'];
let cityIdx=3; // Bora Bora default
function pname(p){const i=curLang==='zh-Hant'?3:curLang==='zh-Hans'?4:curLang==='fr'?5:2;return p[i]+' ('+p[1]+')';}
function pestName(code){const names=PEST_NAMES[curLang]||PEST_NAMES.en;const idx=__PESTCODES__.indexOf(code);return names[idx]||code;}
function zoneTemp(zone,month,hemi){const base={tropical:27,subtropical:22,temperate:14,mediterranean:18,arid:25,cold:2}[zone];
 const season=Math.cos((month-(hemi==='N'?7:1))/12*2*Math.PI);const amp={tropical:1,subtropical:6,temperate:10,mediterranean:7,arid:8,cold:13}[zone];
 return Math.round(base+season*amp);}
function env(){const city=cityIdx>=0?CITIES[cityIdx]:null;const zone=$('zoneSel').value;const hemi=$('hemiSel').value;
 const month=+$('monthSel').value;const override=parseFloat($('curTemp').value);
 const temp=isNaN(override)?(city?city[5][month]:zoneTemp(zone,month,hemi)):override;
 return {city,zone,hemi,month,temp,humidity:city?city[6]:(zone==='tropical'?'high':zone==='arid'?'low':'med'),
 place:$('placeSel').value,sun:parseFloat($('sunH').value)||0,pot:Math.max(5,parseFloat($('potD').value)||20)};}
function scorePlant(p,e){let s=0;
 if(e.temp>=p[9]&&e.temp<=p[10])s+=45;else{const d=e.temp<p[9]?p[9]-e.temp:e.temp-p[10];s+=Math.max(0,45-d*6);}
 const need={low:2,med:4,high:6,full:7}[p[8]];
 if(e.sun>=need)s+=25;else s+=Math.max(0,25-(need-e.sun)*7);
 const placeOk=p[7]==='both'||(p[7]==='in'&&e.place!=='garden')||(p[7]==='out'&&e.place!=='indoor');
 s+=placeOk?20:4;
 if(e.humidity==='high'&&p[11]<=1)s+=2;else if(e.humidity==='low'&&p[11]>=5)s+=2;else s+=10;
 return Math.round(Math.min(100,s));}
function watering(p,e){const soilVol=Math.PI*Math.pow(e.pot/2,2)*(e.pot*0.75);
 const frac=[0,0.06,0.10,0.15,0.20,0.26][p[11]];
 let adj=1;if(e.temp>30)adj*=1.25;else if(e.temp>26)adj*=1.1;else if(e.temp<15)adj*=0.65;else if(e.temp<20)adj*=0.85;
 if(e.humidity==='low')adj*=1.15;if(e.humidity==='high')adj*=0.9;if(e.place==='garden')adj*=1.15;if(e.place==='indoor')adj*=0.9;
 const ml=Math.max(10,Math.round(soilVol*frac*adj/10)*10);
 let interval=p[12];if(e.temp>30)interval*=0.7;else if(e.temp>26)interval*=0.85;else if(e.temp<15)interval*=1.6;else if(e.temp<20)interval*=1.25;
 if(e.humidity==='high')interval*=1.2;if(e.humidity==='low')interval*=0.85;if(e.place==='indoor')interval*=1.15;
 interval=Math.max(1,Math.round(interval*10)/10);
 return {ml,interval,daily:Math.round(ml/interval)};}
function calc(){const e=env();const p=PLANTS[+$('plantSel').value];const sc=scorePlant(p,e);const w=watering(p,e);
 const verdict=sc>=75?t('verdictGreat'):sc>=55?t('verdictOk'):sc>=35?t('verdictHard'):t('verdictNo');
 const ex=EXTRA[curLang]||EXTRA.en;
 const method=ex.method.replace('{m}',t(p[13])).replace('{d}',p[15]).replace('{s}',p[14]);
 const fert=ex.fert.replace('{n}',p[16]);
 const zp=(ZONE_PESTS[e.zone]||[]).map(pestName).join('、');
 const pp=(PLANT_PESTS[p[0]]||[]).map(pestName).join('、');
 $('climateInfo').textContent=t('climateInfo')+': '+(e.city?e.city[0]+', '+e.city[2]+' · ':'')+t(e.zone)+' · '+t('avgTemp')+' '+e.temp+'°C · '+t('humidity')+' '+t(e.humidity)+(e.city?' · '+t('rainy')+' '+t(e.city[7]):'');
 $('out').innerHTML='<b>'+pname(p)+'</b><br>'+t('score')+': <b>'+sc+'/100</b> — '+verdict+
 '<br>'+t('diff')+': '+'★'.repeat(p[6])+'☆'.repeat(5-p[6])+' · '+t(p[7])+' · '+t('light')+' '+t(p[8])+' · '+t('tempRange')+' '+p[9]+'–'+p[10]+'°C'+
 '<br><b>'+t('method')+'</b>: '+method+
 '<br><b>'+t('watering')+'</b>: '+t('perWater')+' <b>'+w.ml+' ml</b> · '+t('everyDays')+' '+w.interval+' '+t('days')+' · '+t('perDay')+' ≈ '+w.daily+' ml'+
 '<br><b>'+t('fert')+'</b>: '+fert+
 '<br><b>'+t('pestsHere')+'</b>: '+zp+
 '<br><b>'+t('plantPests')+'</b>: '+pp+
 '<br><b>'+t('prevent')+'</b>: '+ex.prevent+(p[17]?'<br>⚠ '+t('edibleWarn'):'');
 $('soilNote').textContent=t('soilNote');
 const ranked=PLANTS.map((pl,i)=>[scorePlant(pl,e),pl,i]).sort((a,b)=>b[0]-a[0]).slice(0,8);
 $('topList').innerHTML=ranked.map(([s,pl,i])=>'<p style="margin:.35em 0"><button type="button" class="ghost" data-plant="'+i+'">'+pname(pl)+'</button> '+s+'/100 · '+t('diff')+' '+'★'.repeat(pl[6])+'</p>').join('');
 document.querySelectorAll('[data-plant]').forEach(b=>b.onclick=()=>{$('plantSel').value=b.dataset.plant;calc();window.scrollTo({top:0,behavior:'smooth'});});
 buildTable(e);}
function buildTable(e){e=e||env();
 $('plantTable').innerHTML='<tr><th>'+t('plant')+'</th><th>'+t('diff')+'</th><th>'+t('place')+'</th><th>'+t('light')+'</th><th>'+t('tempRange')+'</th><th>'+t('score')+'</th></tr>'+
 PLANTS.map((p,i)=>'<tr><td><a href="#" data-p="'+i+'">'+pname(p)+'</a></td><td>'+'★'.repeat(p[6])+'</td><td>'+t(p[7])+'</td><td>'+t(p[8])+'</td><td>'+p[9]+'–'+p[10]+'°C</td><td>'+scorePlant(p,e)+'</td></tr>').join('');
 document.querySelectorAll('[data-p]').forEach(a=>a.onclick=ev=>{ev.preventDefault();$('plantSel').value=a.dataset.p;calc();window.scrollTo({top:0,behavior:'smooth'});});}
function fillCity(){const sel=$('citySel');sel.innerHTML='';
 CITIES.forEach((c,i)=>{const o=document.createElement('option');o.value=i;o.textContent=c[0]+' — '+c[2];sel.appendChild(o);});
 const none=document.createElement('option');none.value=-1;none.textContent='—';sel.appendChild(none);
 sel.value=cityIdx;
 $('cityList').innerHTML=CITIES.map(c=>'<option value="'+c[0]+'"><option value="'+c[1]+'">').join('');
 $('citySearch').placeholder=t('cityPh');}
function applyCity(){if(cityIdx<0)return;const c=CITIES[cityIdx];$('zoneSel').value=c[3];$('hemiSel').value=c[4];$('citySearch').value=c[0];}
function initPlant(){
 $('zoneSel').innerHTML=ZONES.map(z=>'<option value="'+z+'">'+t(z)+'</option>').join('');
 $('hemiSel').options[0].textContent=t('north');$('hemiSel').options[1].textContent=t('south');
 ['indoor','balcony','garden'].forEach((v,i)=>$('placeSel').options[i].textContent=t(v));
 const ms=$('monthSel');const curM=ms.value;ms.innerHTML='';
 for(let m=0;m<12;m++){const o=document.createElement('option');o.value=m;
  try{o.textContent=new Intl.DateTimeFormat(curLang,{month:'long'}).format(new Date(2026,m,1));}catch(e){o.textContent=m+1;}
  ms.appendChild(o);}
 ms.value=curM!==''?curM:new Date().getMonth();
 const ps=$('plantSel');const curP=ps.value;ps.innerHTML='';
 PLANTS.forEach((p,i)=>{const o=document.createElement('option');o.value=i;o.textContent=pname(p);ps.appendChild(o);});
 ps.value=curP!==''?curP:5; // basil
 fillCity();applyCity();calc();}
$('citySel').addEventListener('change',()=>{cityIdx=+$('citySel').value;applyCity();calc();});
$('citySearch').addEventListener('change',()=>{const q=$('citySearch').value.trim().toLowerCase();
 const i=CITIES.findIndex(c=>c[0].toLowerCase()===q||c[1]===q||c[0].toLowerCase().includes(q));
 if(i>=0){cityIdx=i;$('citySel').value=i;applyCity();}calc();});
['zoneSel','hemiSel','placeSel','monthSel','plantSel'].forEach(id=>$(id).addEventListener('change',calc));
['sunH','curTemp','potD'].forEach(id=>$(id).addEventListener('input',calc));
window.__onLang=function(){initPlant();};
initPlant();
'''.replace('__PLANTS__',json.dumps(PLANTS,ensure_ascii=False)).replace('__CITIES__',json.dumps(CITIES,ensure_ascii=False))\
 .replace('__PP__',json.dumps(PLANT_PESTS)).replace('__ZP__',json.dumps(ZONE_PESTS))\
 .replace('__PN__',json.dumps(PEST_NAMES,ensure_ascii=False)).replace('__EXTRA__',json.dumps(EXTRA,ensure_ascii=False))\
 .replace('__PESTCODES__',json.dumps(PESTS))

for code,path in LANGS:
    name=NAMES[code]; u=dict(zip(UI_KEYS,UI[code]))
    sub=u['seo1'].split('.')[0]+'.'
    title=f"{name} | Toolingua"
    meta=(u['seo1']+' '+u['seo2'])[:300]
    i18n={c:dict(zip(UI_KEYS,UI[c])) for c,_ in LANGS}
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

idx=open(BASE+'/index.html').read()
if SLUG not in idx:
    m=re.search(r'All free tools \((\d+)\)',idx)
    if m: idx=idx.replace(m.group(0),f'All free tools ({len(ALL_SLUGS)+2})')  # existing tools + DELF + this
    idx=idx.replace('</div></details>',f' · <a href="./{SLUG}/">{html.escape(NAMES["en"])}</a></div></details>',1)
    open(BASE+'/index.html','w').write(idx); print('homepage +1, count',len(ALL_SLUGS)+2)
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
for code,path in LANGS:
    fn='source.json' if code=='en' else code+'.json'
    p=ROOT+'/i18n/'+fn
    if not os.path.exists(p): continue
    d=json.load(open(p)); u=dict(zip(UI_KEYS,UI[code]))
    d.setdefault('tools',{})[SLUG]=dict(title=f"{NAMES[code]} | Toolingua",meta=(u['seo1']+' '+u['seo2'])[:300],h1=NAMES[code],sub=u['seo1'].split('.')[0]+'.',seo_html=f"<h2>{u['how']}</h2><p>{u['seo1']}</p><p>{u['seo2']}</p><p>{u['seo3']}</p>")
    json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
print('i18n json updated')
