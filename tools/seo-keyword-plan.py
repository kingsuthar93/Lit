"""Keyword plan: competitor findings + 60 article topics (10 weeks x 6).
Writes lpx/seed_keywords.json for the backend AI writer and keywords.json for the tracker."""
import json

# Who appeared in search results for each cluster (web search, Dec 2026).
COMP = {
    'erickshaw': 'IndiaMART, Flipkart, L&T-SuFin; brand pages: Livguard, Luminous; blog: Servotech (Sultan 51.2V posts)',
    'inverter': 'Luminous, Livguard, Lento (blog), SolarSquare (price blog), Loom Solar, Bajaj Finserv; IndiaMART, Moglix',
    'solar': 'Moglix (V-Tron, Musclegrid), IndustryBuying (Pulstron), IndiaMART, L&T-SuFin (Loom Solar), pv-magazine',
    'escooter': 'IndiaMART, Flipkart, L&T-SuFin (Antler, Massive), Volta Lithium Hub',
    'portable': 'EcoFlow (Flipkart/Amazon), Luminous Edge GO, Ambrane, On Spot Energy, Anker SOLIX',
    'ecycle': 'IndiaMART, Flipkart, Moglix (AshvaVolt), Voltebyk, Ecozaar blog (Hero Lectro)',
    'brand': 'IndiaMART, Blackridge Research & ELE Times "top manufacturers" lists, Lento, Hykon; Litpax only via ENF Solar listing',
    'haryana': 'IndiaMART (Likraft Sonipat, Abhi Solution Ambala, Fusion Power Gurugram), Loom Solar Faridabad, iPower Kundli, Sanvaru',
    'custom': 'IndiaMART, Robu (Orange), EAPL, Lithium-ion Power OEM (Tata Nexarc), BatteryInc',
}
PAGE = {
    'erickshaw': '/products/3-wheeler', 'inverter': '/catalogue#cat-inv', 'solar': '/products/inverter-battery-51-2v',
    'escooter': '/products/electric-bike-battery-48v', 'portable': '/products/portable-inverter-1000w', 'ecycle': '/products/e-cycle',
    'brand': '/about', 'haryana': '/contact', 'custom': '/products/custom',
}

# (cluster, keyword, intent, priority, article title, language)
T = [
 # week 1
 ('erickshaw','e rickshaw lithium battery price','commercial',1,'E-rickshaw lithium battery price in India (2026): what you pay for and why','en'),
 ('inverter','12v 100ah lithium battery price','commercial',1,'12V 100Ah lithium inverter battery price: what decides it, and how to compare','en'),
 ('erickshaw','lead acid vs lithium battery for e rickshaw','informational',1,'Lead-acid vs lithium battery for e-rickshaw: daily earnings, life and cost per km','en'),
 ('escooter','48v lithium battery for electric scooter','commercial',1,'48V lithium battery for electric scooters: fit, range and charging','en'),
 ('erickshaw','ई रिक्शा लिथियम बैटरी','commercial',1,'ई-रिक्शा लिथियम बैटरी: कीमत, लाइफ और सही बैटरी कैसे चुनें','hi'),
 ('brand','lithium battery manufacturer in india','commercial',1,'How to choose a lithium battery manufacturer in India: a buyer checklist','en'),
 # week 2
 ('erickshaw','e rickshaw battery life','informational',1,'How long does an e-rickshaw lithium battery last? Cycles, years and what shortens life','en'),
 ('inverter','lithium inverter battery for home','commercial',1,'Lithium inverter battery for home: is it worth switching from tubular?','en'),
 ('erickshaw','51.2v 105ah lithium battery','commercial',1,'51.2V 105Ah lithium battery for e-rickshaws: specs, energy and fit','en'),
 ('escooter','60v lithium battery for electric scooter','commercial',2,'60V lithium battery for electric scooters: range, Ah and compatibility','en'),
 ('haryana','lithium battery manufacturer in haryana','local',1,'Lithium battery manufacturing in Haryana: what to look for when buying locally','en'),
 ('inverter','लिथियम इन्वर्टर बैटरी','commercial',2,'लिथियम इन्वर्टर बैटरी: घर के लिए फायदे, बैकअप और सही साइज','hi'),
 # week 3
 ('erickshaw','e rickshaw battery charging time','informational',2,'E-rickshaw lithium battery charging time and correct charging habits','en'),
 ('inverter','24v lithium battery for inverter','commercial',2,'24V lithium battery for inverters: replacing two 12V tubular batteries','en'),
 ('solar','lifepo4 battery for solar home system','commercial',2,'LiFePO4 battery for a solar home system: how many kWh do you need?','en'),
 ('portable','portable power station india','commercial',1,'Portable power station in India: what size you need and what it can run','en'),
 ('erickshaw','60v lithium battery for e rickshaw','commercial',2,'60V lithium battery for e-rickshaws and e-loaders: when 60V makes sense','en'),
 ('custom','custom lithium battery pack manufacturer','commercial',2,'Custom lithium battery packs for OEMs: the specification sheet to prepare','en'),
 # week 4
 ('inverter','inverter battery backup time calculation','informational',1,'Inverter backup time calculator: worked examples for common Indian homes','en'),
 ('erickshaw','best battery for e rickshaw','commercial',1,'Best battery for an e-rickshaw: how to judge claims, warranty and BMS','en'),
 ('brand','lifepo4 battery manufacturer india','commercial',2,'What makes a good LiFePO4 battery pack: cells, BMS, welding and testing','en'),
 ('ecycle','electric cycle battery 36v','commercial',2,'36V electric cycle battery: Ah, range and replacement tips','en'),
 ('solar','51.2v lithium battery for solar','commercial',2,'51.2V lithium battery for solar and hybrid inverters: sizing and settings','en'),
 ('erickshaw','ई रिक्शा बैटरी कितने दिन चलती है','informational',2,'ई-रिक्शा बैटरी कितने साल चलती है? लेड-एसिड और लिथियम की तुलना','hi'),
 # week 5
 ('erickshaw','e rickshaw battery warranty','informational',2,'E-rickshaw battery warranty explained: what is covered and how to claim','en'),
 ('inverter','tubular vs lithium inverter battery','informational',1,'Tubular vs lithium inverter battery: an honest comparison for Indian homes','en'),
 ('solar','hybrid inverter lithium battery compatibility','informational',2,'Hybrid inverter and lithium battery compatibility: CAN, RS485 and settings','en'),
 ('portable','solar generator for home india','commercial',2,'Solar generator for home in India: portable power station vs inverter setup','en'),
 ('erickshaw','e loader battery','commercial',2,'E-loader battery guide: voltage, capacity and payload','en'),
 ('brand','lithium battery safety features','informational',2,'Lithium battery safety: the protections a good pack should have','en'),
 # week 6
 ('erickshaw','e rickshaw mileage per charge','informational',1,'E-rickshaw range per charge: how to calculate it for your route','en'),
 ('inverter','lithium battery for 1kva inverter','commercial',2,'Lithium battery for a 1 kVA inverter: capacity and backup time','en'),
 ('escooter','electric scooter battery replacement cost','commercial',2,'Electric scooter battery replacement: cost factors and choosing a compatible pack','en'),
 ('haryana','e rickshaw battery dealer haryana','local',2,'Buying e-rickshaw batteries in Haryana: dealer checklist and service','en'),
 ('inverter','इन्वर्टर बैटरी बैकअप कैसे निकालें','informational',2,'इन्वर्टर बैटरी बैकअप कैसे निकालें: आसान फॉर्मूला और उदाहरण','hi'),
 ('custom','battery pack for medical devices','commercial',3,'Lithium battery packs for medical devices: safety, chemistry and supply','en'),
 # week 7
 ('erickshaw','how to increase e rickshaw battery life','informational',1,'10 ways to make your e-rickshaw lithium battery last longer','en'),
 ('solar','5kwh lithium battery','commercial',2,'5 kWh lithium battery: what it runs and which voltage to choose','en'),
 ('brand','what is bms in lithium battery','informational',1,'What is a BMS in a lithium battery and why it matters','en'),
 ('portable','power station for camping and outdoor','commercial',3,'Power for camping, shops and farms: using a portable inverter battery','en'),
 ('ecycle','e cycle battery price','commercial',2,'E-cycle battery price: what changes it and how to pick the right pack','en'),
 ('erickshaw','lithium e rickshaw battery dealership','commercial',2,'Starting a lithium e-rickshaw battery dealership: margins, stock and service','en'),
 # week 8
 ('inverter','lithium battery for ups','commercial',3,'Lithium battery for UPS and home backup: what changes from lead-acid','en'),
 ('erickshaw','e rickshaw battery charger lithium','informational',2,'Lithium e-rickshaw charger: voltage, current and safety','en'),
 ('solar','lithium solar battery maintenance','informational',2,'Lithium solar battery care: temperature, storage and charging tips','en'),
 ('brand','lithium ion vs lifepo4','informational',1,'Lithium-ion (NMC) vs LiFePO4: which chemistry suits which use','en'),
 ('erickshaw','लिथियम बैटरी ई रिक्शा कीमत','commercial',2,'लिथियम ई-रिक्शा बैटरी कीमत: 51.2V और 60V में क्या फर्क है','hi'),
 ('escooter','74v lithium battery scooter','commercial',3,'74V lithium battery for high-performance scooters: who needs it','en'),
 # week 9
 ('inverter','inverter battery for 2bhk','informational',2,'Inverter battery for a 2BHK: load, backup and lithium options','en'),
 ('erickshaw','e rickshaw battery in summer heat','informational',2,'Summer heat and your e-rickshaw battery: charging and parking tips','en'),
 ('solar','off grid solar system with lithium battery','informational',2,'Off-grid solar with lithium batteries: sizing for farms and remote sites','en'),
 ('brand','lithium battery recycling india','informational',3,'Lithium battery recycling in India: how end-of-life batteries are handled','en'),
 ('custom','telecom tower lithium battery','commercial',3,'Lithium batteries for telecom and industrial backup: requirements and sizing','en'),
 ('portable','1000w portable inverter uses','informational',2,'What can a 1000W portable inverter run? A practical appliance list','en'),
 # week 10
 ('erickshaw','second hand e rickshaw battery','informational',3,'Buying a used e-rickshaw battery: risks and what to check','en'),
 ('inverter','best lithium inverter battery brand india','commercial',1,'Choosing a lithium inverter battery brand: specs that matter more than the name','en'),
 ('escooter','electric scooter battery life','informational',2,'Electric scooter battery life: cycles, care and when to replace','en'),
 ('haryana','lithium battery sirsa hisar','local',2,'Lithium batteries in Sirsa and Hisar: buying direct from the factory','en'),
 ('inverter','लिथियम बैटरी के फायदे','informational',3,'लिथियम बैटरी के फायदे और नुकसान: खरीदने से पहले जानें','hi'),
 ('solar','battery energy storage system for business','commercial',3,'Battery storage for shops and offices: cutting diesel and backup costs','en'),
]
assert len(T) == 60
rows = []
for i, (c, kw, intent, pr, title, lang) in enumerate(T):
    rows.append(dict(week=i // 6 + 1, keyword=kw, cluster=c, intent=intent, priority=pr, title=title, language=lang,
                     target_page=PAGE[c], competitors=COMP[c]))
json.dump(rows, open('/home/claude/litpax/backend/public_html/lpx/seed_keywords.json', 'w'), ensure_ascii=False, indent=1)
json.dump({'rows': rows, 'comp': COMP}, open('/home/claude/litpax/seo/keywords.json', 'w'), ensure_ascii=False, indent=1)
print(len(rows), 'keywords;', sum(r['language'] == 'hi' for r in rows), 'in Hindi')
