"""Update pack u02, part 2: longer versions of 5 queued cluster articles (c05, c06).
Litpax facts only from seed_products.json and the product pages (January 2027)."""
from cluster_common import *

B = {}

# 6 ───────────────────────────────────────────────────────────────────────────
B['lithium-battery-not-charging-causes-fixes'] = f'''
<p>When a lithium battery will not charge, the cause is usually <strong>outside the cells</strong>: the BMS has switched off to protect the battery, the charger or inverter settings are wrong, the battery is too hot or too cold, or a fuse or connection has failed. Most of these can be checked safely in a few minutes without opening the battery.</p>
<p>This guide lists the common causes with their signs, gives step-by-step checks for inverter, e-rickshaw and scooter batteries, and tells you when to stop and call service. One rule comes first: <strong>never open a lithium battery pack yourself.</strong></p>

<h2>How lithium charging normally works</h2>
<p>A lithium battery charges in two stages. First the charger pushes a steady current (constant current) until the battery reaches its full-charge voltage. Then it holds that voltage (constant voltage) while the current slowly falls, and stops.</p>
<ul>
<li>The <strong>charger or inverter</strong> decides the voltage and current.</li>
<li>The <strong>BMS</strong> inside the battery watches every cell and can block charging if something is unsafe: too high a voltage, too much current, too hot or too cold.</li>
<li>So "not charging" can mean the charger is not giving power, or the BMS is refusing it for a reason.</li>
</ul>
<p>To understand the BMS better, read <a href="/blog/what-is-bms-in-lithium-battery">what is a BMS in a lithium battery</a>.</p>

<h2>Common causes at a glance</h2>
{table(['Cause','Signs','What to do'],[
['Charger fault','no charger light, or the light never changes','try another socket; check the charger fuse, cable and plug'],
['Wrong charger','charger from another battery or a lead-acid charger','use the matched lithium charger only'],
['Wrong inverter settings','charges to a low level or stops early','set lithium / LFP mode or the correct voltages'],
['BMS protection after deep discharge','battery shows 0V or does not respond','connect the correct charger and wait; call service if no change'],
['Too hot or too cold','charges again after cooling or warming','charge between 0°C and 45°C'],
['Loose or corroded connection','sparks, heat or burn marks at terminals','tighten or clean with all power off'],
['Fuse or breaker tripped','no current at all','check and replace with the same rating'],
['Cell imbalance or ageing','charger stops early, range has fallen','get the pack tested by service'],
])}
<p>The 0°C to 45°C charging window is from the Litpax technical data for its scooter and e-rickshaw packs. Charging outside it can be blocked by the BMS, which is a safety feature, not a fault.</p>

<h2>Step-by-step checks (all batteries)</h2>
<ol>
<li><strong>Check the power source.</strong> Is the wall socket working? Try a lamp or phone charger in the same socket.</li>
<li><strong>Look at the charger.</strong> Is its light on? Does the fan run? Is the output cable cut or the plug damaged?</li>
<li><strong>Check the label.</strong> The charger's output voltage must match the battery. A 48V scooter pack needs 54.6V; a 51.2V e-rickshaw pack needs 58.4V; a 60V e-rickshaw pack needs 69.35V.</li>
<li><strong>Feel the battery.</strong> If it is very hot after a long run or hours in the sun, let it cool in the shade for an hour.</li>
<li><strong>Check connections.</strong> With everything switched off, look for loose, burnt or green-corroded terminals and connectors.</li>
<li><strong>Check fuses and breakers</strong> between the charger or inverter and the battery.</li>
<li><strong>Try again</strong> and watch for 15–20 minutes. If nothing changes, call service.</li>
</ol>

<h2>Inverter and solar battery checks</h2>
<p>With home inverters, the most common cause is an inverter still set for lead-acid. It may stop charging too early or never reach full.</p>
<ul>
<li><strong>Battery type:</strong> select lithium, LFP or "user defined" if your inverter offers it.</li>
<li><strong>Charge voltage:</strong> for the Litpax 25.6V battery, the recommended bulk charge is 28.4–29.2V; for the 51.2V battery, 56.0–58.4V.</li>
<li><strong>Equalisation:</strong> switch it off. It is a lead-acid function and not needed for lithium.</li>
<li><strong>Mains or solar input:</strong> make sure the inverter is actually receiving power.</li>
<li><strong>Communication:</strong> if your inverter talks to the battery over CAN or RS485, check the cable and the protocol setting.</li>
</ul>
<p>More detail is in <a href="/blog/lithium-battery-with-normal-inverter">using a lithium battery with a normal inverter</a> and <a href="/blog/hybrid-inverter-lithium-battery-compatibility">hybrid inverter lithium battery compatibility</a>.</p>

<h2>E-rickshaw and scooter checks</h2>
{table(['Check','Why it matters'],[
['Is it the lithium charger for this pack\'s voltage?','a wrong or lead-acid charger may not start, or may be unsafe'],
['Are the charge port pins clean and straight?','bent or dirty pins stop current flowing'],
['Is the battery hot after a run?','the BMS may block charging until it cools'],
['Was the vehicle left unused for weeks?','a deeply drained pack may need time on the charger to wake'],
['Has water reached the charging port?','dry it fully before charging; call service if water got inside'],
])}
<p>For scooters, see also <a href="/blog/scooter-lithium-battery-problems-not-charging">scooter lithium battery problems</a>. For e-rickshaw chargers, see the <a href="/blog/e-rickshaw-lithium-battery-charger-guide">e-rickshaw lithium charger guide</a>.</p>

<h2>Waking a battery after deep discharge</h2>
<p>If a lithium battery is drained very low, for example left switched on for weeks, the BMS turns off its output to protect the cells. The battery may then read 0V at its terminals, even though the cells inside still hold some charge.</p>
<ul>
<li>Connect the <strong>correct</strong> charger and leave it for some time. Many BMS units wake when they see charging voltage.</li>
<li>Do not try to "jump" the battery with another battery or a higher-voltage charger.</li>
<li>If it does not wake, call service. A pack that was deeply over-discharged needs professional checks before use.</li>
</ul>

<h2>Stop and call service if</h2>
<p>Some signs mean the battery should not be charged at all until it is checked:</p>
<ul>
<li>The case is <strong>swollen</strong>, cracked or bulging.</li>
<li>It is <strong>very hot</strong> without a reason, smells, smokes or makes a hissing noise.</li>
<li>It was <strong>submerged</strong> in water or damaged in an accident.</li>
<li>The charger trips or sparks every time you connect it.</li>
</ul>
<p>Move the battery away from anything that can burn, if it is safe to do so, and call for help. Read <a href="/blog/lithium-battery-safety-fire-swelling">lithium battery safety, fire and swelling</a>. Litpax owners can call the 24×7 <a href="/service">service helpline</a>.</p>

<h2>Preventing charging problems</h2>
<ul>
<li>Use only the charger matched to your battery, and keep it dry and ventilated.</li>
<li>Do not leave a battery empty for long; recharge soon after use.</li>
<li>For storage, keep it partly charged and top it up every few weeks.</li>
<li>Charge in the shade, not in direct afternoon sun.</li>
<li>Check terminals and connectors every few months.</li>
</ul>

{faq(('Why is my lithium battery not charging?','Most often the BMS has switched off for protection, the charger or inverter settings are wrong, or a connection or fuse has failed.'),
('How do I wake a lithium battery from BMS protection?','Connect the correct charger and leave it for some time; if it does not respond, call service.'),
('Can a dead lithium battery be revived?','Sometimes, if only the BMS has locked out; a deeply over-discharged pack needs professional checks.'),
('Why does my inverter stop charging the lithium battery early?','It is usually still set for lead-acid; select lithium or LFP mode or set the correct charge voltage.'),
('Can I charge a lithium battery when it is hot?','No. Let it cool first; Litpax packs are meant to be charged between 0°C and 45°C.'),
('Can I use a lead-acid charger on a lithium battery?','No. Use only a lithium charger made for your battery\'s voltage.'))}
<p>Already own a Litpax battery? Our <a href="/service">service team</a> checks charging problems on the phone, 24×7.</p>
'''

# 7 ───────────────────────────────────────────────────────────────────────────
B['e-rickshaw-battery-kitne-km-chalti-hai'] = f'''
<p>एक अच्छी <strong>51.2V 105Ah लिथियम ई-रिक्शा बैटरी एक चार्ज में लगभग 80–105 किलोमीटर</strong> और <strong>51.2V 150Ah बैटरी लगभग 115–150 किलोमीटर</strong> चलती है। असली रेंज सवारी, सड़क, टायर प्रेशर और चलाने के तरीके पर निर्भर करती है।</p>
<p>इस लेख में हम बताते हैं कि रेंज का हिसाब कैसे लगाएं, किन कारणों से रेंज घटती है, बैटरी कितने साल चलती है, और रोज़ ज़्यादा किलोमीटर निकालने के आसान तरीके क्या हैं।</p>

<h2>रेंज किस बात पर निर्भर करती है?</h2>
<p>बैटरी की रेंज उसकी ऊर्जा से तय होती है, जिसे kWh में मापा जाता है। वोल्टेज × Ah = वाट-घंटे (Wh)। जितनी ज़्यादा ऊर्जा, उतने ज़्यादा किलोमीटर।</p>
<ul>
<li><strong>51.2V × 105Ah</strong> = 5.37 kWh</li>
<li><strong>51.2V × 150Ah</strong> = 7.68 kWh</li>
<li><strong>60V × 105Ah</strong> = लगभग 6.3 kWh</li>
<li><strong>60V × 150Ah</strong> = लगभग 9.0 kWh</li>
</ul>
<p>ये आंकड़े Litpax <a href="/products/electric-rikshaw-battery-51-2v">51.2V</a> और <a href="/products/electric-rikshaw-battery-60v">60V</a> ई-रिक्शा बैटरी पेज से हैं। आम ई-रिक्शा एक किलोमीटर में लगभग 45–60 Wh ऊर्जा खर्च करता है।</p>

<h2>अंदाज़न रेंज</h2>
{table(['बैटरी','ऊर्जा','एक चार्ज में अंदाज़न'],[
['51.2V 105Ah लिथियम','5.37 kWh','लगभग 80 – 105 किमी'],
['51.2V 150Ah लिथियम','7.68 kWh','लगभग 115 – 150 किमी'],
['60V 105Ah लिथियम','लगभग 6.3 kWh','लगभग 95 – 125 किमी'],
['60V 150Ah लिथियम','लगभग 9.0 kWh','लगभग 135 – 175 किमी (भारी लोड पर कम)'],
])}
<p>यह अंदाज़ा 45–60 Wh प्रति किमी और लगभग 90% उपयोग योग्य ऊर्जा मानकर है। 60V बैटरी आमतौर पर लोडर और ज़्यादा पावर वाले ई-रिक्शा में लगती है, जो प्रति किमी ज़्यादा ऊर्जा खर्च करते हैं, इसलिए उनकी असली रेंज कम भी हो सकती है।</p>

<h2>अपनी रेंज खुद कैसे निकालें</h2>
<p>आसान फॉर्मूला: <strong>रेंज (किमी) = बैटरी ऊर्जा (Wh) × 0.9 ÷ प्रति किमी खर्च (Wh)</strong>।</p>
<p>उदाहरण: 51.2V 105Ah बैटरी = 5,376 Wh। इसका 90% = लगभग 4,840 Wh। अगर आपका ई-रिक्शा 50 Wh प्रति किमी खर्च करता है, तो रेंज = 4,840 ÷ 50 = लगभग <strong>97 किमी</strong>।</p>
<p>अपना असली खर्च जानने के लिए एक हफ्ते तक रोज़ के किलोमीटर और चार्जिंग नोट करें। ज़्यादा जानकारी: <a href="/blog/e-rickshaw-battery-capacity-km-kwh">ई-रिक्शा बैटरी क्षमता और किलोमीटर</a>।</p>

<h2>रेंज कम क्यों होती है?</h2>
{table(['कारण','असर','क्या करें'],[
['चार सवारी या भारी सामान','प्रति किमी ज़्यादा ऊर्जा','लोड वाहन की सीमा में रखें'],
['चढ़ाई, गड्ढे और खराब सड़क','मोटर पर ज़्यादा ज़ोर','धीरे और एक जैसी स्पीड से चलाएं'],
['टायरों में कम हवा','घर्षण बढ़ता है','हर हफ्ते टायर प्रेशर जांचें'],
['बार-बार झटके से स्पीड बढ़ाना','करंट अचानक बढ़ता है','धीरे-धीरे एक्सेलरेट करें'],
['ब्रेक जाम या बेयरिंग खराब','पहिया खुलकर नहीं घूमता','मैकेनिक से जांच कराएं'],
['पुराना या गलत कंट्रोलर','ऊर्जा बर्बाद होती है','बैटरी के वोल्टेज से मैच कंट्रोलर लगाएं'],
['बहुत ज़्यादा गर्मी या ठंड','उस दिन रेंज कम','छांव में खड़ा करें'],
])}

<h2>51.2V या 60V: किसमें ज़्यादा किलोमीटर?</h2>
<p>60V बैटरी में उसी Ah पर ज़्यादा ऊर्जा होती है, पर इसके लिए 60V वाला कंट्रोलर चाहिए। Litpax 51.2V बैटरी 48V कंट्रोलर वाले ई-रिक्शा में लगती है और 1000–1500 W मोटर के लिए है। 60V बैटरी 1200–2000 W मोटर वाले लोडर और भारी ई-रिक्शा के लिए है।</p>
<ul>
<li><strong>शहर के आम रूट:</strong> 51.2V 105Ah काफ़ी है।</li>
<li><strong>लंबी शिफ्ट या दो शिफ्ट:</strong> 51.2V 150Ah।</li>
<li><strong>भारी लोड और लोडर:</strong> 60V 105Ah या 150Ah, 60V कंट्रोलर के साथ।</li>
</ul>
<p>पूरी तुलना: <a href="/blog/51-2v-or-60v-which-e-rickshaw-battery">51.2V या 60V, कौन सी बैटरी लें</a>।</p>

<h2>लिथियम और लेड-एसिड की रेंज में फर्क</h2>
<p>लेड-एसिड बैटरी को आधे से ज़्यादा खाली करना उसकी उम्र घटाता है, इसलिए उसकी उपयोग योग्य ऊर्जा कम होती है। वह भारी भी होती है, जिससे प्रति किमी खर्च बढ़ता है। लिथियम बैटरी हल्की है और उसकी ज़्यादातर ऊर्जा रोज़ इस्तेमाल हो सकती है, इसलिए उतनी ही बड़ी बैटरी से ज़्यादा किलोमीटर मिलते हैं।</p>

<h2>बैटरी कितने साल चलती है?</h2>
<p>Litpax ई-रिक्शा बैटरी 80% डिस्चार्ज पर 4,000 से ज़्यादा साइकिल के लिए रेटेड है। रोज़ एक बार पूरा चार्ज करें, तब भी 4,000 साइकिल कई साल के बराबर हैं, बशर्ते सही चार्जर और देखभाल हो। 51.2V बैटरी पर 36 महीने की वारंटी है। ज़्यादा जानकारी: <a href="/blog/e-rickshaw-lithium-battery-life">ई-रिक्शा बैटरी लाइफ</a>।</p>

<h2>रेंज बढ़ाने के आसान तरीके</h2>
<ul>
<li>टायर प्रेशर हर हफ्ते जांचें।</li>
<li>धीरे-धीरे स्पीड बढ़ाएं और एक जैसी स्पीड रखें।</li>
<li>दोपहर में छांव में खड़ा करें, गर्म बैटरी को ठंडा होने के बाद चार्ज करें।</li>
<li>सिर्फ़ लिथियम चार्जर इस्तेमाल करें: 51.2V के लिए 58.4V और 60V के लिए 69.35V।</li>
<li>बैटरी पूरी खाली होने से पहले चार्ज करें।</li>
<li>ब्रेक, बेयरिंग और वायरिंग समय-समय पर जंचवाएं।</li>
</ul>

<h2>रेंज अचानक कम हो जाए तो</h2>
<p>अगर एक-दो दिन में रेंज बहुत घट जाए, तो पहले टायर, ब्रेक और कनेक्शन जांचें। फिर भी ठीक न हो तो बैटरी खुद न खोलें। Litpax <a href="/service">सर्विस हेल्पलाइन</a> पर कॉल करें; कम्पैटिबल पैक पर Litpax Connect ऐप से चार्ज, वोल्टेज, तापमान और हेल्थ ब्लूटूथ पर दिखती है, जिससे जांच जल्दी होती है।</p>

{faq(('105Ah लिथियम बैटरी कितने किलोमीटर चलती है?','51.2V 105Ah लिथियम ई-रिक्शा बैटरी आमतौर पर एक चार्ज में लगभग 80–105 किमी चलती है।'),
('150Ah लिथियम बैटरी कितने किलोमीटर चलती है?','51.2V 150Ah लिथियम बैटरी एक चार्ज में लगभग 115–150 किमी चल सकती है।'),
('60 वोल्ट ई-रिक्शा बैटरी कितने किलोमीटर चलती है?','60V 105Ah बैटरी लगभग 95–125 किमी चल सकती है, पर भारी लोड और लोडर में कम।'),
('ई-रिक्शा की रेंज अचानक कम क्यों हो जाती है?','ज़्यादातर टायर में कम हवा, भारी लोड, ब्रेक जाम या कनेक्शन की दिक्कत से; ठीक न हो तो सर्विस को कॉल करें।'),
('लिथियम ई-रिक्शा बैटरी कितने साल चलती है?','Litpax ई-रिक्शा बैटरी 80% डिस्चार्ज पर 4,000 से ज़्यादा साइकिल के लिए रेटेड है, यानी सही देखभाल से कई साल।'),
('क्या 51.2V बैटरी 48V ई-रिक्शा में लग सकती है?','हां, Litpax 51.2V बैटरी 48V कंट्रोलर वाले ई-रिक्शा के साथ काम करती है।'))}
<p>Litpax की <a href="/products/3-wheeler">ई-रिक्शा बैटरी</a> देखें या <a href="/contact">अपने रूट के लिए सही बैटरी पूछें</a>।</p>
'''

# 8 ───────────────────────────────────────────────────────────────────────────
B['e-rickshaw-battery-weight-lithium-vs-lead-acid'] = f'''
<p>A 51.2V 105Ah lithium (LiFePO₄) e-rickshaw battery usually weighs <strong>roughly 40–50 kg</strong>, while a set of four 12V lead-acid batteries weighs <strong>about 120–160 kg</strong> in total. That saving of 80 kg or more helps range, payload, tyres and suspension every single day.</p>
<p>This guide compares typical weights, explains why weight per usable kWh is the fair way to compare, shows what the lighter battery changes on the road, and covers fitting a lithium pack in an older e-rickshaw.</p>

<h2>Typical e-rickshaw battery weights</h2>
{table(['Battery','Typical weight','Notes'],[
['Lead-acid set, 4 × 12V (120–150Ah)','about 120 – 160 kg in total','four separate heavy batteries'],
['51.2V 105Ah LiFePO₄ pack','roughly 40 – 50 kg','one pack, often listed around 45 kg'],
['51.2V 150Ah LiFePO₄ pack','roughly 55 – 70 kg','more cells, still far lighter than lead-acid'],
])}
<p>These are typical market figures. The exact weight depends on the case, cell type and BMS, so always ask for the weight of the exact model you are buying.</p>

<h2>Sizes of the Litpax 51.2V packs</h2>
<p>Size matters as much as weight, because the pack has to fit your battery box. The Litpax <a href="/products/electric-rikshaw-battery-51-2v">51.2V e-rickshaw battery</a> comes in two sizes:</p>
{table(['Pack','Energy','Dimensions (L × W × H)','Choose if'],[
['51.2V 105Ah','5.37 kWh','53.5 × 38.5 × 20 cm','you run regular city routes'],
['51.2V 150Ah','7.68 kWh','39 × 38 × 28 cm','you run long shifts or carry heavy loads'],
])}
<p>Both packs use 16 LiFePO₄ cells in series inside a sealed IP65 metal enclosure, with a smart BMS and cell balancing. Measure your battery box before ordering, or send us the measurements.</p>

<h2>Why lighter is better</h2>
<p>Every kilogram the motor carries costs energy. Removing 80–100 kg of battery is like taking a passenger off the vehicle for every trip.</p>
<ul>
<li><strong>More range:</strong> less weight means fewer Wh per km, so the same energy goes further.</li>
<li><strong>More payload:</strong> the weight you save can be passengers or goods, within the vehicle's permitted limit.</li>
<li><strong>Less wear:</strong> tyres, brakes, bearings, springs and the chassis last longer.</li>
<li><strong>Better handling:</strong> a lighter, compact pack makes the vehicle easier to control on bumps and turns.</li>
<li><strong>Easier service:</strong> one compact pack is easier to remove and check than four heavy batteries.</li>
</ul>

<h2>Weight per usable kWh: the fair comparison</h2>
<p>Comparing total weight alone is not enough. The fair measure is <strong>kilograms per kWh you can actually use</strong> each day.</p>
<ul>
<li>Lead-acid should not be drained much past half if you want it to last, so much of its weight is energy you cannot use daily.</li>
<li>LiFePO₄ can use most of its energy every day. The Litpax 51.2V pack is rated for more than 4,000 cycles at 80% depth of discharge.</li>
</ul>
{table(['Point','4 × 12V lead-acid set','51.2V 105Ah LiFePO₄'],[
['Total weight (typical)','about 120 – 160 kg','roughly 40 – 50 kg'],
['Daily usable share','about half, to protect the battery','about 80%'],
['Cycle life','far fewer cycles','more than 4,000 at 80% DOD (Litpax)'],
['Maintenance','water topping, terminal cleaning','none'],
['Number of units to lift','four','one'],
])}
<p>Put together, lithium gives several times more usable energy per kilogram, and keeps doing it for many more years.</p>

<h2>What the weight saving means in money</h2>
<p>A lighter vehicle uses less electricity per kilometre, so each charge costs less per km. It also means fewer tyre changes and brake repairs over the years. Add the much longer cycle life, and the lithium pack's higher upfront price is often recovered through lower running costs. See <a href="/blog/lead-acid-vs-lithium-battery-for-e-rickshaw">lead-acid vs lithium for e-rickshaws</a> for the full picture.</p>

<h2>Fitting a lithium pack in an old e-rickshaw</h2>
<p>Most e-rickshaws can take a lithium pack in the same battery box. Follow these steps:</p>
<ol>
<li><strong>Check the voltage.</strong> A 51.2V lithium pack works with 48V e-rickshaw controllers and replaces a 48V lead-acid set in most vehicles. A 60V pack needs a 60V-compatible controller.</li>
<li><strong>Measure the box</strong> and compare with the pack dimensions.</li>
<li><strong>Secure the pack</strong> with brackets or padding so it cannot slide or vibrate on bumps.</li>
<li><strong>Use thick, short cables</strong> and proper lugs; old lead-acid wiring may be corroded.</li>
<li><strong>Change the charger.</strong> The 51.2V pack needs a lithium CC/CV charger with a 58.4V charge voltage.</li>
</ol>
<p>Unsure between voltages? Read <a href="/blog/51-2v-or-60v-which-e-rickshaw-battery">51.2V or 60V: which to choose</a>.</p>

<h2>Does a heavier battery give more range?</h2>
<p>Only if the extra weight is extra energy. A 150Ah lithium pack weighs more than a 105Ah pack, but it holds 7.68 kWh instead of 5.37 kWh, so it goes much further. A heavy lead-acid set, on the other hand, carries a lot of weight for relatively little usable energy. For range estimates, see <a href="/blog/e-rickshaw-battery-capacity-km-kwh">e-rickshaw battery capacity in km</a>.</p>

<h2>Handling and safety tips</h2>
<ul>
<li>Use two people to lift a pack of 40 kg or more, and lift with your legs, not your back.</li>
<li>Switch off the vehicle before connecting or disconnecting the battery.</li>
<li>Never drop the pack or stand it on its terminals.</li>
<li>Keep the pack dry during fitting, even though the enclosure is IP65.</li>
</ul>

{faq(('How heavy is an e-rickshaw lithium battery?','A 51.2V 105Ah LiFePO₄ pack usually weighs roughly 40–50 kg, against about 120–160 kg for four lead-acid batteries.'),
('How much does a 150Ah lithium e-rickshaw battery weigh?','Roughly 55–70 kg, depending on the case and cells; ask for the exact model\'s weight.'),
('Does battery weight affect e-rickshaw mileage?','Yes. Less weight means less energy per kilometre, so a lighter lithium pack helps range.'),
('What size is the Litpax 51.2V 105Ah battery?','53.5 × 38.5 × 20 cm (L × W × H); the 150Ah pack is 39 × 38 × 28 cm.'),
('Can I put a lithium battery in the same battery box?','Usually yes, if it fits and is fixed firmly; always switch to a lithium charger.'),
('Is a lithium e-rickshaw battery worth the extra cost?','For daily use, usually yes, because it weighs less, needs no maintenance and lasts far more cycles.'))}
<p>Need a lighter e-rickshaw battery? See the <a href="/products/3-wheeler">Litpax e-rickshaw range</a> or <a href="/contact">ask for a quote</a>.</p>
'''

# 9 ───────────────────────────────────────────────────────────────────────────
B['what-is-bms-in-lithium-battery'] = f'''
<p>A <strong>BMS (battery management system)</strong> is the electronic circuit inside a lithium battery that watches every cell and protects the battery from over-charging, deep discharge, too much current, short circuits and extreme temperatures. It also balances the cells so the pack lasts longer. <strong>A lithium battery should never be used without one.</strong></p>
<p>This guide explains each job a BMS does, what a "smart" BMS adds, how a weak BMS causes everyday problems, and what to ask about the BMS before you buy an e-rickshaw, scooter or inverter battery.</p>

<h2>Why lithium batteries need a BMS</h2>
<p>A lithium battery pack is many cells joined together. A 48V scooter pack, for example, has 13 cells in series; a 51.2V e-rickshaw pack has 16. The pack is only as strong as its weakest cell.</p>
<ul>
<li>If one cell is charged too high, it can be damaged and become unsafe.</li>
<li>If one cell is drained too low, it can lose capacity for good.</li>
<li>If cells drift apart, the whole pack reaches "full" and "empty" early, and range falls.</li>
</ul>
<p>The BMS stops all of this by measuring each cell group and switching the pack off when something goes outside safe limits.</p>

<h2>What a BMS does</h2>
{table(['Job','What it means for you'],[
['Over-charge protection','stops charging when cells are full, even if the charger keeps going'],
['Over-discharge protection','cuts power before cells are drained too far'],
['Over-current protection','cuts power if the motor or inverter draws too much current'],
['Short-circuit protection','switches off almost instantly if the terminals are shorted'],
['Temperature protection','stops charging or discharging if the pack is too hot or too cold'],
['Cell balancing','keeps all cells at the same level so the pack keeps its capacity'],
['Monitoring (smart BMS)','shows charge %, voltage, temperature and alarms on an app or display'],
])}
<p>The Litpax 48V, 60V and 74V scooter packs list all of these protections: over-charge, over-discharge, over-current, short-circuit, temperature cut-off and balancing.</p>

<h2>Passive and active balancing</h2>
<p>Balancing keeps cells equal. There are two main ways to do it.</p>
<ul>
<li><strong>Passive balancing:</strong> the BMS bleeds a little energy from the highest cells as heat, so the lower cells can catch up. Simple and common.</li>
<li><strong>Active balancing:</strong> the BMS moves energy from higher cells to lower cells. More efficient, especially for large packs in daily heavy use.</li>
</ul>
<p>The Litpax <a href="/products/electric-rikshaw-battery-51-2v">51.2V e-rickshaw battery</a> uses a smart BMS with active balancing, which suits the long daily cycles of commercial e-rickshaws.</p>

<h2>Smart BMS: what it adds</h2>
<p>A smart BMS does everything a basic BMS does, and also shares what it sees.</p>
<ul>
<li><strong>App:</strong> on compatible Litpax packs, the Litpax Connect app (Android and iOS) shows charge, voltage, temperature and health over Bluetooth.</li>
<li><strong>Inverter link:</strong> the Litpax 25.6V and 51.2V inverter batteries offer optional CAN / RS485 communication, so a compatible inverter can read the battery's state and charge it correctly.</li>
<li><strong>Display:</strong> the Litpax 51.2V solar battery is a cabinet-style unit with a display.</li>
<li><strong>Faster service:</strong> our <a href="/service">service team</a> can use the readings to help on the phone.</li>
</ul>
<p>The Litpax 60V e-rickshaw battery uses an advanced smart BMS, built for high current under heavy loads.</p>

<h2>BMS across Litpax batteries</h2>
{table(['Battery','Chemistry','BMS features (from product pages)'],[
['<a href="/products/e-mobility">48V / 60V / 74V scooter packs</a>','NMC 18650','smart BMS: over-charge, over-discharge, over-current, short-circuit, temperature cut-off, balancing'],
['<a href="/products/electric-rikshaw-battery-51-2v">51.2V e-rickshaw</a>','LiFePO₄ 16S','smart BMS with active balancing; over/under voltage, short circuit, over current, thermal'],
['<a href="/products/electric-rikshaw-battery-60v">60V e-rickshaw</a>','LiFePO₄ 19S','advanced smart BMS'],
['<a href="/products/inverter-battery-25-6v">25.6V</a> and <a href="/products/inverter-battery-51-2v">51.2V</a> inverter','LiFePO₄','built-in BMS; optional CAN / RS485'],
['<a href="/products/custom">Custom packs</a>','Li-ion or LFP','smart BMS, CAN / RS485 on request'],
])}

<h2>Why a weak BMS causes trouble</h2>
<p>Many problems blamed on "bad cells" actually start with a cheap or badly matched BMS.</p>
<ul>
<li><strong>Cuts out on climbs or heavy loads:</strong> its current rating is too low for the motor.</li>
<li><strong>Range falls early:</strong> poor balancing lets some cells drift and become weak.</li>
<li><strong>Overheating:</strong> missing or badly placed temperature sensors.</li>
<li><strong>Battery "dies" after sitting unused:</strong> the BMS draws too much standby current.</li>
<li><strong>Sudden failures:</strong> low-quality switching parts that wear out.</li>
</ul>

<h2>What the BMS does not do</h2>
<p>A BMS is a safety net, not a replacement for good habits. It cannot fix a wrong charger, a pack left in the sun all afternoon, or water entering a damaged case. Use the matched charger, keep the battery cool and dry, and never bypass the BMS to "get more power". Bypassing it removes the protection that keeps the pack safe.</p>

<h2>What to ask before buying</h2>
<ul>
<li>What are the BMS's continuous and peak current ratings, and do they suit my motor or inverter?</li>
<li>Does it balance the cells, and how?</li>
<li>Does it have temperature sensors?</li>
<li>Is there an app, display or inverter communication?</li>
<li>What happens under the warranty if the BMS fails?</li>
</ul>

{faq(('What is a BMS in a lithium battery?','It is the battery management system: electronics that protect and balance the cells and, in smart packs, report the battery\'s state.'),
('Can a lithium battery work without a BMS?','It should not. Without a BMS, cells can be over-charged or over-discharged, which is unsafe.'),
('What is a smart BMS?','A BMS that also sends data, such as charge, voltage and temperature, to an app, display or inverter.'),
('What is active balancing in a BMS?','It moves energy from higher cells to lower ones to keep them equal; the Litpax 51.2V e-rickshaw battery uses it.'),
('Why does my battery cut off on climbs?','Usually the BMS is protecting against too much current or low cell voltage; a higher-rated pack or earlier charging helps.'),
('Can a BMS be repaired?','Often yes, by a trained technician; never bypass it, and call service first if your battery is under warranty.'))}
<p>Browse the <a href="/catalogue">full Litpax catalogue</a> or <a href="/contact">tell us what you need to power</a>.</p>
'''

# 10 ──────────────────────────────────────────────────────────────────────────
B['electric-scooter-battery-replacement-cost'] = f'''
<p>Replacing an electric scooter battery in India typically costs <strong>about ₹18,000–₹27,000 for a 48V lithium pack</strong>, <strong>about ₹15,000–₹35,000 for a 60V pack</strong> and <strong>around ₹55,000–₹60,000 for a 72V-class pack</strong> (typical listings, December 2026). The price depends mostly on the Ah size, the cells and the warranty.</p>
<p>This guide explains when a scooter battery really needs replacing, when a repair is enough, what drives the price, and how to avoid overpaying or buying the wrong pack.</p>

<h2>Typical replacement cost</h2>
{table(['Scooter battery','Common market sizes','Typical pack price (Dec 2026)'],[
['48V lithium','24 – 30Ah listings','about ₹18,000 – ₹27,000'],
['60V lithium','30Ah listings','about ₹15,000 – ₹35,000'],
['72V-class lithium','40 – 45Ah listings','around ₹55,000 – ₹60,000'],
])}
{PRICE_NOTE}
<p>Fitting, a new charger or a new connector can add to the bill. Ask whether the quote includes them.</p>

<h2>How long a scooter battery lasts</h2>
<p>Most owners replace the main battery once or twice in the scooter's life. Litpax scooter packs are rated for 800–1200 cycles to 80% capacity, and the product pages put their life at about 3–5 years of reliable use, compared with about 1 year for lead-acid.</p>
<ul>
<li>A rider charging every day uses about 300 cycles a year.</li>
<li>A rider charging every two or three days uses far fewer.</li>
<li>Heat, fast riding and always charging from empty shorten life; gentle riding and cool charging extend it.</li>
</ul>
<p>More detail: <a href="/blog/electric-scooter-battery-life-km-years">electric scooter battery life in km and years</a>.</p>

<h2>Signs you need a new battery</h2>
<ul>
<li>Range has dropped below about 60–70% of what it was when new.</li>
<li>The scooter cuts out under load even with charge showing on the meter.</li>
<li>The pack takes much longer to charge, or stops charging part-way.</li>
<li>The voltage falls fast on every climb and recovers slowly.</li>
<li><strong>Swelling, heat or a burning smell:</strong> stop using it and call service at once.</li>
</ul>

<h2>Repair or replace?</h2>
<p>Not every tired battery needs replacing. A technician can test the cell groups and the BMS and tell you which way to go.</p>
{table(['Situation','Usually best','Why'],[
['One weak cell group, rest healthy','repair','replacing a group costs far less than a new pack'],
['BMS has failed, cells healthy','repair','a new BMS can restore the pack'],
['Most cells aged, range below about 60%','replace','repairs will not bring back lost capacity'],
['Swollen, burnt or water-damaged pack','replace','not safe to repair'],
['Old lead-acid battery','replace with lithium','lithium lasts several times longer'],
])}
<p>Avoid any shop that offers to "open and refill" a pack with unknown cells. Mixed or used cells often fail within months.</p>

<h2>What drives the price</h2>
<ul>
<li><strong>Ah size:</strong> more cells in parallel mean more range and a higher price.</li>
<li><strong>Cell quality:</strong> new, graded cells cost more but last longer.</li>
<li><strong>BMS:</strong> a good BMS with proper protection and balancing adds cost and protects the pack.</li>
<li><strong>Case and build:</strong> a strong, well-sealed case suits Indian roads and weather.</li>
<li><strong>Warranty:</strong> Litpax scooter packs carry 12–36 months as per policy.</li>
</ul>

<h2>Get the right replacement</h2>
<p>A wrong pack can damage the controller or simply not fit. Before you order, note these details:</p>
<ol>
<li><strong>Voltage:</strong> from the old battery label or the controller (48V, 60V or 72V).</li>
<li><strong>Battery box size:</strong> length, width and height.</li>
<li><strong>Connector:</strong> a photo of the plug and charging port.</li>
<li><strong>Motor power:</strong> Litpax 48V and 60V packs are for 1000–1200 W motors; the 74V pack suits 1000–1200 W motors and up to 2000 W with the right BMS.</li>
<li><strong>Daily distance:</strong> so the Ah option can be chosen for your range.</li>
</ol>

<h2>Upgrade while you replace</h2>
<ul>
<li><strong>More range:</strong> choose a higher-Ah option at the same voltage if your box has space.</li>
<li><strong>Lead-acid to lithium:</strong> switch to a lithium pack at the same voltage, with a lithium charger.</li>
<li><strong>Connected pack:</strong> ask about the Litpax Connect app on compatible packs to see charge and health over Bluetooth.</li>
</ul>
<p>Litpax builds <a href="/products/e-mobility">48V, 60V and 74V scooter packs</a> in multiple Ah options to fit common battery boxes.</p>

<h2>How to avoid overpaying</h2>
<ul>
<li>Compare quotes for the same voltage and similar range, not just the price.</li>
<li>Ask for the warranty in writing and a proper invoice.</li>
<li>Check whether the charger is included.</li>
<li>Be wary of prices far below the market range; they often mean used cells.</li>
</ul>
<p>For current market prices by voltage, see <a href="/blog/electric-scooter-lithium-battery-price-india">electric scooter lithium battery price in India</a>.</p>

{faq(('How much does it cost to replace an electric scooter battery?','In India, a 48V lithium pack typically costs about ₹18,000–₹27,000 and a 60V pack about ₹15,000–₹35,000 (December 2026 listings).'),
('How often does an electric scooter battery need replacing?','Usually every few years; Litpax packs are rated for 800–1200 cycles, about 3–5 years of use.'),
('Can an electric scooter battery be repaired?','Sometimes, if only a cell group or the BMS has failed; a test shows whether repair makes sense.'),
('Can I get more range with a replacement battery?','Yes, if a higher-Ah pack at the same voltage fits your battery box.'),
('Can I replace a lead-acid scooter battery with lithium?','Yes, with a lithium pack of the same voltage and a matching lithium charger.'),
('What details do I need to order a replacement pack?','The voltage, battery box size, a photo of the connector, motor power and your daily distance.'))}
<p>Replacing a scooter battery? See the <a href="/products/e-mobility">Litpax 48V, 60V and 74V packs</a> or <a href="/contact">ask for a quote</a>.</p>
'''

X = {}
X['lithium-battery-not-charging-causes-fixes'] = '''
<h2>What to tell service when you call</h2>
<p>A few details let the technician find the cause quickly, often on the first call:</p>
<ul>
<li>The battery model, serial number and purchase date.</li>
<li>What the charger or inverter shows: lights, error codes or messages.</li>
<li>When the problem started, and anything that changed just before: a new charger, a long trip, a power surge, heavy rain.</li>
<li>A voltage reading at the terminals, if you have a multimeter.</li>
</ul>
'''
X['e-rickshaw-battery-kitne-km-chalti-hai'] = f'''
<h2>रोज़ की कमाई और रेंज का हिसाब</h2>
<p>सही बैटरी चुनने के लिए पहले अपना रोज़ का सफ़र जानें। एक हफ्ते तक सुबह और शाम का मीटर नोट करें। फिर ऐसी बैटरी चुनें जिसकी रेंज आपके रोज़ के किलोमीटर से लगभग 20–25% ज़्यादा हो।</p>
{table(['रोज़ का सफ़र','सुझाई गई बैटरी','क्यों'],[
['60 – 80 किमी','51.2V 105Ah','बैटरी रोज़ पूरी खाली नहीं होती'],
['80 – 120 किमी','51.2V 150Ah','लंबी शिफ्ट में भी बीच में चार्ज की ज़रूरत कम'],
['भारी लोड या लोडर','60V 105Ah या 150Ah','ज़्यादा पावर, 60V कंट्रोलर के साथ'],
['दो शिफ्ट, 150 किमी से ज़्यादा','150Ah, दोपहर में टॉप-अप चार्ज','बैटरी पर कम दबाव'],
])}
<p>थोड़ी बड़ी बैटरी लेने का फायदा यह है कि बैटरी रोज़ गहराई तक खाली नहीं होती, जिससे उसकी उम्र भी बढ़ती है। बैटरी पुरानी होने पर भी आपका पूरा रूट आराम से निकल जाता है।</p>

<h2>चार्जिंग का सही तरीका</h2>
<ul>
<li>रात को ड्यूटी खत्म होने के बाद, बैटरी थोड़ी ठंडी होने पर चार्ज करें।</li>
<li>चार्जर सूखी और हवादार जगह पर रखें, पानी से दूर।</li>
<li>चार्जिंग पूरी होने पर चार्जर अपने आप बंद होना चाहिए; न हो तो सर्विस से बात करें।</li>
<li>बारिश में भीगा चार्जिंग पोर्ट पूरी तरह सूखने के बाद ही इस्तेमाल करें।</li>
</ul>
<p>ज़्यादा जानकारी: <a href="/blog/e-rickshaw-lithium-battery-charger-guide">ई-रिक्शा लिथियम चार्जर गाइड</a>।</p>
'''
X['e-rickshaw-battery-weight-lithium-vs-lead-acid'] = '''
<h2>Weight and the vehicle's load limit</h2>
<p>Every e-rickshaw has a permitted gross weight. Because a lighter battery takes less of that limit, the vehicle carries its passengers or goods with less strain on the motor, brakes and frame. Use the saving to run more comfortably within the limit, not to overload the vehicle. Overloading shortens battery life, raises current through the BMS and can void the warranty.</p>

<h2>Weight for e-loaders</h2>
<p>E-loaders carry heavy goods all day, so weight and power both matter. The Litpax <a href="/products/electric-rikshaw-battery-60v">60V e-rickshaw battery</a> is built for loaders and heavy e-rickshaws, with 105Ah (about 6.3 kWh) and 150Ah (about 9.0 kWh) options, high-current LiFePO₄ cells and an IP65 enclosure. It needs a 60V-compatible controller and suits 1200–2000 W motors. See the <a href="/blog/e-loader-lithium-battery-guide">e-loader battery guide</a>.</p>

<h2>Checklist before you buy</h2>
<ul>
<li>Ask for the exact weight and dimensions of the model on offer.</li>
<li>Confirm the voltage matches your controller.</li>
<li>Check the warranty: Litpax 51.2V e-rickshaw batteries carry 36 months.</li>
<li>Make sure a matched lithium charger is included or available.</li>
</ul>
'''
X['what-is-bms-in-lithium-battery'] = f'''
<h2>BMS in everyday life: three examples</h2>
<p><strong>E-rickshaw on a climb.</strong> A fully loaded e-rickshaw climbs a flyover. Current rises sharply. If the BMS sees current above its limit, or a cell voltage falling too low, it cuts power for a moment to protect the pack. A pack and BMS rated for the vehicle's motor avoid this.</p>
<p><strong>Scooter left in the sun.</strong> A scooter parked in afternoon sun is plugged in straight away. The BMS reads a high cell temperature and may hold back charging until the pack cools. Charging later, in the shade, solves it.</p>
<p><strong>Inverter battery during a long cut.</strong> The house runs on the battery all night. As the cells approach empty, the BMS switches off output before they are damaged. The inverter's own low-voltage cut-off should be set to act a little before the BMS, so the shutdown is smooth.</p>

<h2>Common BMS alarms and what they mean</h2>
{table(['Alarm or symptom','Likely cause','What to do'],[
['Over-voltage / charging stopped','charger voltage too high or cells unbalanced','check the charger; call service'],
['Under-voltage / no output','battery drained too low','connect the correct charger'],
['Over-current / cuts out on load','load higher than the BMS rating','reduce the load; check pack sizing'],
['High temperature','hot weather, poor airflow or heavy use','let it cool; improve ventilation'],
['Cell imbalance','one cell group drifting','let it balance on a full charge; get it tested if it repeats'],
])}
<p>If you own a Litpax pack with app support, the Litpax Connect app helps you see these readings. Share them with <a href="/service">service</a> for advice.</p>
'''
X['electric-scooter-battery-replacement-cost'] = f'''
<h2>Lithium vs lead-acid replacement: cost over time</h2>
<p>A lead-acid replacement costs less on the day, but it needs replacing much sooner. Comparing cost per year gives a fairer picture.</p>
{table(['Point','Lithium (NMC)','Lead-acid'],[
['Cycle life','800 – 1200 cycles','250 – 300 cycles'],
['Typical life','about 3 – 5 years','about 1 year'],
['Charging time','3 – 4 hours','8 – 10 hours'],
['Weight','60 – 70% lighter','very heavy'],
['Efficiency','90 – 95%','70 – 75%'],
['Maintenance','none','water topping, corrosion cleaning'],
])}
<p>These figures are from the Litpax scooter battery pages, which put one lithium pack at roughly 3–4 lead-acid sets. Fewer replacements and lower charging losses usually make lithium cheaper over the life of the scooter.</p>

<h2>Make the new battery last</h2>
<ul>
<li>Use only the matched lithium charger: 54.6V for 48V packs, 67.2V for 60V packs and 84.0V for 74V packs.</li>
<li>Charge between 0°C and 45°C, and let a hot pack cool first.</li>
<li>Avoid running the battery to empty every day.</li>
<li>Accelerate smoothly and keep tyres properly inflated.</li>
<li>For long storage, leave it about half charged and top it up every few weeks.</li>
</ul>
<p>Charging tips in detail: <a href="/blog/electric-scooter-battery-charging-time-charger">scooter battery charging time and chargers</a>.</p>
'''
for k, v in X.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)

Z = {
'e-rickshaw-battery-kitne-km-chalti-hai': '''
<h2>सर्दी और गर्मी में रेंज</h2>
<p>मौसम का भी रेंज पर असर होता है। सर्दियों की ठंडी सुबह में बैटरी से उतनी आसानी से करंट नहीं निकलता, इसलिए उस दिन रेंज थोड़ी कम लग सकती है। यह बैटरी की खराबी नहीं है; दिन गर्म होने पर रेंज सामान्य हो जाती है।</p>
<p>गर्मियों में लंबे समय तक तेज़ धूप में खड़ा करना बैटरी की उम्र घटाता है। दोपहर में जहां तक हो सके छांव में खड़ा करें और बहुत गर्म बैटरी को तुरंत चार्ज पर न लगाएं। ज़्यादा जानकारी: <a href="/blog/e-rickshaw-battery-summer-monsoon-care">गर्मी और बारिश में बैटरी की देखभाल</a>।</p>
''',
'e-rickshaw-battery-weight-lithium-vs-lead-acid': '''
<h2>Removing the old lead-acid set</h2>
<p>Old lead-acid batteries contain lead and acid, so do not throw them away or leave them in the open. Hand them to an authorised scrap dealer or recycler when you switch to lithium. Wear gloves, keep them upright, and wash your hands after handling them.</p>
''',
'electric-scooter-battery-replacement-cost': '''
<h2>Replacing under warranty</h2>
<p>If your pack is still inside its warranty period, call the seller or maker before paying for a new one. Keep the invoice, serial number and a short video of the problem ready. Litpax owners can call the 24×7 <a href="/service">service helpline</a>, which checks the problem on the phone first.</p>
''',
}
for k, v in Z.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)
B['electric-scooter-battery-replacement-cost'] = B['electric-scooter-battery-replacement-cost'].replace('<h2>FAQ</h2>', '''<h2>Selling or recycling the old pack</h2>
<p>An old lithium pack still holds energy, so never throw it in household waste or leave it in the sun. Tape over the connector, keep it dry and hand it to an authorised recycler or back to the battery seller. Do not buy or sell used cells for reuse in another scooter.</p>
<h2>FAQ</h2>''', 1)
