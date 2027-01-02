"""Week 2027-W01 article pack. Litpax facts come only from the product pages, about/solutions/custom pages
and seed_products.json (January 2027).

All seed_keywords.json keywords still unused are already covered by earlier articles (see week53.py for the
list), so this week uses new long-tail keywords in the same topics, each on a subject no earlier article covers:
AC on a lithium battery (inverter), e-rickshaw backup dropping (Hindi, battery problems), CPAP backup (portable),
e-cycle range (Hindi, e-cycle), scooter battery in rain (e-scooter), electric boat battery (custom packs).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cluster_common import table, faq, PRICE_NOTE

A = []

# 1 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="lithium battery for ac", language="en", category="Guides",
cover="/uploads/products/51-2v-48v-inverter-battery.webp",
slug="lithium-battery-for-ac-backup-time",
title="Can a lithium battery run an AC? Battery size and backup time for 1 and 1.5 ton ACs",
seo_title="Lithium Battery for AC: Size & Backup Time | Litpax",
seo_desc="Can a lithium battery run a 1 or 1.5 ton AC? Inverter size, battery voltage, backup hours and the mistakes to avoid when putting an AC on backup.",
excerpt="Yes, a lithium battery can run an air conditioner, but only with a big enough inverter and battery. Here is how to size both, and how long the AC will run.",
body_html=f"""
<p><strong>Yes, a lithium battery can run an AC</strong>, but it needs a large battery and an inverter sized for the AC's power. As a guide, a 1.5 ton inverter AC drawing about 1,000 W on average runs for roughly <strong>4–5 hours on a 51.2V 100Ah battery</strong> (5.12 kWh), and around <strong>9–10 hours on a 51.2V 200Ah battery</strong>.</p>
<p>A normal 12V home inverter with one battery is not built for an AC. This guide explains how much power an AC really takes, which battery voltage and inverter suit it, how to work out backup time, and how to keep the AC from draining the battery your fans and lights also need.</p>

<h2>How much power does an AC use?</h2>
<p>An air conditioner is one of the biggest loads in an Indian home. Its power depends on its size (tonnage), its type and how hard it is working.</p>
{table(['AC type','Typical running power (approx.)','Starting surge'],[
['1 ton inverter AC','about 600 – 1,100 W','low; starts gently'],
['1.5 ton inverter AC','about 800 – 1,600 W','low; starts gently'],
['1 ton fixed-speed (non-inverter) AC','about 1,000 – 1,300 W','high; several times running power for a moment'],
['1.5 ton fixed-speed (non-inverter) AC','about 1,400 – 1,900 W','high; several times running power for a moment'],
])}
<p>These are typical figures. Check your AC's label or manual for its rated power. An inverter AC speeds up and slows down its compressor, so once the room is cool it often draws much less than its maximum.</p>
<ul>
<li><strong>Inverter ACs</strong> are much easier to run on a battery: lower average power and no big starting surge.</li>
<li><strong>Fixed-speed ACs</strong> switch the compressor fully on and off, with a large surge each time. They need a bigger inverter.</li>
</ul>

<h2>Why a normal 12V inverter cannot run an AC</h2>
<p>Power is voltage × current. At low battery voltage, a big load needs a very large current.</p>
<ul>
<li>A 1,200 W AC on a <strong>12V</strong> system needs about 100 A, plus losses: thick cables, heat and a battery working very hard.</li>
<li>The same AC on a <strong>51.2V</strong> system needs only about 25 A.</li>
</ul>
<p>Most single-battery 12V home inverters are made for fans, lights, TV and Wi-Fi, not for an AC. The Litpax <a href="/products/inverter-battery-12-8v">12.8V battery</a> is the right choice for those loads, but not for air conditioning.</p>

<h2>Which battery voltage suits an AC?</h2>
{table(['System','Litpax battery','Battery current limit','Suits an AC?'],[
['12V','<a href="/products/inverter-battery-12-8v">12.8V LiFePO₄</a>','—','no; use for fans, lights, TV, Wi-Fi'],
['24V','<a href="/products/inverter-battery-25-6v">25.6V LiFePO₄</a>','100 A continuous discharge (about 2.5 kW)','a small inverter AC, with care'],
['hybrid / solar inverter for 51.2V','<a href="/products/inverter-battery-51-2v">51.2V LiFePO₄</a>','≤100 A discharge for 100Ah (1C, about 5 kW)','yes; the usual choice'],
])}
<p>The 25.6V battery's 100 A discharge current means a 24V system can carry about 2.5 kW in total. That leaves little room for a 1.5 ton AC plus the rest of the house. A <strong>51.2V battery on a hybrid or solar inverter made for 51.2V LiFePO₄</strong> is the comfortable choice for an AC. The 51.2V page suggests the 100Ah size for 3–5 kW home solar or hybrid systems.</p>

<h2>Backup time: how long will the AC run?</h2>
<p>Backup time is the battery's usable energy divided by the average load. The Litpax 51.2V page uses 95% of stored energy for its estimates; we also allow for inverter losses.</p>
{table(['Battery','Stored energy','1 ton inverter AC (~700 W avg.)','1.5 ton inverter AC (~1,000 W avg.)','1.5 ton AC + fans + lights (~1,300 W)'],[
['51.2V 100Ah','5.12 kWh','about 6 – 7 h','about 4 – 5 h','about 3 – 3.5 h'],
['51.2V 150Ah','7.68 kWh','about 9 – 10 h','about 7 h','about 5 h'],
['51.2V 200Ah','10.24 kWh','about 12 – 13 h','about 9 – 10 h','about 7 h'],
['51.2V 300Ah','15.36 kWh','about 18 – 20 h','about 14 – 15 h','about 10 – 11 h'],
])}
<p>The 51.2V page lists about 5 h at a steady 1,000 W for the 100Ah battery, 7 h for 150Ah, 10 h for 200Ah and 15 h for 300Ah. Real AC backup depends on outside heat, room size, insulation, thermostat setting and how often the compressor runs.</p>

<h2>Work it out for your home</h2>
<p>Use this simple method:</p>
<ol>
<li><strong>Find the AC's average power.</strong> An inverter AC at 24–26°C in a closed room often averages well below its rated power. A plug-in power meter gives the real number.</li>
<li><strong>Add the other loads</strong> that run at the same time: fans, lights, Wi-Fi, fridge.</li>
<li><strong>Decide the hours</strong> you want the AC on during a cut, for example 4 hours at night.</li>
<li><strong>Multiply</strong>: load (W) × hours = energy needed (Wh). Add about 15–20% for losses.</li>
<li><strong>Choose the battery</strong> whose stored energy covers that, and an inverter whose rating covers the total load and any starting surge.</li>
</ol>
<p>Example: a 1.5 ton inverter AC averaging 1,000 W plus 200 W of fans and lights, for 5 hours, needs about 1,200 × 5 = 6,000 Wh, or about 7,000 Wh with losses. A 51.2V 150Ah (7.68 kWh) battery covers it. For more worked examples, see <a href="/blog/inverter-battery-size-1bhk-2bhk-3bhk">inverter battery size for 1BHK, 2BHK and 3BHK homes</a>.</p>

<h2>Choosing the inverter</h2>
<p>The battery stores the energy; the inverter decides what can run at once. For an AC on backup:</p>
<ul>
<li><strong>Rating:</strong> for a 1.5 ton inverter AC plus household loads, installers commonly use a 3–5 kW inverter. A fixed-speed AC needs more headroom for its starting surge.</li>
<li><strong>Type:</strong> a pure sine wave hybrid or off-grid inverter whose battery input suits a 51.2V LiFePO₄ battery.</li>
<li><strong>Lithium settings:</strong> battery type set to lithium / LFP, with the charge voltage in the range on the battery datasheet (56.0–58.4V for the Litpax 51.2V).</li>
<li><strong>Communication:</strong> the Litpax 51.2V offers optional CAN / RS485 to work with compatible smart inverters.</li>
</ul>
<p>The Litpax 51.2V page lists popular hybrid and off-grid inverters it works with. See <a href="/blog/hybrid-inverter-lithium-battery-compatibility">hybrid inverter lithium battery compatibility</a> and <a href="/blog/lithium-battery-for-3kw-5kw-inverter">lithium batteries for 3 kW and 5 kW inverters</a>.</p>

<h2>Solar makes AC backup much easier</h2>
<p>Air conditioning is needed most on hot, sunny afternoons, which is exactly when solar panels produce the most. With a hybrid inverter, panels can run the AC directly during the day and fill the battery for the evening.</p>
<ul>
<li>Daytime: solar runs the AC and charges the battery.</li>
<li>Evening: the battery runs the AC for the hours you planned.</li>
<li>Night power cut: the battery covers essentials; keep the AC on a timer.</li>
</ul>
<p>For sizing solar with storage, read <a href="/blog/lithium-battery-for-5kw-solar-system">lithium battery for a 5 kW solar system</a>.</p>

<h2>Tips to get more AC hours from the battery</h2>
<ul>
<li>Set the AC to 24–26°C instead of 18°C; the compressor works far less.</li>
<li>Close doors and curtains, and cool only the room you use.</li>
<li>Use the AC's sleep or timer mode at night.</li>
<li>Clean the AC filters; dirty filters raise power use.</li>
<li>Run a ceiling fan at low speed with the AC so you can set a higher temperature.</li>
</ul>

<h2>Keep the AC from draining your essentials</h2>
<p>Many homes wire the AC on a separate circuit that the installer can include or leave off backup. Another option is a battery-level setting on the inverter that drops the AC first when the battery gets low, keeping fans, lights and Wi-Fi running longer.</p>

<h2>What about a portable power station?</h2>
<p>A 1,000 W portable unit such as the Litpax <a href="/products/portable-inverter-1000w">Portable Inverter 1000W</a> is excellent for fans, lights, TV, Wi-Fi and laptops, but it is not meant to run an air conditioner. Its output and 2 kWh battery suit lighter loads. See the <a href="/blog/1000w-portable-inverter-uses-appliance-list">1000W portable inverter appliance list</a>.</p>

{faq(('Can a lithium battery run an AC?','Yes, if the battery and inverter are big enough; a 51.2V battery on a 3–5 kW hybrid inverter is the usual setup.'),
('How long will a 100Ah lithium battery run a 1.5 ton AC?','About 4–5 hours on a 51.2V 100Ah battery, for a 1.5 ton inverter AC averaging about 1,000 W.'),
('Can a 12V inverter run an AC?','No. A normal 12V home inverter and battery are made for fans, lights and TV, not for an air conditioner.'),
('Which battery is best for running an AC on backup?','A 51.2V LiFePO₄ battery on a matching hybrid or off-grid inverter, sized for the hours you need.'),
('Is an inverter AC better for battery backup?','Yes. It draws less power on average and has no big starting surge, so it runs longer on the same battery.'),
('What size inverter do I need for a 1.5 ton AC?','Installers commonly use a 3–5 kW inverter for a 1.5 ton inverter AC plus household loads; a fixed-speed AC needs more.'))}
<p>See battery sizes, backup times and installer settings on the <a href="/products/inverter-battery-51-2v">Litpax 51.2V LiFePO₄ battery</a> page, or <a href="/contact">send us your AC and inverter details</a>.</p>
"""))

# 2 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="ई रिक्शा बैटरी बैकअप कम हो गया", language="hi", category="हिंदी गाइड",
cover="/uploads/products/51-2v-e-rickshaw-battery.webp",
slug="e-rickshaw-battery-backup-kam-ho-gaya",
title="ई-रिक्शा बैटरी का बैकअप कम हो गया? 10 कारण और आसान समाधान",
seo_title="ई-रिक्शा बैटरी बैकअप कम हो गया? कारण और उपाय | Litpax",
seo_desc="ई-रिक्शा बैटरी का बैकअप अचानक या धीरे-धीरे कम हो गया? टायर, ब्रेक, चार्जर, कंट्रोलर और बैटरी के 10 आम कारण, जांच का तरीका और कब सर्विस बुलाएं।",
excerpt="ई-रिक्शा पहले जितना नहीं चल रहा? ज़्यादातर मामलों में कारण बैटरी के बाहर होता है। यहाँ 10 आम कारण और उन्हें जांचने का आसान तरीका है।",
body_html=f"""
<p>ई-रिक्शा बैटरी का बैकअप कम होने के सबसे आम कारण हैं: <strong>टायरों में कम हवा, ब्रेक जाम होना, ज़्यादा लोड, गलत या खराब चार्जर जिससे बैटरी पूरी चार्ज नहीं होती, ढीले कनेक्शन</strong> और आखिर में बैटरी का पुराना होना। अक्सर समस्या बैटरी में नहीं, गाड़ी या चार्जिंग में होती है।</p>
<p>इस लेख में हम 10 कारण, हर एक की आसान जांच, और यह बताते हैं कि कब बैटरी को सर्विस की ज़रूरत है। एक ज़रूरी बात: <strong>लिथियम बैटरी को कभी खुद न खोलें</strong> और न किसी लोकल दुकान से खुलवाएं।</p>

<h2>पहले समझें: अचानक या धीरे-धीरे?</h2>
<p>बैकअप कैसे कम हुआ, इससे कारण का अंदाज़ा लगता है।</p>
<ul>
<li><strong>एक-दो दिन में अचानक बहुत कम:</strong> ज़्यादातर चार्जर, कनेक्शन, ब्रेक, टायर या BMS की दिक्कत।</li>
<li><strong>कई महीनों में धीरे-धीरे कम:</strong> बैटरी की उम्र बढ़ना, या रोज़ की आदतें जैसे भारी लोड और गर्मी।</li>
<li><strong>सिर्फ़ चढ़ाई पर बंद होना:</strong> करंट ज़्यादा होने पर BMS की सुरक्षा, या कमज़ोर सेल ग्रुप।</li>
</ul>

<h2>10 आम कारण एक नज़र में</h2>
{table(['कारण','पहचान','क्या करें'],[
['1. टायरों में कम हवा','गाड़ी भारी चलती है','हर हफ्ते सही प्रेशर भरवाएं'],
['2. ब्रेक जाम या घिसते हुए','पहिया हाथ से घुमाने पर रुकता है','मैकेनिक से ब्रेक सेट कराएं'],
['3. खराब बेयरिंग','पहिये से आवाज़, खिंचाव','बेयरिंग बदलवाएं'],
['4. ज़्यादा सवारी या सामान','रोज़ लोड बढ़ा है','लोड वाहन की सीमा में रखें'],
['5. बैटरी पूरी चार्ज नहीं हो रही','चार्जर जल्दी बंद, वोल्टेज कम','चार्जर का वोल्टेज और हालत जांचें'],
['6. गलत चार्जर','लेड-एसिड या दूसरे वोल्टेज का चार्जर','सिर्फ़ मैच किया लिथियम चार्जर'],
['7. ढीले या जले कनेक्शन','टर्मिनल गर्म, काले निशान','पावर बंद करके कसवाएं या बदलवाएं'],
['8. कंट्रोलर या मोटर की दिक्कत','झटके, गर्म कंट्रोलर','जानकार मैकेनिक से जांच'],
['9. बहुत गर्मी या ठंड','मौसम के साथ बैकअप बदलता है','छांव में खड़ा करें, ठंडा होने पर चार्ज'],
['10. बैटरी की उम्र या सेल असंतुलन','महीनों में धीरे-धीरे कम','सर्विस से बैटरी टेस्ट कराएं'],
])}

<h2>स्टेप 1: गाड़ी की जांच करें</h2>
<p>बैटरी से पहले गाड़ी देखें, क्योंकि ये सबसे सस्ते और जल्दी ठीक होने वाले कारण हैं।</p>
<ul>
<li><strong>टायर प्रेशर:</strong> कम हवा से घर्षण बढ़ता है और हर किलोमीटर में ज़्यादा ऊर्जा लगती है।</li>
<li><strong>पहिये घुमाकर देखें:</strong> गाड़ी को उठाकर पहिया हाथ से घुमाएं। वह आसानी से और देर तक घूमना चाहिए।</li>
<li><strong>ब्रेक:</strong> ब्रेक शू पहिये से रगड़ रहा हो तो मोटर हर समय ज़ोर लगाती है।</li>
<li><strong>लोड:</strong> क्या रोज़ पहले से ज़्यादा सवारी या सामान ले जा रहे हैं?</li>
</ul>

<h2>स्टेप 2: चार्जिंग की जांच करें</h2>
<p>अगर बैटरी पूरी चार्ज ही नहीं हो रही, तो बैकअप कम लगेगा, भले ही बैटरी ठीक हो।</p>
{table(['बैटरी','सही चार्ज वोल्टेज','डिस्चार्ज कट-ऑफ'],[
['Litpax 51.2V ई-रिक्शा','58.4V (लिथियम CC/CV चार्जर)','40V'],
['Litpax 60V ई-रिक्शा','69.35V (हेवी-ड्यूटी लिथियम चार्जर)','47.5V'],
])}
<ul>
<li>चार्जर पर लिखा आउटपुट वोल्टेज देखें; यह बैटरी से मैच होना चाहिए।</li>
<li>चार्जिंग के बाद, आधा घंटा रुककर मल्टीमीटर से बैटरी का वोल्टेज देखें।</li>
<li>चार्जर की लाइट, पंखा और तार जांचें। गर्म, जले या कटे तार खतरनाक हैं।</li>
<li>घर का वोल्टेज बहुत कम हो तो चार्जिंग अधूरी रह सकती है।</li>
</ul>
<p>चार्जर की पूरी जानकारी: <a href="/blog/e-rickshaw-lithium-battery-charger-guide">ई-रिक्शा लिथियम चार्जर गाइड</a>।</p>

<h2>स्टेप 3: कनेक्शन और वायरिंग</h2>
<p>ढीला या जंग लगा कनेक्शन करंट को रोकता है और गर्मी पैदा करता है। इससे बैकअप भी घटता है और आग का खतरा भी बढ़ता है।</p>
<ul>
<li>गाड़ी और चार्जर पूरी तरह बंद करके ही जांच करें।</li>
<li>बैटरी टर्मिनल, मेन प्लग और कंट्रोलर कनेक्शन पर काले निशान या पिघला प्लास्टिक देखें।</li>
<li>पुरानी लेड-एसिड वायरिंग पर लिथियम लगाई है तो मोटे और नए तार लगवाएं।</li>
</ul>

<h2>स्टेप 4: बैटरी की हालत</h2>
<p>ऊपर सब ठीक हो और फिर भी बैकअप कम हो, तो बैटरी की जांच ज़रूरी है।</p>
<ul>
<li><strong>कम्पैटिबल Litpax पैक पर</strong> Litpax Connect ऐप से ब्लूटूथ पर चार्ज, वोल्टेज, तापमान और हेल्थ देखें।</li>
<li>सेल ग्रुप में असंतुलन हो तो पूरा चार्ज करके कुछ देर चार्जर पर छोड़ने से BMS सेल बैलेंस कर सकता है।</li>
<li>बैटरी फूली हो, बहुत गर्म हो या गंध आए, तो तुरंत इस्तेमाल बंद करें।</li>
</ul>
<p>बैटरी हेल्थ जांचने का तरीका: <a href="/blog/how-to-check-lithium-battery-health">लिथियम बैटरी की हेल्थ कैसे जांचें</a>।</p>

<h2>लेड-एसिड बैटरी में बैकअप क्यों घटता है</h2>
<p>अगर आपके ई-रिक्शा में अभी लेड-एसिड बैटरी है, तो बैकअप घटने के कुछ और कारण भी होते हैं:</p>
<ul>
<li><strong>पानी कम होना:</strong> प्लेटें सूखने से क्षमता घटती है।</li>
<li><strong>सल्फेशन:</strong> बार-बार अधूरा चार्ज करने से प्लेटों पर परत जम जाती है।</li>
<li><strong>एक बैटरी कमज़ोर:</strong> चार बैटरियों के सेट में एक कमज़ोर हो तो पूरा सेट जल्दी खाली होता है।</li>
</ul>
<p>लेड-एसिड बैटरी आमतौर पर लिथियम से बहुत कम साइकिल चलती है। बार-बार यही दिक्कत हो तो लिथियम पर जाना सस्ता पड़ सकता है। पढ़ें: <a href="/blog/lead-acid-vs-lithium-battery-for-e-rickshaw">लेड-एसिड बनाम लिथियम ई-रिक्शा बैटरी</a>।</p>

<h2>सामान्य बैकअप कितना होना चाहिए?</h2>
<p>तुलना के लिए, आम तौर पर 51.2V 105Ah लिथियम बैटरी (5.37 kWh) एक चार्ज में लगभग 80–105 किमी और 51.2V 150Ah (7.68 kWh) लगभग 115–150 किमी चलती है। आपकी गाड़ी इससे बहुत कम चल रही है, तो ऊपर की जांच करें। पूरा हिसाब: <a href="/blog/e-rickshaw-battery-kitne-km-chalti-hai">ई-रिक्शा बैटरी कितने किलोमीटर चलती है</a>।</p>

<h2>ये गलतियां न करें</h2>
<ul>
<li>बैटरी खोलकर "सेल बदलवाना" या BMS हटवाना। इससे खतरा बढ़ता है और वारंटी खत्म हो सकती है।</li>
<li>ज़्यादा वोल्टेज वाला चार्जर लगाकर "पूरा चार्ज" करने की कोशिश।</li>
<li>बैटरी को पूरी तरह खाली करके कई दिन छोड़ देना।</li>
<li>दोपहर की धूप में गर्म बैटरी को तुरंत चार्ज पर लगाना।</li>
</ul>

<h2>कब सर्विस बुलाएं</h2>
<p>अगर गाड़ी और चार्जर की जांच के बाद भी बैकअप कम है, तो Litpax <a href="/service">सर्विस हेल्पलाइन</a> पर 24×7 कॉल करें। बैटरी का सीरियल नंबर, बिल या खरीद की तारीख, डीलर का नाम और समस्या का वीडियो तैयार रखें। Litpax 51.2V ई-रिक्शा बैटरी पर 36 महीने की वारंटी है।</p>

{faq(('ई-रिक्शा बैटरी का बैकअप अचानक कम क्यों हो गया?','ज़्यादातर टायर में कम हवा, ब्रेक जाम, ढीले कनेक्शन या चार्जर की खराबी से; बैटरी बाद में जांचें।'),
('कैसे पता करें कि बैटरी पूरी चार्ज हो रही है या नहीं?','चार्जिंग के आधे घंटे बाद मल्टीमीटर से वोल्टेज देखें; Litpax 51.2V बैटरी का चार्ज वोल्टेज 58.4V है।'),
('क्या गलत चार्जर से बैकअप कम होता है?','हां, गलत या खराब चार्जर से बैटरी अधूरी चार्ज होती है और लंबे समय में नुकसान भी हो सकता है।'),
('क्या लिथियम बैटरी का बैकअप फिर से बढ़ सकता है?','अगर कारण टायर, ब्रेक, चार्जर या कनेक्शन है तो हां; उम्र से घटी क्षमता वापस नहीं आती।'),
('चढ़ाई पर ई-रिक्शा बंद क्यों हो जाता है?','ज़्यादा करंट या कम वोल्टेज पर BMS बैटरी को बचाने के लिए पावर काटता है; चार्ज जल्दी करें और लोड कम रखें।'),
('क्या बैकअप कम होने पर वारंटी क्लेम हो सकता है?','वारंटी अवधि में असामान्य क्षमता कमी की जांच होती है; Litpax ग्राहक 24×7 हेल्पलाइन पर कॉल करें।'))}
<p>नई या बेहतर बैटरी चाहिए? Litpax <a href="/products/3-wheeler">ई-रिक्शा बैटरी रेंज</a> देखें या <a href="/contact">हमसे पूछें</a>।</p>
"""))

# 3 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="cpap machine battery backup", language="en", category="Guides",
cover="/uploads/products/311wh-portable-power-bank.webp",
slug="cpap-machine-battery-backup-india",
title="CPAP machine battery backup: how many hours a power bank gives during power cuts",
seo_title="CPAP Battery Backup for Power Cuts: Hours | Litpax",
seo_desc="How long a battery runs a CPAP or BiPAP machine during power cuts, with and without the humidifier, what size to choose, and safe-use tips for the night.",
excerpt="A power cut in the night should not stop your CPAP. Here is how long a portable battery runs it, how to work out your own hours, and what to check first.",
body_html=f"""
<p>A portable lithium power bank can keep a CPAP machine running through a power cut. As a guide, a <strong>311 Wh unit such as the Litpax 311Wh Portable Power Bank runs a CPAP drawing about 40 W for roughly 6 hours</strong>, enough for most of a night. With the heated humidifier on, power use rises and backup can fall to about 3 hours.</p>
<p>This guide explains how much power a CPAP really uses, how to work out backup hours for your machine, when a bigger unit makes sense, and safe-use tips. Always check your machine's power rating, and ask your doctor or the machine's supplier if you are unsure.</p>

<h2>Why CPAP users need backup</h2>
<p>CPAP and BiPAP machines are used every night by people with sleep apnoea. A power cut at 2 a.m. stops the machine, and many users wake up or sleep poorly for the rest of the night. In areas with frequent or long cuts, a battery backup turns that into a non-event.</p>
<ul>
<li>No noise or fumes, so it can sit by the bed.</li>
<li>Switches on in seconds when the power goes.</li>
<li>Can travel with you for trips, trains and places without reliable power.</li>
</ul>

<h2>How much power does a CPAP use?</h2>
<p>The biggest factor is the heated humidifier. The pressure setting and mask leaks also matter.</p>
{table(['Setup','Typical average power (approx.)'],[
['CPAP, humidifier off, low–medium pressure','about 30 – 45 W'],
['CPAP, humidifier off, high pressure','about 45 – 60 W'],
['CPAP with heated humidifier','about 60 – 90 W'],
['CPAP with heated humidifier and heated tube','about 80 – 110 W'],
['BiPAP','often a little more than a CPAP at similar settings'],
])}
<p>These are typical ranges. Your machine's power adapter label shows its maximum; the real average at night is usually lower. If your machine has a data screen or app, it may show nightly use.</p>

<h2>The Litpax 311Wh Portable Power Bank</h2>
<p>The <a href="/products/portable">Litpax 311Wh Portable Power Bank</a> lists CPAP, BiPAP, portable oxygen concentrators and nebulisers among the devices it can power, with the note to check your device's power rating.</p>
{table(['Specification','Litpax 311Wh Portable Power Bank'],[
['Capacity','84,150 mAh (311 Wh at 3.7 V)'],
['AC output','150 W, built-in AC inverter'],
['Protection','intelligent power-management IC; over-current, over-charge and over-temperature protection'],
['Charging','fast charging via the power adapter'],
['In the box','battery pack, charging adapter, AC inverter, user manual'],
['Warranty','60 months on the product, 6 months on accessories'],
])}
<p>The 150 W AC output is well above the power of a CPAP, even with the humidifier on. What limits the hours is the 311 Wh of stored energy.</p>

<h2>Backup hours for a CPAP</h2>
<p>When a CPAP runs from an AC socket on a power bank, some energy is lost in the inverter and the machine's own adapter. We allow about 15% for this, leaving roughly 265 Wh usable from a 311 Wh unit.</p>
{table(['CPAP load (average)','311 Wh power bank','2 kWh portable inverter'],[
['30 W (humidifier off, low pressure)','about 8 – 9 hours','well over 2 nights'],
['40 W (humidifier off)','about 6 – 6.5 hours','about 40 hours'],
['60 W (humidifier on, low)','about 4 – 4.5 hours','about 28 hours'],
['90 W (humidifier and heated tube)','about 3 hours','about 19 hours'],
])}
<p>For the 2 kWh column we used the Litpax <a href="/products/portable-inverter-1000w">Portable Inverter 1000W</a>, whose runtime calculator assumes about 85% usable energy. These are estimates; your hours depend on your machine and settings.</p>

<h2>Work out your own backup time</h2>
<ol>
<li><strong>Find your machine's average power.</strong> Check its manual, data screen or app, or use a plug-in power meter for one night.</li>
<li><strong>Multiply by the hours you need.</strong> For example, 45 W × 7 hours = 315 Wh.</li>
<li><strong>Add about 15–20%</strong> for losses: 315 × 1.2 ≈ 380 Wh.</li>
<li><strong>Compare with the battery.</strong> A 311 Wh unit would cover most of that night; with the humidifier off you might get the full 7 hours.</li>
</ol>
<p>For help with Wh and Ah, see <a href="/blog/ah-wh-kwh-battery-calculator-explained">Ah, Wh and kWh explained</a>.</p>

<h2>Getting more hours from the same battery</h2>
<ul>
<li><strong>Turn the humidifier off</strong> or down during a power cut; it is often the largest share of the power.</li>
<li><strong>Fix mask leaks:</strong> a leaking mask makes the blower work harder.</li>
<li><strong>Keep the battery charged:</strong> top it up after every power cut, so it is full for the next night.</li>
<li><strong>Keep it cool:</strong> store it away from direct sun and heaters.</li>
</ul>

<h2>Which size should you choose?</h2>
{table(['Your situation','Good choice','Why'],[
['Short cuts of a few hours','311 Wh power bank','light, quiet, covers most of a night'],
['Travel, trains, hotels','311 Wh power bank','easy to carry; charges from a wall socket'],
['Long cuts, whole-night use with humidifier','2 kWh portable inverter','many hours, or several nights'],
['Want to run a fan and lights too','2 kWh portable inverter','1,000 W output for more devices'],
['Whole-house backup already installed','home inverter with lithium battery','CPAP runs on the house backup'],
])}
<p>If your home already has an inverter with a lithium battery, the CPAP can simply plug into a backed-up socket. A Litpax <a href="/products/inverter-battery-12-8v">12.8V LiFePO₄ battery</a>, for example, stores 1.28 kWh at 100Ah.</p>

<h2>Safety tips for night-time use</h2>
<ul>
<li>Place the battery on a firm, dry surface, not on the bed or under pillows.</li>
<li>Keep the battery and cables away from water, including the humidifier chamber.</li>
<li>Do not cover the battery while it is running or charging.</li>
<li>Use the cables and adapters that came with your CPAP and the power bank.</li>
<li>Keep a torch by the bed so you can check everything during a cut.</li>
</ul>

<h2>A note on medical use</h2>
<p>A power bank is a convenience for power cuts, not a medical device. If you depend on your machine for your health, or use a portable oxygen concentrator, talk to your doctor or equipment supplier about backup. Oxygen concentrators can draw much more power than a CPAP, so check the rating carefully before relying on any battery. For battery packs inside medical equipment, see <a href="/blog/medical-device-lithium-battery-packs">medical device lithium battery packs</a>.</p>

{faq(('Can a power bank run a CPAP machine?','Yes, if it has an AC or suitable output above the CPAP’s power; the Litpax 311Wh Power Bank has a 150 W AC output and lists CPAP among its uses.'),
('How long will a 311 Wh battery run a CPAP?','About 6 hours for a CPAP averaging 40 W with the humidifier off, and about 3 hours at 90 W with the humidifier on.'),
('Does the humidifier reduce CPAP battery backup?','Yes. The heated humidifier often uses more power than the blower, so turning it off during cuts can roughly double backup.'),
('Can I run a BiPAP on a portable battery?','Yes, in the same way as a CPAP; check the BiPAP’s power rating against the battery’s output and capacity.'),
('What size battery do I need for a full night on CPAP?','Multiply your machine’s average watts by the hours you sleep and add about 20%; 40 W for 7 hours needs about 340 Wh.'),
('Can a portable oxygen concentrator run on a power bank?','Only if its power rating is within the power bank’s output; concentrators often draw more than CPAPs, so check first.'))}
<p>See the <a href="/products/portable">Litpax 311Wh Portable Power Bank</a> or <a href="/contact">ask us which unit suits your machine</a>.</p>
"""))

# 4 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="इलेक्ट्रिक साइकिल बैटरी कितने किलोमीटर चलती है", language="hi", category="हिंदी गाइड",
cover="/uploads/products/cat-cycle.webp",
slug="electric-cycle-battery-kitne-km-chalti-hai",
title="इलेक्ट्रिक साइकिल की बैटरी कितने किलोमीटर चलती है? 24V और 36V का हिसाब",
seo_title="इलेक्ट्रिक साइकिल बैटरी कितने km चलती है? | Litpax",
seo_desc="इलेक्ट्रिक साइकिल की लिथियम बैटरी एक चार्ज में कितने किलोमीटर चलती है? 25.6V और 36V बैटरी का आसान हिसाब, रेंज घटने के कारण और सही बैटरी कैसे चुनें।",
excerpt="ई-साइकिल की रेंज बैटरी की ऊर्जा, पैडल, वज़न और रास्ते पर निर्भर करती है। यहाँ किलोमीटर निकालने का आसान फॉर्मूला और उदाहरण हैं।",
body_html=f"""
<p>इलेक्ट्रिक साइकिल की बैटरी एक चार्ज में कितने किलोमीटर चलेगी, यह उसकी <strong>ऊर्जा (Wh = वोल्ट × Ah)</strong> पर निर्भर करता है। आम तौर पर ई-साइकिल हर किलोमीटर में <strong>लगभग 8 से 15 Wh</strong> खर्च करती है। उदाहरण के लिए, 36V 10Ah बैटरी (360 Wh) से लगभग 25–45 किमी, और 25.6V 10Ah बैटरी (256 Wh) से लगभग 17–32 किमी मिल सकते हैं।</p>
<p>इस लेख में हम किलोमीटर निकालने का आसान फॉर्मूला, 25.6V और 36V बैटरी का अंदाज़ा, रेंज घटने के कारण, और अपनी साइकिल के लिए सही बैटरी चुनने का तरीका बताते हैं।</p>

<h2>रेंज का आसान फॉर्मूला</h2>
<p><strong>रेंज (किमी) = बैटरी ऊर्जा (Wh) × 0.9 ÷ प्रति किमी खर्च (Wh)</strong></p>
<ul>
<li><strong>बैटरी ऊर्जा:</strong> वोल्ट × Ah। जैसे 36V × 10Ah = 360 Wh।</li>
<li><strong>0.9:</strong> बैटरी की लगभग 90% ऊर्जा ही इस्तेमाल करें, ताकि BMS कट-ऑफ से पहले आप घर पहुंच जाएं।</li>
<li><strong>प्रति किमी खर्च:</strong> पैडल के साथ हल्का चलाने पर लगभग 8–10 Wh, सिर्फ़ थ्रॉटल या चढ़ाई पर 12–15 Wh या ज़्यादा।</li>
</ul>
<p>उदाहरण: 36V 10Ah = 360 Wh × 0.9 = 324 Wh। अगर आपकी साइकिल 10 Wh प्रति किमी खर्च करती है, तो रेंज = 324 ÷ 10 = लगभग <strong>32 किमी</strong>।</p>

<h2>25.6V और 36V बैटरी: अंदाज़न रेंज</h2>
<p>नीचे के Ah सिर्फ़ उदाहरण हैं, ताकि हिसाब समझ आए। आपकी बैटरी का Ah आपकी मोटर, फ्रेम और रोज़ की दूरी के हिसाब से तय होता है।</p>
{table(['बैटरी (उदाहरण)','ऊर्जा','पैडल के साथ (8–10 Wh/किमी)','ज़्यादा थ्रॉटल या चढ़ाई (12–15 Wh/किमी)'],[
['25.6V 8Ah','लगभग 205 Wh','लगभग 18 – 23 किमी','लगभग 12 – 15 किमी'],
['25.6V 10Ah','लगभग 256 Wh','लगभग 23 – 29 किमी','लगभग 15 – 19 किमी'],
['36V 10Ah','360 Wh','लगभग 32 – 40 किमी','लगभग 22 – 27 किमी'],
['36V 13Ah','लगभग 468 Wh','लगभग 42 – 53 किमी','लगभग 28 – 35 किमी'],
['36V 15Ah','540 Wh','लगभग 49 – 61 किमी','लगभग 32 – 40 किमी'],
])}
<p>यह अंदाज़ा है, गारंटी नहीं। असली रेंज सवार के वज़न, रास्ते, हवा, टायर और पैडल करने के तरीके से बदलती है।</p>

<h2>Litpax ई-साइकिल बैटरी</h2>
<p>Litpax दो आम वोल्टेज में <a href="/products/e-cycle">ई-साइकिल बैटरी</a> बनाती है, और दूसरे वोल्टेज या साइज़ के लिए कस्टम पैक भी:</p>
{table(['बैटरी','किस मोटर के लिए','किसके लिए सही'],[
['25.6V','24V ई-साइकिल मोटर','शहर में रोज़ का आना-जाना, हल्का पैक'],
['36V','36V ई-साइकिल मोटर','लंबी राइड और चढ़ाई वाले रास्ते'],
['दूसरा वोल्टेज / साइज़','आपकी मोटर और फ्रेम के अनुसार','खास ज़रूरत'],
])}
<p>हर पैक में स्मार्ट BMS है और Ah कई विकल्पों में मिलता है। क्षमता, साइज़ और कनेक्टर आपकी मोटर और फ्रेम देखकर कोटेशन के साथ तय होते हैं।</p>

<h2>रेंज किन बातों से घटती है?</h2>
<ul>
<li><strong>सिर्फ़ थ्रॉटल से चलाना:</strong> पैडल न करने पर मोटर पूरा काम करती है, खर्च बढ़ता है।</li>
<li><strong>चढ़ाई और उल्टी हवा:</strong> मोटर पर ज़्यादा ज़ोर।</li>
<li><strong>ज़्यादा वज़न:</strong> भारी सवार या सामान।</li>
<li><strong>टायरों में कम हवा:</strong> घर्षण बढ़ता है।</li>
<li><strong>बार-बार रुकना और तेज़ शुरुआत:</strong> हर बार शुरुआत में ज़्यादा करंट।</li>
<li><strong>ठंड:</strong> सर्दी की सुबह रेंज थोड़ी कम हो सकती है।</li>
<li><strong>पुरानी बैटरी:</strong> सालों के इस्तेमाल से क्षमता घटती है।</li>
</ul>

<h2>पैडल असिस्ट का सही इस्तेमाल</h2>
<p>ज़्यादातर ई-साइकिल में पैडल असिस्ट के कई लेवल होते हैं। कम लेवल पर मोटर थोड़ी मदद करती है और बैटरी देर तक चलती है। ऊंचे लेवल पर सफ़र आसान होता है पर रेंज घटती है।</p>
{table(['तरीका','प्रति किमी खर्च (अंदाज़न)','रेंज पर असर'],[
['कम असिस्ट, अच्छा पैडल','लगभग 7 – 9 Wh','सबसे ज़्यादा रेंज'],
['मीडियम असिस्ट','लगभग 9 – 12 Wh','संतुलित'],
['हाई असिस्ट या सिर्फ़ थ्रॉटल','लगभग 12 – 18 Wh','सबसे कम रेंज'],
])}
<p>समतल रास्ते पर कम लेवल और चढ़ाई पर ऊंचा लेवल इस्तेमाल करें। इससे आप ज़्यादा किलोमीटर निकाल पाएंगे।</p>

<h2>अपनी ज़रूरत के हिसाब से बैटरी कैसे चुनें</h2>
<ol>
<li><strong>मोटर का वोल्टेज देखें:</strong> 24V मोटर के लिए 25.6V और 36V मोटर के लिए 36V बैटरी। गलत वोल्टेज से कंट्रोलर खराब हो सकता है।</li>
<li><strong>रोज़ की दूरी लिखें:</strong> आना और जाना मिलाकर।</li>
<li><strong>20–30% ज़्यादा रखें:</strong> ताकि बैटरी पुरानी होने पर भी काम चले।</li>
<li><strong>फ्रेम में जगह नापें:</strong> बैटरी कहां लगेगी, उसकी लंबाई, चौड़ाई और ऊंचाई।</li>
<li><strong>कनेक्टर की फोटो लें:</strong> ताकि पैक सीधे फिट हो।</li>
</ol>
<p>उदाहरण: रोज़ 20 किमी आना-जाना, 36V मोटर, हल्का पैडल। 20 × 10 Wh = 200 Wh, उसमें 30% जोड़ें = 260 Wh। यानी 36V पर लगभग 8Ah या ज़्यादा की बैटरी काफ़ी है।</p>

<h2>पुरानी साइकिल को इलेक्ट्रिक बनाना</h2>
<p>अगर आप सामान्य साइकिल में मोटर किट लगा रहे हैं, तो बैटरी किट की मोटर के वोल्टेज की ही लें। फ्रेम पर बैटरी मज़बूती से बंधी होनी चाहिए और तार ठीक से लगे होने चाहिए। पूरी जानकारी: <a href="/blog/electric-cycle-conversion-lithium-battery">साइकिल को इलेक्ट्रिक बनाने के लिए लिथियम बैटरी</a>।</p>

<h2>बैटरी को लंबा चलाने के तरीके</h2>
<ul>
<li>सिर्फ़ उसी बैटरी का लिथियम चार्जर इस्तेमाल करें।</li>
<li>बैटरी को पूरी तरह खाली होने से पहले चार्ज करें।</li>
<li>गर्म बैटरी को थोड़ा ठंडा होने के बाद चार्ज करें।</li>
<li>बारिश में चार्जिंग पोर्ट सूखा रखें, गीली बैटरी चार्ज न करें।</li>
<li>लंबे समय तक न चलानी हो तो बैटरी लगभग आधी चार्ज रखें और हर कुछ हफ्ते में टॉप-अप करें।</li>
</ul>
<p>दाम की जानकारी: <a href="/blog/e-cycle-battery-price-36v-guide">ई-साइकिल बैटरी की कीमत</a>।</p>

{faq(('इलेक्ट्रिक साइकिल की बैटरी कितने किलोमीटर चलती है?','यह बैटरी के Wh पर निर्भर है; पैडल के साथ आम तौर पर हर 8–10 Wh में 1 किमी, यानी 360 Wh बैटरी से लगभग 32–40 किमी।'),
('36V 10Ah बैटरी कितने किमी चलती है?','पैडल के साथ लगभग 32–40 किमी और ज़्यादा थ्रॉटल या चढ़ाई पर लगभग 22–27 किमी।'),
('24V ई-साइकिल के लिए कौन सी बैटरी लगती है?','24V मोटर के लिए 25.6V लिथियम बैटरी, जैसे Litpax 25.6V ई-साइकिल बैटरी।'),
('ई-साइकिल की रेंज कैसे बढ़ाएं?','कम पैडल असिस्ट लेवल पर चलाएं, टायर में सही हवा रखें और सिर्फ़ थ्रॉटल से चलाने से बचें।'),
('क्या 24V साइकिल में 36V बैटरी लगा सकते हैं?','नहीं, जब तक मोटर और कंट्रोलर 36V के न हों; गलत वोल्टेज से कंट्रोलर खराब हो सकता है।'),
('Litpax ई-साइकिल बैटरी किस वोल्टेज में मिलती है?','25.6V और 36V में, कई Ah विकल्पों के साथ; दूसरा वोल्टेज या साइज़ भी बनवाया जा सकता है।'))}
<p>अपनी साइकिल के लिए सही पैक जानने के लिए Litpax <a href="/products/e-cycle">ई-साइकिल बैटरी</a> पेज देखें या <a href="/contact">मोटर और फ्रेम की जानकारी भेजें</a>।</p>
"""))

# 5 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="electric scooter battery in rain", language="en", category="Guides",
cover="/uploads/products/60v-electric-bike-battery.webp",
slug="electric-scooter-battery-rain-water-safety",
title="Electric scooter battery in rain: is it safe to ride, park and charge in the monsoon?",
seo_title="Electric Scooter Battery in Rain: Safety Tips | Litpax",
seo_desc="Is it safe to ride an electric scooter in rain? How to protect the lithium battery in the monsoon, what to avoid on flooded roads and how to charge safely.",
excerpt="Riding in ordinary rain is usually fine; deep water and wet charging are the real risks. Here is how to protect your scooter battery all monsoon.",
body_html=f"""
<p><strong>Riding an electric scooter in ordinary rain is usually safe</strong>, because scooters are built with covered battery boxes and sealed connectors. The real risks are <strong>riding through deep, waterlogged roads</strong> where water can reach the battery or motor, and <strong>charging with a wet charging port or charger</strong>. Avoid those two and most batteries come through the monsoon without trouble.</p>
<p>This guide explains what rain can and cannot do to a lithium scooter battery, how deep is too deep, how to charge safely in wet weather, warning signs of water damage, and a simple monsoon checklist.</p>

<h2>What rain can do to a scooter battery</h2>
<p>A lithium battery pack is a set of cells, a BMS and connectors inside a case. Water becomes a problem only when it gets inside, or bridges the terminals.</p>
<ul>
<li><strong>Splashes and light rain:</strong> normally kept out by the scooter's body, the battery box and the pack's own case.</li>
<li><strong>Heavy rain for a long time:</strong> water can collect in a battery box if its drain holes are blocked.</li>
<li><strong>Standing or flowing water above the battery level:</strong> the biggest risk. Water can enter through seams, connectors and cable entries.</li>
<li><strong>Moisture at the charging port:</strong> a wet port can cause sparks, corrosion and charging faults.</li>
</ul>

<h2>Rain risk at a glance</h2>
{table(['Situation','Risk to the battery','What to do'],[
['Riding in light or moderate rain','low','ride normally, a little slower for grip'],
['Parking in rain for hours','low to medium','park under cover if possible; check the box is draining'],
['Water over the footboard or near the battery box','high','do not ride through; turn back or wait'],
['Scooter stood in flood water','very high','do not switch on or charge; call service'],
['Charging with a wet port or in the rain','high','dry everything first; charge indoors'],
['Washing with a pressure jet','medium','wipe clean; never aim water at the battery or connectors'],
])}

<h2>How deep is too deep?</h2>
<p>There is no single safe depth for every scooter, because battery positions differ. A simple rule works well: <strong>if the water could reach the bottom of the floorboard or the battery box, do not ride through it.</strong></p>
<ul>
<li>Flowing water is worse than still water; it pushes harder into gaps.</li>
<li>Waves from other vehicles can lift water higher than it looks.</li>
<li>Potholes hide under water; the scooter can suddenly drop lower.</li>
</ul>
<p>If you must cross shallow water, go slowly and steadily without stopping, and keep well away from the wake of buses and trucks.</p>

<h2>Is the Litpax scooter pack weather-proof?</h2>
<p>The Litpax <a href="/products/electric-bike-battery-60v">60V Electric Bike Battery</a> comes in a heavy metal case that the product page describes as shock-proof and weather-proof. That protects against the rain and splashes of normal riding. It is not a licence to ride through floods: <strong>no scooter battery should be submerged</strong>.</p>
<p>All Litpax scooter packs (<a href="/products/electric-bike-battery-48v">48V</a>, <a href="/products/electric-bike-battery-60v">60V</a> and <a href="/products/electric-bike-battery-74v">74V</a>) have a smart BMS with over-charge, over-discharge, over-current, short-circuit and temperature protection. The BMS protects against electrical faults; it cannot undo water getting inside.</p>

<h2>Charging safely in the monsoon</h2>
<p>Most water problems show up during charging, not riding. Follow these steps every time in wet weather:</p>
<ol>
<li><strong>Park under cover</strong> and switch the scooter off.</li>
<li><strong>Dry the charging port</strong> with a clean, dry cloth. Leave it open for a few minutes if it looks damp.</li>
<li><strong>Keep the charger indoors</strong>, off the floor, away from water, with space around it for air.</li>
<li><strong>Check the cable and plug</strong> for cuts, water or corrosion.</li>
<li><strong>Use only the matched lithium charger</strong>: 54.6V for 48V packs, 67.2V for 60V packs and 84.0V for 74V packs.</li>
<li><strong>Stay nearby</strong> for the first few minutes. Stop if you see sparks, smell burning or hear crackling.</li>
</ol>
<p>More on chargers: <a href="/blog/electric-scooter-battery-charging-time-charger">scooter battery charging time and chargers</a>.</p>

<h2>Signs water may have got in</h2>
{table(['Sign','What it can mean','What to do'],[
['Scooter will not switch on after heavy rain','water in a connector or the BMS has cut out','let it dry under cover; call service if it does not recover'],
['Meter jumps or shows errors','moisture in wiring or connectors','dry and check connectors with power off'],
['Charger trips or sparks at the port','water or corrosion in the port','stop charging; dry it; call service'],
['Range drops suddenly after rain','damp connections or BMS fault','get it checked'],
['Battery warm while parked, smells or hisses','possible internal damage','move away from it; call service at once'],
])}
<p>Do not open the pack to "dry it out". Opening a pack is unsafe and usually ends the warranty. Call the Litpax <a href="/service">service team</a>, 24×7.</p>

<h2>If your scooter stood in flood water</h2>
<ul>
<li>Do not switch it on, ride it or charge it.</li>
<li>Move it to a dry, open place away from buildings if you can do so safely.</li>
<li>Tell the service team how high the water reached and for how long.</li>
<li>Let a trained technician inspect the battery, motor and controller before use.</li>
</ul>
<p>A battery that was submerged may look fine but have hidden damage. Read <a href="/blog/lithium-battery-safety-fire-swelling">lithium battery safety, fire and swelling</a>.</p>

<h2>Monsoon checklist for scooter owners</h2>
<ul>
<li>Clean the battery box drain holes before the rains start.</li>
<li>Check rubber seals and covers around the battery box and charging port.</li>
<li>Apply a light coat of contact-safe spray or dielectric grease to connectors, if your mechanic recommends it.</li>
<li>Carry a dry cloth to wipe the charging port.</li>
<li>Plan routes that avoid low-lying roads that flood every year.</li>
<li>Park at a higher spot at home, not where water collects.</li>
</ul>

<h2>Rain and your warranty</h2>
<p>Normal riding in rain is expected use. Damage from submersion or water entering through a damaged or opened case is usually treated differently. Keep your invoice and serial number safe, and report any problem early. See <a href="/blog/lithium-battery-customer-care-warranty-claim">lithium battery warranty claims</a>.</p>

<h2>Other monsoon effects on range</h2>
<p>Wet roads, headwinds and cautious riding can lower range a little in the rains, and cool, damp mornings slightly reduce a lithium battery's power. This is normal and recovers in dry weather. If range falls sharply and stays low, have the pack checked. See <a href="/blog/electric-scooter-battery-life-km-years">electric scooter battery life</a>.</p>

{faq(('Is it safe to ride an electric scooter in the rain?','Yes, ordinary rain is usually safe; avoid deep or flowing water that could reach the battery box or motor.'),
('Can I charge my electric scooter after riding in the rain?','Yes, once the charging port and plug are completely dry and the charger is indoors and dry.'),
('What happens if an electric scooter battery gets wet?','Splashes are normally kept out by the case; water getting inside can cause faults, corrosion or a safety risk, so call service.'),
('How deep water can an electric scooter go through?','Stay out of any water that could reach the floorboard or battery box; no scooter battery should be submerged.'),
('Is the Litpax 60V scooter battery waterproof?','It has a heavy metal case described as shock-proof and weather-proof for normal riding, but it should never be submerged.'),
('Should I cover my electric scooter in the monsoon?','Yes, parking under cover or using a breathable cover helps keep the battery box and charging port dry.'))}
<p>Need a new or spare pack? See the <a href="/products/e-mobility">Litpax 48V, 60V and 74V scooter batteries</a> or <a href="/contact">ask for a quote</a>.</p>
"""))

# 6 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="lithium battery for electric boat", language="en", category="Guides",
cover="/uploads/products/cat-emob.webp",
slug="lithium-battery-for-electric-boat",
title="Lithium battery for electric boats: how to size, choose and install a pack",
seo_title="Lithium Battery for Electric Boat: Sizing Guide | Litpax",
seo_desc="Choosing a lithium battery for an electric boat: voltage, kWh for your trips, LFP or NMC, enclosure, mounting and charging, with a worked sizing example.",
excerpt="Electric boats need batteries sized for their motor and trips, and built for moisture and vibration. Here is how to work out the pack you need.",
body_html=f"""
<p>An electric boat needs a lithium battery sized for <strong>its motor power and the hours it runs each day</strong>, at the voltage the motor controller expects, in a case and mounting built for moisture and vibration. For most boats that run daily, <strong>LiFePO₄ (LFP)</strong> is the natural choice for its long cycle life and thermal stability; NMC suits boats where weight and space are tight.</p>
<p>This guide shows how to work out the kWh you need, how to choose voltage and chemistry, what to plan for the enclosure, mounting and charging, and what details to send when you ask for a custom pack. Litpax builds <a href="/products/custom">custom lithium battery packs</a> and lists marine applications, including electric boats, among the <a href="/solutions">industries it serves</a>.</p>

<h2>Where lithium batteries are used on boats</h2>
<ul>
<li><strong>Propulsion:</strong> the main battery for an electric outboard or inboard motor, in tourist boats, ferries, fishing boats and leisure craft.</li>
<li><strong>Onboard power:</strong> lights, fans, pumps, a fridge or a small inverter.</li>
<li><strong>Navigation and equipment:</strong> GPS, radios, fish finders and instruments.</li>
</ul>
<p>Each use has different needs. Propulsion needs high current and many kWh. Onboard and navigation loads are smaller but must be reliable for hours.</p>

<h2>Step 1: work out the energy you need</h2>
<p>The basic formula is simple: <strong>energy (kWh) = average motor power (kW) × running hours</strong>, plus a reserve.</p>
<ol>
<li><strong>Find the motor's average power.</strong> The rated power is the maximum; at cruising speed a motor often runs well below it.</li>
<li><strong>Count the running hours</strong> per trip or per day.</li>
<li><strong>Add onboard loads</strong> if they run from the same battery.</li>
<li><strong>Add a reserve</strong> of about 20–30% for wind, current, extra passengers and battery ageing.</li>
</ol>
<p>Example: a small tourist boat cruises at about 3 kW for 4 hours a day. 3 × 4 = 12 kWh. Add 25% reserve: about 15 kWh. If the boat charges once a day, that is the usable energy the pack should give.</p>

<h2>Sizing examples</h2>
{table(['Boat use (example)','Average power','Hours per day','Energy with ~25% reserve'],[
['Small leisure boat, short trips','about 1 kW','3','about 4 kWh'],
['Fishing boat, steady cruising','about 2 kW','5','about 12.5 kWh'],
['Tourist boat on a lake','about 3 kW','4','about 15 kWh'],
['Larger passenger boat','about 8 kW','4','about 40 kWh'],
])}
<p>These are examples only. Real power depends on the hull, load, speed and water conditions. A short test run with a power meter gives the best numbers.</p>

<h2>Step 2: choose the voltage</h2>
<p>The voltage must match the motor controller. Higher voltage means lower current for the same power, which means thinner cables, less heat and lower losses.</p>
<ul>
<li>Small motors and onboard systems often run on lower voltages.</li>
<li>Bigger propulsion motors usually run on higher-voltage packs.</li>
<li>Litpax custom packs can be built to <strong>any system voltage</strong>, from single cells to high-voltage packs.</li>
</ul>
<p>Send the controller's voltage range and maximum current, and the pack can be designed around them.</p>

<h2>Step 3: LFP or NMC?</h2>
{table(['Point','LiFePO₄ (LFP)','Lithium-ion (NMC)'],[
['Strength','long cycle life and strong thermal stability','higher energy density: more energy in less weight and space'],
['Best for','daily deep cycling, commercial boats, stationary onboard storage','weight- and space-sensitive boats'],
['Typical use on Litpax products','e-rickshaws, solar and inverter storage, telecom and industrial backup','electric scooters, portable and compact equipment'],
])}
<p>This comparison follows the Litpax solutions page, which recommends LFP for daily deep cycling and stationary storage and NMC where space and weight matter. For commercial boats that run every day, LFP is usually the better fit. For the chemistry in detail, see <a href="/blog/lithium-ion-vs-lifepo4-which-is-better">lithium-ion vs LiFePO₄</a>.</p>

<h2>Step 4: plan for moisture, vibration and space</h2>
<p>A boat is a harder environment than a house. The Litpax solutions page lists temperature, moisture and vibration among the operating conditions that shape every recommendation, and notes enclosure and environmental requirements for marine use.</p>
<ul>
<li><strong>Enclosure:</strong> the case, seals and connectors are chosen to suit your boat; Litpax builds connectors, wiring and enclosure to your design.</li>
<li><strong>Location:</strong> mount the pack high enough to stay out of bilge water, with airflow around it.</li>
<li><strong>Mounting:</strong> strong brackets so the pack cannot move when the boat rolls or hits waves.</li>
<li><strong>Space and weight:</strong> measure the space and check how the pack's weight affects the boat's balance.</li>
</ul>

<h2>Step 5: BMS and communication</h2>
<p>Every pack needs a BMS that protects the cells from over-charge, deep discharge, over-current, short circuits and heat. Litpax custom packs use a smart BMS, with <strong>CAN / RS485 communication on request</strong>, so a motor controller or display can read the battery's state of charge, current and alarms.</p>
<p>A clear state-of-charge display matters on the water, where running flat is more than an inconvenience. Learn more in <a href="/blog/what-is-bms-in-lithium-battery">what is a BMS in a lithium battery</a>.</p>

<h2>Step 6: plan the charging</h2>
<ul>
<li><strong>Shore charging:</strong> a lithium charger at the jetty, sized so the pack refills between trips.</li>
<li><strong>Solar on the roof:</strong> panels can top up the battery while the boat is moored or cruising slowly.</li>
<li><strong>Charge time:</strong> charger current decides how fast the pack refills; tell us the time you have between trips.</li>
</ul>
<p>The charger must match the pack's chemistry and voltage. Keep the charger and its connections dry and protected.</p>

<h2>Safety basics for a boat battery system</h2>
<ul>
<li>Fit a main fuse or breaker close to the battery, rated for the system.</li>
<li>Add a main isolator switch so the battery can be disconnected quickly.</li>
<li>Use marine-suitable cable and lugs, and protect cables where they pass through bulkheads.</li>
<li>Keep the battery area dry and ventilated, and away from fuel.</li>
<li>Have the system installed and checked by someone experienced with electric boats.</li>
<li>Follow any rules that apply to your boat where it operates; ask the authority that registers your boat if you are unsure.</li>
</ul>

<h2>What to send when you ask for a pack</h2>
{table(['Detail','Why it is needed'],[
['Motor make, rated power and controller voltage range','sets the pack voltage and current'],
['Typical speed, hours per trip and trips per day','sets the kWh'],
['Space available (length, width, height) and weight limit','sets the size and shape'],
['Charging plan: shore charger, solar, time between trips','sets charging current and charger type'],
['Operating conditions: fresh or salt water, heat, spray','sets enclosure and materials'],
['Display or communication needs (CAN / RS485)','sets the BMS'],
])}
<p>Final specifications, pricing and warranty for custom packs are confirmed with your quotation. Our <a href="/blog/custom-lithium-battery-pack-specification-sheet">custom pack specification sheet</a> lists everything to prepare.</p>

{faq(('Which lithium battery is best for an electric boat?','For daily commercial use, LiFePO₄ is usually best for its long cycle life and thermal stability; NMC suits boats where weight and space are tight.'),
('How many kWh battery does an electric boat need?','Multiply average motor power by running hours and add about 20–30%; a 3 kW boat running 4 hours needs about 15 kWh.'),
('Can Litpax make a battery for my boat?','Yes. Litpax builds custom lithium packs to your voltage, capacity, size and connector needs, and lists electric boats among its marine applications.'),
('What voltage battery is used in an electric boat?','The voltage must match the motor controller; bigger motors usually use higher-voltage packs, which carry less current.'),
('Can I charge an electric boat battery with solar?','Yes. Solar panels with a suitable charge controller can top up the battery while moored or cruising slowly.'),
('Is a lithium battery safe on a boat?','Yes, with a proper BMS, fuse, isolator, secure mounting and a dry, ventilated location away from bilge water and fuel.'))}
<p>Tell us about your boat on the <a href="/products/custom">Litpax custom battery packs</a> page, or <a href="/contact">contact our team</a>.</p>
"""))

X = {
'e-rickshaw-battery-backup-kam-ho-gaya': """
<h2>रोज़ का रिकॉर्ड रखें</h2>
<p>बैकअप की दिक्कत जल्दी पकड़ने का सबसे आसान तरीका है एक छोटी डायरी। रोज़ लिखें: सुबह का मीटर, शाम का मीटर, कितनी सवारी या सामान, और चार्जिंग कितने घंटे चली।</p>
<ul>
<li>दो-तीन हफ्ते में आपको अपना सामान्य बैकअप पता चल जाएगा।</li>
<li>अचानक गिरावट दिखे तो उसी दिन की बातें देखें: नया रास्ता, बारिश, भारी लोड या नया चार्जर।</li>
<li>सर्विस को कॉल करते समय यही रिकॉर्ड बताएं; जांच बहुत जल्दी होती है।</li>
</ul>
<p>फ्लीट मालिक हर गाड़ी के लिए यही रिकॉर्ड रखें। जिस गाड़ी का बैकअप बाकी से कम हो, पहले उसी की जांच कराएं।</p>

<h2>मौसम का असर समझें</h2>
<p>सर्दियों की ठंडी सुबह में लिथियम बैटरी से करंट थोड़ा कम निकलता है, इसलिए उस दिन बैकअप कम लग सकता है। दिन गर्म होने पर यह सामान्य हो जाता है, यह खराबी नहीं है। गर्मियों में लगातार तेज़ धूप बैटरी की उम्र घटाती है, इसलिए छांव में खड़ा करें।</p>
""",
'electric-cycle-battery-kitne-km-chalti-hai': """
<h2>रोज़ के इस्तेमाल के उदाहरण</h2>
<p><strong>स्कूल या कॉलेज जाना:</strong> रोज़ 10–12 किमी, ज़्यादातर समतल रास्ता। 25.6V की हल्की बैटरी काफ़ी है, और दो-तीन दिन में एक बार चार्ज करना पड़ सकता है।</p>
<p><strong>ऑफिस का सफ़र:</strong> रोज़ 25–30 किमी, कुछ चढ़ाई। 36V बैटरी लें, जिसकी रेंज 35–40 किमी से ज़्यादा हो, ताकि रोज़ बैटरी पूरी खाली न हो।</p>
<p><strong>डिलीवरी का काम:</strong> रोज़ 40 किमी से ज़्यादा, सामान के साथ। बड़ी Ah वाली 36V बैटरी लें, और हो सके तो दोपहर में थोड़ा टॉप-अप चार्ज करें।</p>

<h2>बैटरी कितने साल चलती है?</h2>
<p>लिथियम बैटरी की उम्र साइकिल (एक बार पूरा चार्ज और डिस्चार्ज) में मापी जाती है। जितनी कम गहराई तक बैटरी रोज़ खाली होती है, उतनी ज़्यादा साल चलती है। इसलिए थोड़ी बड़ी बैटरी लेना अक्सर लंबे समय में सस्ता पड़ता है। समय के साथ रेंज धीरे-धीरे घटती है; जब यह पहले से बहुत कम हो जाए, तो बैटरी की जांच कराएं।</p>

<h2>खरीदने से पहले ये सवाल पूछें</h2>
<ul>
<li>बैटरी किस वोल्टेज और कितने Ah की है, और इससे मेरी साइकिल कितने किलोमीटर चलेगी?</li>
<li>क्या यह मेरे फ्रेम में फिट होगी और कनेक्टर मैच करेगा?</li>
<li>चार्जर साथ में है या अलग लेना होगा?</li>
<li>वारंटी कितनी है और खराबी आने पर कहां फोन करना है?</li>
</ul>
<p>इन सवालों के साफ़ जवाब मिलें तभी बैटरी खरीदें। Litpax में क्षमता, साइज़, कनेक्टर, दाम और वारंटी आपकी मोटर और फ्रेम देखकर कोटेशन के साथ तय होते हैं।</p>
""",
}
for a in A:
    if a['slug'] in X:
        a['body_html'] = a['body_html'].replace('<h2>FAQ</h2>', X[a['slug']] + '<h2>FAQ</h2>', 1)

pack = {"pack": "2027-w01", "created": "2027-01-02", "articles": [dict(a, body_html=a["body_html"].strip()) for a in A]}
if __name__ == "__main__":
    json.dump(pack, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pack-2027-w01.json"), "w"), ensure_ascii=False, indent=1)
    print(len(pack["articles"]), "articles")
