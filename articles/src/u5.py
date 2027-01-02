"""Update pack u02, part 1: longer versions of 5 queued cluster articles (c05).
Litpax facts only from seed_products.json and the product pages (January 2027)."""
from cluster_common import *

B = {}

# 1 ───────────────────────────────────────────────────────────────────────────
B['48v-lithium-battery-voltage-chart'] = f'''
<p>A 48V electric scooter lithium battery (13S NMC) is <strong>54.6V when fully charged, about 48.1V at its nominal middle point, and cut off by the BMS at about 36–39V</strong>. At rest, roughly 52V means about 80% charge and about 48.4V means about 40%.</p>
<p>This page gives the full voltage chart for a 48V scooter pack, explains how to read it correctly, and shows what the numbers tell you about your charger, your range and the health of your battery.</p>

<h2>Why a 48V battery is not always 48V</h2>
<p>"48V" is the nominal voltage, a middle value used to name the battery. The real voltage moves all the time. It rises to its highest point at the end of charging and falls slowly as you ride.</p>
<p>The Litpax <a href="/products/electric-bike-battery-48v">48V Electric Bike Battery</a> is built from 18650 NMC lithium-ion cells, <strong>13 in series (13S)</strong>, with 9 to 20 cells in parallel depending on the capacity you choose. Each cell is 3.7V nominal, so 13 × 3.7V gives about 48.1V.</p>
<ul>
<li>The <strong>series count (13S)</strong> sets the voltage.</li>
<li>The <strong>parallel count (9P to 20P)</strong> sets the Ah capacity and range.</li>
<li>So every 48V pack of this type follows the same voltage chart, whatever its Ah size.</li>
</ul>

<h2>48V scooter battery voltage chart (13S NMC)</h2>
{table(['State','Per cell','48V pack (13S)'],[
['Full charge','4.20V','54.6V'],
['Nominal (middle)','3.70V','about 48.1V'],
['Low, time to charge','about 3.40V','about 44.2V'],
['BMS cut-off','about 2.8V – 3.0V','about 36V – 39V (depends on BMS setting)'],
])}
<p>The full-charge and cut-off values above match the Litpax 48V technical data: full charge 54.6V and cut-off 36–39V depending on the BMS setting.</p>

<h2>Voltage to charge percentage</h2>
<p>You can estimate how much charge is left from the resting voltage. Resting means the scooter has been switched off, not charging, for at least 30 minutes.</p>
{table(['Charge left','Per cell (approx.)','48V pack at rest (approx.)'],[
['100%','4.20V','54.6V'],
['90%','about 4.08V','about 53.0V'],
['80%','about 4.00V','about 52.0V'],
['70%','about 3.92V','about 51.0V'],
['60%','about 3.85V','about 50.0V'],
['50%','about 3.78V','about 49.1V'],
['40%','about 3.72V','about 48.4V'],
['30%','about 3.66V','about 47.6V'],
['20%','about 3.60V','about 46.8V'],
['10%','about 3.45V','about 44.9V'],
['0% (usable)','about 3.2V','about 42V and below'],
])}
<p>These are approximate values for NMC cells. Cells from different makers, the pack's age and the temperature all shift them a little, so use the table as a guide rather than an exact meter.</p>

<h2>How to read the voltage correctly</h2>
<p>Most wrong readings come from measuring at the wrong time. Voltage jumps up on the charger and drops down under load, so neither moment tells you the true charge.</p>
<ul>
<li><strong>After charging:</strong> wait 30–60 minutes. A pack that reads 54.6V on the charger may settle a little lower.</li>
<li><strong>After riding:</strong> wait 30 minutes. Voltage recovers once the load is removed.</li>
<li><strong>While riding:</strong> a drop of a few volts on acceleration or a climb is normal. A very large drop is not.</li>
<li><strong>Use a good multimeter</strong> on the main terminals or the charge port, with the scooter switched off.</li>
</ul>

<h2>Charging voltage and the right charger</h2>
<p>A 13S NMC pack needs a lithium charger that stops at <strong>54.6V</strong>. The charger's label usually says "54.6V" as its output. With the recommended charger, a full charge takes about <strong>3–4 hours</strong>.</p>
{table(['Charger','Safe for a Litpax 48V scooter pack?','Why'],[
['Lithium charger, 54.6V output','Yes','Matches the 13S NMC full-charge voltage'],
['Lithium charger with a different output voltage','No','Made for a different cell count or chemistry'],
['Lead-acid 48V charger','No','Different charging stages can overcharge lithium cells'],
['60V or 74V lithium charger','No','Far too high for a 48V pack'],
])}
<p>Always check the label before connecting a charger you have not used before. The BMS protects against over-charge, but it should be a last line of defence, not the normal way charging stops.</p>

<h2>Comparing 48V, 60V and 74V scooter packs</h2>
<p>Litpax makes three scooter voltages. They all use the same 18650 NMC cells, so the per-cell values stay the same and only the series count changes.</p>
{table(['Pack','Cells in series','Nominal','Full charge','BMS cut-off'],[
['<a href="/products/electric-bike-battery-48v">48V</a>','13S','about 48.1V','54.6V','about 36V – 39V'],
['<a href="/products/electric-bike-battery-60v">60V</a>','16S','about 59.2V','67.2V','about 44.8V – 48V'],
['<a href="/products/electric-bike-battery-74v">74V</a>','20S','about 74.0V','84.0V','about 56V – 60V'],
])}
<p>For the 60V chart in detail, see the <a href="/blog/60v-lithium-battery-voltage-chart">60V lithium battery voltage chart</a>.</p>

<h2>When the numbers look wrong</h2>
<p>A voltage reading is one of the easiest health checks you can do at home. These patterns are worth acting on:</p>
<ul>
<li><strong>Full charge settles well below about 53V:</strong> a weak cell group, a BMS balancing issue or a charger that stops too early.</li>
<li><strong>Voltage falls fast under light load:</strong> ageing cells that can no longer deliver current.</li>
<li><strong>Range has dropped a lot but the voltage looks normal:</strong> capacity has faded; the voltage shows charge level, not how many Ah are left.</li>
<li><strong>Reads 0V or nothing:</strong> the BMS may have switched off after a deep discharge. Connect the correct charger and call service if it does not wake.</li>
</ul>
<p>Never open the pack to measure individual cells yourself. Share your readings with the Litpax <a href="/service">service team</a>, who can tell you what they mean.</p>

<h2>Keep the voltage in the healthy range</h2>
<ul>
<li>Charge before the pack falls below about 20% when you can.</li>
<li>Charge between 0°C and 45°C, the charging range on the Litpax 48V technical data.</li>
<li>Do not leave the scooter fully empty for days; the BMS still draws a tiny current.</li>
<li>For long storage, leave the pack around half charged and top it up every few weeks.</li>
</ul>

{faq(('What is the full charge voltage of a 48V lithium battery?','54.6V for a 13S NMC electric scooter pack such as the Litpax 48V battery.'),
('What is the cut-off voltage of a 48V lithium scooter battery?','About 36–39V, depending on the BMS setting; usable charge is mostly gone by about 42V.'),
('Is 52V good for a 48V battery?','Yes. At rest, about 52V means the pack is roughly 80% charged.'),
('What voltage is 50% on a 48V lithium battery?','About 49V at rest for a 13S NMC pack.'),
('Which charger should I use for a 48V lithium scooter battery?','A lithium charger with a 54.6V output, made for 13S packs; never a lead-acid charger.'),
('Why does my 48V battery voltage drop when I ride?','A short dip under load is normal and recovers at rest; a very large or fast drop points to ageing cells.'))}
<p>Need a new pack? See the <a href="/products/electric-bike-battery-48v">Litpax 48V Electric Bike Battery</a> or <a href="/contact">ask for a quote</a>.</p>
'''

# 2 ───────────────────────────────────────────────────────────────────────────
B['lithium-battery-for-ups-computer'] = f'''
<p><strong>Yes, a lithium battery can power a UPS</strong> for computers, Wi-Fi and CCTV, as long as the UPS takes an external battery at the right voltage and its charger suits LiFePO₄. A 12.8V 100Ah lithium battery can run a 25 W router for around 40 hours, or a 200 W desktop PC for about 5 hours.</p>
<p>Below you will find typical UPS loads, backup times for 12.8V and 25.6V lithium batteries, the checks to make before switching from a sealed lead-acid (SMF) battery, and when a home inverter battery is the better choice.</p>

<h2>What a UPS does, and where the battery fits</h2>
<p>A UPS keeps computers and network equipment running without a break when mains power fails. Small desktop UPS units have a small battery built in. Larger "long backup" UPS units and home-office inverters connect to an external battery.</p>
<ul>
<li><strong>Built-in battery UPS (600–1,000 VA):</strong> gives a few minutes to save work and shut down. Replace with the exact matched battery for that model.</li>
<li><strong>External-battery UPS:</strong> designed to run for hours from a bigger battery. This is where a lithium battery makes the most sense.</li>
<li><strong>Home inverter:</strong> often used as a UPS for a whole room or small office. Works well with a 12.8V or 25.6V lithium battery.</li>
</ul>

<h2>Typical UPS loads</h2>
{table(['Device','Typical draw'],[
['Wi-Fi router + fibre ONT','10 – 25 W'],
['Laptop on charge','45 – 90 W'],
['Desktop PC + monitor','100 – 250 W'],
['4-camera CCTV with DVR','30 – 60 W'],
['8-camera CCTV with NVR','60 – 120 W'],
['Billing PC + thermal printer (idle)','80 – 150 W'],
['Small network switch','5 – 20 W'],
])}
<p>Check the label or adapter of each device for its real wattage. Add them up to get the load your UPS and battery must carry.</p>

<h2>How long a lithium battery runs a UPS</h2>
<p>Backup time is simply the battery's usable energy divided by the load. A Litpax <a href="/products/inverter-battery-12-8v">12.8V 100Ah battery</a> stores 1,280 Wh. We allow about 15–20% for UPS losses and the reserve the battery keeps.</p>
{table(['Load','12.8V 100Ah (1.28 kWh)','25.6V 100Ah (2.56 kWh)'],[
['25 W (router + ONT)','about 40 h','about 80 h'],
['60 W (4-camera CCTV)','about 17 h','about 34 h'],
['120 W (router + CCTV + switch)','about 8.5 h','about 17 h'],
['200 W (desktop PC + monitor)','about 5 h','about 10 h'],
['400 W (two PCs + network)','about 2.5 h','about 5 h'],
])}
<p>These are estimates at a steady load. Real backup depends on the UPS's efficiency, how busy the computers are and the battery's age. For the method behind these numbers, see <a href="/blog/ah-wh-kwh-battery-calculator-explained">Ah, Wh and kWh explained</a>.</p>

<h2>Lithium vs SMF battery for a UPS</h2>
{table(['Point','LiFePO₄ lithium','Sealed lead-acid (SMF)'],[
['Cycle life','Litpax 12.8V: 3,000 cycles','about 300–400 cycles for lead-acid'],
['Weight (100Ah class)','Litpax 12.8V 100Ah: 12 kg','much heavier'],
['Usable energy','most of the capacity (up to 95–99%)','about half, to protect the battery'],
['Self-discharge','about 1% a month','higher; needs regular charging'],
['Upfront cost','higher','lower'],
['Maintenance','none','none, but shorter life'],
])}
<p>For a UPS that runs daily through power cuts, lithium's much longer cycle life usually makes it cheaper per year. For a UPS that is rarely used, the difference is smaller.</p>

<h2>Checks before you switch to lithium</h2>
<p>Not every UPS is ready for a lithium battery. Go through these points first, or ask your installer to.</p>
<ul>
<li><strong>Battery voltage:</strong> a 12V UPS needs a 12.8V lithium battery; a 24V UPS needs 25.6V. Never mix voltages.</li>
<li><strong>Charger settings:</strong> the UPS must charge to a level suitable for LiFePO₄. Some models have a lithium or "user" setting; others are fixed for lead-acid.</li>
<li><strong>Low-voltage cut-off:</strong> it should switch off before the lithium battery's own BMS cuts out.</li>
<li><strong>External battery port:</strong> built-in-battery UPS units rarely suit a swap; long-backup models with an external port are easier.</li>
<li><strong>Cables and fuse:</strong> use short, thick cables and a correctly rated fuse close to the battery.</li>
</ul>
<p>If your UPS behaves like a home inverter, the same rules apply as in <a href="/blog/lithium-battery-with-normal-inverter">using a lithium battery with a normal inverter</a>.</p>

<h2>Which Litpax battery fits which UPS</h2>
<ul>
<li><a href="/products/inverter-battery-12-8v">12.8V LiFePO₄</a> for 12V UPS and inverters: 1.28 kWh at 100Ah, 12 kg, about 1% self-discharge a month.</li>
<li><a href="/products/inverter-battery-25-6v">25.6V LiFePO₄</a> for 24V UPS and inverters: 100, 150, 200 or 300Ah, 95% usable depth, replaces two 12V lead-acid batteries.</li>
<li><a href="/products/custom">Custom packs</a> for special UPS cabinets, racks or voltages.</li>
</ul>

<h2>Tips for long UPS battery life</h2>
<ul>
<li>Keep the battery in a cool, dry, ventilated place, away from direct sun.</li>
<li>Do not load the UPS beyond its rated watts; overload alarms stress both UPS and battery.</li>
<li>Shut down computers properly before the battery runs flat.</li>
<li>Test the backup every few months by switching off mains for a short time.</li>
</ul>

{faq(('Can I use a lithium battery in a UPS?','Yes, in most UPS units with an external battery port and a charger that suits LiFePO₄; built-in UPS batteries need the matched replacement.'),
('How long will a 100Ah lithium battery run a computer?','About 5 hours for a 200 W desktop PC and monitor on a 12.8V 100Ah battery.'),
('How long will a lithium battery run a Wi-Fi router?','Around 40 hours for a 25 W router and ONT on a 12.8V 100Ah battery.'),
('Is lithium better than an SMF battery for a UPS?','Yes for daily use: it lasts far more cycles and weighs less, though it costs more upfront.'),
('Which lithium battery is used for a 24V UPS?','A 25.6V LiFePO₄ battery, which replaces two 12V lead-acid batteries.'),
('Can a lithium battery run CCTV during power cuts?','Yes. A 12.8V 100Ah battery can run a 60 W 4-camera CCTV system for about 17 hours.'))}
<p>Need a UPS or inverter battery? See the <a href="/products/inverter-battery-12-8v">Litpax 12.8V LiFePO₄ battery</a> or <a href="/contact">ask for a quote</a>.</p>
'''

# 3 ───────────────────────────────────────────────────────────────────────────
B['scooty-lithium-battery-kitne-ki-aati-hai'] = f'''
<p>इलेक्ट्रिक स्कूटी की लिथियम बैटरी के आम बाज़ार दाम (दिसंबर 2026): <strong>48V बैटरी लगभग ₹18,000 – ₹27,000</strong>, <strong>60V बैटरी लगभग ₹15,000 – ₹35,000</strong> और <strong>72V-क्लास बैटरी लगभग ₹55,000 – ₹60,000</strong>। दाम Ah (क्षमता), सेल की क्वालिटी, BMS और वारंटी से बदलता है।</p>
<p>इस लेख में हम बताते हैं कि किस वोल्टेज की बैटरी कितने की आती है, कितने किलोमीटर चलती है, दाम में फर्क क्यों होता है, और नई बैटरी लेने से पहले क्या-क्या जांचें।</p>

<h2>स्कूटी बैटरी के आम दाम</h2>
{table(['बैटरी','आम बाज़ार दाम (दिसंबर 2026)','किसके लिए'],[
['48V लिथियम (आम 24–30Ah)','लगभग ₹18,000 – ₹27,000','शहर में रोज़ की छोटी-मध्यम दूरी'],
['60V लिथियम (आम 30Ah)','लगभग ₹15,000 – ₹35,000','ज़्यादा रेंज और बेहतर पिकअप'],
['72V-क्लास लिथियम (आम 40–45Ah)','लगभग ₹55,000 – ₹60,000','तेज़ और लंबी दूरी वाली स्कूटी'],
])}
<p><em>ये भारत में दिसंबर 2026 में दिखे आम बाज़ार दाम हैं, अलग-अलग ब्रांड, सेल और वारंटी मिलाकर। यह सिर्फ़ अंदाज़ा है, कोटेशन नहीं, और सेल के दाम के साथ बदलता है। Litpax का आज का दाम जानने के लिए <a href="/contact">पूछताछ भेजें</a> या इस पेज के ऊपर दिए नंबर पर कॉल करें।</em></p>

<h2>Litpax स्कूटर बैटरी: 48V, 60V और 74V</h2>
<p>Litpax तीन वोल्टेज में स्कूटर बैटरी बनाती है। तीनों में 18650 NMC लिथियम-आयन सेल और स्मार्ट BMS है, और हर वोल्टेज कई Ah विकल्पों में मिलता है।</p>
{table(['बैटरी','सेल सीरीज़','फुल चार्ज वोल्टेज','मोटर','वारंटी'],[
['<a href="/products/electric-bike-battery-48v">48V</a>','13S','54.6V','1000 – 1200 W','12 – 36 महीने'],
['<a href="/products/electric-bike-battery-60v">60V</a>','16S','67.2V','1000 – 1200 W','12 – 36 महीने'],
['<a href="/products/electric-bike-battery-74v">74V</a> (72V-क्लास)','20S','84.0V','1000 – 1200 W, सही BMS के साथ 2000 W तक','12 – 36 महीने'],
])}
<p>तीनों पैक 80% क्षमता तक 800–1200 साइकिल के लिए रेटेड हैं। Litpax के अनुसार एक लिथियम पैक लगभग 3–5 साल चलता है, जबकि लेड-एसिड लगभग 1 साल।</p>

<h2>कितने किलोमीटर चलती है?</h2>
<p>रेंज बैटरी की ऊर्जा (Wh), मोटर, वज़न, सड़क और चलाने के तरीके पर निर्भर करती है। नीचे आम बाज़ार पैक का मोटा अंदाज़ा है:</p>
<ul>
<li><strong>48V (24–30Ah):</strong> लगभग 35 – 55 किमी</li>
<li><strong>60V (30Ah):</strong> लगभग 50 – 70 किमी</li>
<li><strong>72V-क्लास (40–45Ah):</strong> लगभग 80 – 110 किमी</li>
</ul>
<p>ज़्यादा Ah का मतलब ज़्यादा किलोमीटर, पर दाम और वज़न भी ज़्यादा। अपने रोज़ के सफ़र से 20–30% ज़्यादा रेंज वाली बैटरी लें ताकि बैटरी पुरानी होने पर भी काम चले।</p>

<h2>दाम अलग-अलग क्यों होता है?</h2>
<p>एक ही वोल्टेज की दो बैटरियों का दाम बहुत अलग हो सकता है। इसके मुख्य कारण:</p>
<ul>
<li><strong>Ah क्षमता:</strong> ज़्यादा सेल = ज़्यादा दाम और ज़्यादा रेंज।</li>
<li><strong>सेल की क्वालिटी:</strong> नए, ग्रेड किए हुए सेल महंगे होते हैं पर ज़्यादा चलते हैं। बहुत सस्ती बैटरी में अक्सर पुराने या मिले-जुले सेल होते हैं।</li>
<li><strong>BMS:</strong> अच्छा BMS ओवरचार्ज, ओवर-डिस्चार्ज, शॉर्ट-सर्किट और गर्मी से बचाता है और सेल बैलेंस रखता है।</li>
<li><strong>बनावट:</strong> मज़बूत केस, अच्छी वायरिंग और कनेक्टर।</li>
<li><strong>वारंटी:</strong> लंबी वारंटी आमतौर पर बेहतर सेल का संकेत है।</li>
</ul>

<h2>सही बैटरी कैसे चुनें</h2>
<ul>
<li><strong>वोल्टेज मिलाएं:</strong> पुरानी बैटरी या कंट्रोलर पर लिखा वोल्टेज (48V, 60V या 72V) ही लें। गलत वोल्टेज से कंट्रोलर खराब हो सकता है।</li>
<li><strong>बैटरी बॉक्स नापें:</strong> लंबाई, चौड़ाई, ऊंचाई नापकर बताएं ताकि पैक ठीक से फिट हो।</li>
<li><strong>कनेक्टर देखें:</strong> स्कूटी का प्लग और चार्जिंग पोर्ट मैच होना चाहिए।</li>
<li><strong>चार्जर:</strong> उसी वोल्टेज का लिथियम चार्जर ही इस्तेमाल करें। 48V पैक के लिए 54.6V वाला चार्जर।</li>
<li><strong>वारंटी और सर्विस:</strong> पूछें कि खराबी आने पर किसे फोन करना है।</li>
</ul>

<h2>लेड-एसिड से लिथियम: फायदे</h2>
{table(['बात','लिथियम','लेड-एसिड'],[
['साइकिल लाइफ','800 – 1200 साइकिल','250 – 300 साइकिल'],
['चार्जिंग समय','3 – 4 घंटे','8 – 10 घंटे'],
['वज़न','60 – 70% हल्की','बहुत भारी'],
['मेंटेनेंस','कोई नहीं','पानी भरना, टर्मिनल साफ़ करना'],
['कितने साल','लगभग 3 – 5 साल','लगभग 1 साल'],
])}
<p>ये तुलना Litpax स्कूटर बैटरी पेज के आंकड़ों पर है। शुरुआत में लिथियम महंगी है, पर एक लिथियम पैक लगभग 3–4 लेड-एसिड सेट के बराबर चलता है।</p>

<h2>बैटरी लंबी चलाने के आसान तरीके</h2>
<ul>
<li>बैटरी को पूरी तरह खाली होने से पहले चार्ज करें।</li>
<li>धूप में खड़ी गर्म स्कूटी को थोड़ा ठंडा होने के बाद चार्ज करें।</li>
<li>झटके से स्पीड न बढ़ाएं, धीरे-धीरे एक्सेलरेट करें।</li>
<li>टायर में सही हवा रखें।</li>
</ul>

{faq(('60 वोल्ट लिथियम बैटरी कितने की आती है?','आम 60V 30Ah स्कूटर बैटरी भारत में लगभग ₹15,000 से ₹35,000 में मिलती है (दिसंबर 2026 के बाज़ार दाम)।'),
('48 वोल्ट लिथियम बैटरी की कीमत क्या है?','आम 48V 24–30Ah स्कूटर बैटरी लगभग ₹18,000 से ₹27,000 की होती है (दिसंबर 2026)।'),
('72 वोल्ट लिथियम बैटरी कितने की आती है?','आम 72V-क्लास 40–45Ah बैटरी लगभग ₹55,000 से ₹60,000 की होती है (दिसंबर 2026)।'),
('क्या लेड-एसिड स्कूटी में लिथियम बैटरी लग सकती है?','हां, उसी वोल्टेज की लिथियम बैटरी लगाएं जो बॉक्स में फिट हो, और साथ में लिथियम चार्जर इस्तेमाल करें।'),
('स्कूटी की लिथियम बैटरी कितने साल चलती है?','Litpax के अनुसार लिथियम स्कूटर पैक लगभग 3–5 साल चलता है, जबकि लेड-एसिड लगभग 1 साल।'),
('Litpax स्कूटर बैटरी पर कितनी वारंटी है?','Litpax 48V, 60V और 74V स्कूटर बैटरी पर पॉलिसी के अनुसार 12 से 36 महीने की वारंटी है।'))}
<p>Litpax की <a href="/products/e-mobility">48V, 60V और 74V स्कूटर बैटरी</a> देखें या <a href="/contact">आज का दाम पूछें</a>।</p>
'''

# 4 ───────────────────────────────────────────────────────────────────────────
B['e-rickshaw-battery-warranty-what-is-covered'] = f'''
<p>An e-rickshaw battery warranty covers <strong>manufacturing defects and abnormal loss of performance</strong> for a set number of months, as long as the battery was charged and used correctly. Litpax 51.2V e-rickshaw batteries carry a <strong>36-month warranty</strong>. Claims are usually refused when the pack was opened, charged with the wrong charger or damaged.</p>
<p>This guide explains what to check in a warranty before you buy, what usually voids it, how lithium and lead-acid warranties differ, and the exact steps and documents for a quick claim.</p>

<h2>Why the warranty matters so much</h2>
<p>For an e-rickshaw driver, the battery is the most expensive part after the vehicle itself, and it earns money every day. A battery that fails in the second year without a usable warranty can cost weeks of income.</p>
<p>So compare warranties as carefully as prices. A slightly cheaper battery with a short or unclear warranty often costs more in the end.</p>

<h2>What to check before you buy</h2>
{table(['Check','What to look for'],[
['Length in months','Litpax 51.2V e-rickshaw batteries: 36 months'],
['What is covered','manufacturing defects and abnormal loss of capacity'],
['Repair, replace or pro-rata','whether a faulty pack is repaired, replaced or credited by age'],
['Where you claim','dealer, factory helpline or both'],
['What voids it','opening the pack, wrong charger, water entry, physical damage, overloading'],
['Proof needed','invoice, serial number, warranty card'],
])}
<p>Ask the seller to write the warranty terms on the invoice or give you the warranty card at the time of purchase. A verbal promise is hard to claim against.</p>

<h2>Lithium vs lead-acid warranties</h2>
<p>Lithium batteries usually come with longer warranties because the cells last far more cycles. Lead-acid e-rickshaw batteries often need replacing much sooner, so their warranties tend to be shorter.</p>
{table(['Point','Lithium (LiFePO₄)','Lead-acid'],[
['Typical life','Litpax 51.2V: more than 4,000 cycles at 80% DOD','far fewer cycles'],
['Warranty length','Litpax 51.2V: 36 months','usually shorter'],
['Maintenance needed to keep warranty','use the matched lithium charger','water topping, terminal cleaning'],
['Common claim issue','wrong charger or opened pack','low water, sulphation from undercharging'],
])}
<p>For a fuller comparison, read <a href="/blog/lead-acid-vs-lithium-battery-for-e-rickshaw">lead-acid vs lithium battery for e-rickshaw</a>.</p>

<h2>Common reasons claims are refused</h2>
<p>Most refused claims come down to a few avoidable mistakes. Knowing them protects both your battery and your warranty.</p>
<ul>
<li><strong>The pack was opened</strong> or the BMS was bypassed by a local mechanic.</li>
<li><strong>A lead-acid or wrong-voltage charger was used.</strong> The Litpax 51.2V needs a lithium CC/CV charger with a 58.4V charge voltage.</li>
<li><strong>Physical damage:</strong> an accident, a crushed case or a loose pack that slid and hit the frame.</li>
<li><strong>Water entry beyond the rating.</strong> The Litpax 51.2V has an IP65 enclosure, which protects against dust and water jets, not driving through deep water.</li>
<li><strong>Wrong controller:</strong> a 60V pack needs a 60V-compatible controller; a 51.2V pack works with 48V controllers.</li>
<li><strong>Serial number label missing or damaged.</strong></li>
</ul>

<h2>How to claim with Litpax</h2>
<ol>
<li>Call the 24×7 helpline or WhatsApp the service number shown on the <a href="/service">service page</a>. You can call even if you bought through a dealer.</li>
<li>Share the serial number, the invoice or purchase date, your dealer's name, and a photo or short video of the problem.</li>
<li>Our technician checks the problem with you on the phone. On compatible packs, the Litpax Connect app shows charge, voltage, temperature and health over Bluetooth, which speeds this up.</li>
<li>If the problem is covered, we arrange the repair or replacement, usually through your dealer.</li>
</ol>
<p>More detail on calling us is in <a href="/blog/lithium-battery-customer-care-warranty-claim">lithium battery customer care and warranty claims</a>.</p>

<h2>Keep these ready</h2>
<ul>
<li>The invoice and warranty card, kept dry in a plastic folder.</li>
<li>A phone photo of the serial number label, taken on the day you buy.</li>
<li>The charger that came with the battery.</li>
<li>A note of the date and symptoms when a problem starts.</li>
</ul>

<h2>Habits that protect your warranty</h2>
<p>The same habits that keep a battery healthy also keep the warranty valid.</p>
<ul>
<li>Charge only with the matched lithium charger, in a dry place.</li>
<li>Fix the pack firmly in the battery box so it cannot slide or vibrate loose.</li>
<li>Do not overload the vehicle beyond its permitted passengers or goods.</li>
<li>Let a very hot battery cool in the shade before charging. See <a href="/blog/e-rickshaw-battery-summer-monsoon-care">summer and monsoon battery care</a>.</li>
<li>Call service early when range drops suddenly, rather than letting a local shop open the pack.</li>
</ul>

{faq(('How many years warranty does an e-rickshaw lithium battery have?','It depends on the maker; Litpax 51.2V e-rickshaw batteries carry a 36-month warranty.'),
('Does using a different charger void the warranty?','It can. Using a lead-acid or wrong-voltage charger is one of the most common reasons claims are refused.'),
('Can I claim the warranty directly with the company?','Yes, with Litpax you can call the 24×7 helpline even if you bought the battery from a dealer.'),
('What documents do I need for a battery warranty claim?','The invoice or purchase date, the serial number, the dealer name and a photo or video of the problem.'),
('Does water damage void an e-rickshaw battery warranty?','Usually yes, if water got in beyond the battery’s rating; the Litpax 51.2V is IP65, which does not cover submersion.'),
('Will opening the battery pack void the warranty?','Yes. Never let anyone open the pack or bypass the BMS; call service instead.'))}
<p>Need a battery with a clear warranty? See the <a href="/products/electric-rikshaw-battery-51-2v">Litpax 51.2V e-rickshaw battery</a> or <a href="/contact">ask for a quote</a>.</p>
'''

# 5 ───────────────────────────────────────────────────────────────────────────
B['portable-power-station-price-india'] = f'''
<p>Portable power station prices in India depend on two numbers: <strong>battery size in Wh</strong> and <strong>output in watts</strong>. As a rough guide, a ~300 Wh unit runs a laptop, router and phones; a ~1,000 Wh unit adds a TV and more lights; and a ~2,000 Wh unit with 1,000 W output runs fans, lights, TV and Wi-Fi through a long power cut.</p>
<p>This guide shows what you get at each size, how to compare value fairly between models, and the questions to ask before you buy. For today's Litpax price, <a href="/contact">send an enquiry</a>.</p>

<h2>What is a portable power station?</h2>
<p>A portable power station is a lithium battery, an inverter and a set of sockets in one box. You charge it from the wall or a solar panel, then carry it where you need power.</p>
<ul>
<li>No installation or wiring, unlike a home inverter.</li>
<li>Silent and fume-free, unlike a generator.</li>
<li>Useful at home during cuts, at shops and stalls, on farms, at events and when travelling.</li>
</ul>
<p>For a side-by-side with fixed systems, see <a href="/blog/portable-power-station-vs-home-inverter">portable power station vs home inverter</a>.</p>

<h2>What each size runs</h2>
{table(['Size (battery)','Typical output','What it runs well'],[
['about 300 Wh','100 – 300 W','laptop, phones, router, camera, small fan, CPAP'],
['about 500 – 1,000 Wh','300 – 800 W','add an LED TV, more lights and small appliances'],
['about 2,000 Wh','about 1,000 W','fans, lights, TV and Wi-Fi for hours; short use of a mini fridge or cooler'],
])}
<p>The battery (Wh) decides <strong>how long</strong> it runs. The output (W) decides <strong>what</strong> it can run at the same time.</p>

<h2>How long each size lasts</h2>
<p>Runtime is roughly the usable energy divided by your load. For the Litpax Portable Inverter 1000W, the runtime calculator uses 2 kWh capacity and about 85% usable energy.</p>
{table(['Load','Watts (approx.)','~300 Wh unit','~2,000 Wh unit'],[
['Router + 2 phones charging','about 30 W','about 8 – 9 h','about 55 h'],
['Laptop + router','about 80 W','about 3 h','about 20 h'],
['4 LED bulbs + 2 ceiling fans + router','about 200 W','about 1.3 h, if its output allows 200 W','about 8 h'],
['Above + 32" LED TV','about 260 W','about 1 h, if its output allows 260 W','about 6.5 h'],
])}
<p>These are estimates at a steady load. Real runtime depends on your appliances, fan speed and the unit's efficiency.</p>

<h2>How to compare value</h2>
<p>Two units at the same price can be very different in what they deliver. Use these checks to compare fairly:</p>
<ul>
<li><strong>Price per Wh:</strong> divide the price by the battery Wh. Lower is better value for runtime.</li>
<li><strong>Continuous output:</strong> must be higher than the total of everything you switch on together.</li>
<li><strong>Charging options:</strong> wall only, or wall and solar.</li>
<li><strong>Outputs:</strong> AC sockets, USB ports and whether AC and DC have separate switches.</li>
<li><strong>Build:</strong> a metal case and carry handle suit outdoor and farm use.</li>
<li><strong>Warranty and service:</strong> who repairs it, and how long the cover lasts.</li>
</ul>

<h2>Litpax portable options</h2>
{table(['Model','Battery','Output','Charging','Good for'],[
['<a href="/products/portable-inverter-1000w">Portable Inverter 1000W</a>','2 kWh built-in lithium','1,000 W AC + USB','solar + wall (AC input, max 10 A)','home power cuts, shops, farms, events, camping'],
['<a href="/products/portable">311Wh Portable Power Bank</a>','311 Wh (84,150 mAh)','150 W AC','fast charging via adapter','laptops, cameras, drones, CCTV, CPAP and travel'],
])}
<p>The Portable Inverter 1000W has a metal case with a carry handle, separate AC and DC switches and a 4-step battery indicator. The 311Wh Power Bank carries a 60-month product warranty and 6 months on accessories, with protection against over-current, over-charge and over-temperature.</p>

<h2>What makes prices go up</h2>
<ul>
<li><strong>Bigger battery:</strong> the cells are the most expensive part.</li>
<li><strong>Higher output:</strong> a stronger inverter costs more.</li>
<li><strong>Solar input:</strong> a built-in solar charge controller adds value.</li>
<li><strong>Extra features:</strong> displays, apps, wireless charging and more ports.</li>
<li><strong>Accessories:</strong> a solar panel, cables or a carry bag may be sold separately.</li>
</ul>

<h2>Questions to ask before you buy</h2>
<ul>
<li>What exactly will I run, and for how many hours?</li>
<li>Do any appliances have a high starting power, such as a fridge or cooler?</li>
<li>Will I charge it from solar? What panel size does it need?</li>
<li>What is in the box, and what is the warranty?</li>
</ul>
<p>For help choosing a size, read the <a href="/blog/portable-power-station-india-size-guide">portable power station size guide</a> or the <a href="/blog/1000w-portable-inverter-uses-appliance-list">1000W portable inverter appliance list</a>.</p>

{faq(('What decides the price of a portable power station in India?','Mainly the battery size in Wh and the output in watts; compare price per Wh and make sure the output covers your devices.'),
('How long will a 2 kWh portable power station run a fan?','A 75 W ceiling fan can run for roughly 20 hours on a 2 kWh unit with about 85% usable energy.'),
('Can a portable power station run a fridge?','A 1,000 W unit with a 2 kWh battery can run a small fridge for some hours; check the fridge’s starting power first.'),
('Can I charge a portable power station with solar?','Yes, if it has a solar input, as the Litpax Portable Inverter 1000W does.'),
('Which portable power station is good for a laptop and CPAP?','A ~300 Wh unit such as the Litpax 311Wh Power Bank with 150 W AC output suits laptops and CPAP machines.'),
('Is a portable power station better than a generator?','For homes and small loads, yes: it is silent, fume-free and needs no fuel, but it cannot run heavy loads for long.'))}
<p>See the <a href="/products/portable-inverter-1000w">Litpax Portable Inverter 1000W</a> or <a href="/contact">ask us for today's price</a>.</p>
'''

X = {}
X['48v-lithium-battery-voltage-chart'] = f'''
<h2>What the voltage tells you about range</h2>
<p>Voltage shows how full the battery is, not how big it is. A 48V pack with more cells in parallel shows the same 52V at 80% as a smaller pack, but it carries you further because it holds more Ah.</p>
<p>That is why two scooters with "48V" batteries can have very different range. On the Litpax 48V page, the range estimates grow with each step up in parallel cells, from the smallest 9P pack to the largest 20P pack, for both 1000 W and 1200 W motors.</p>
<ul>
<li><strong>Same voltage, more Ah:</strong> more range, more weight, higher price.</li>
<li><strong>Same Ah, higher voltage:</strong> more energy and usually better speed, but it needs a matching controller and charger.</li>
<li><strong>A fading pack:</strong> the voltage chart stays the same, but the pack reaches each step sooner.</li>
</ul>

<h2>Voltage sag: what is normal under load</h2>
<p>When you twist the throttle, current rises and the pack voltage dips for a moment. This is called voltage sag. A healthy pack sags a little and recovers quickly; an ageing pack sags more and recovers slowly.</p>
{table(['What you see','Likely meaning','What to do'],[
['Small dip on hard acceleration, quick recovery','normal behaviour','nothing'],
['Big dip on every climb, scooter slows sharply','ageing cells or a pack too small for the motor','check range; ask about a higher-Ah pack'],
['Scooter cuts out when the meter still shows charge','BMS low-voltage cut-off triggered by sag','charge earlier; get the pack tested'],
['Meter jumps up and down while riding','normal sag, or a loose connection','check connectors with the power off'],
])}
<p>The Litpax 48V pack is rated for 20–40 A continuous and 40–70 A peak discharge, depending on the design. A controller that pulls more than the pack can give will cause heavy sag and early cut-outs.</p>

<h2>Temperature and voltage</h2>
<p>Cold weather lowers the voltage under load and reduces range for the day, even if the battery is healthy. Heat does the opposite in the short term, but long hours in strong sun age cells faster. Park in the shade when you can, and let a hot pack cool before charging.</p>
'''
X['lithium-battery-for-ups-computer'] = f'''
<h2>Worked example: a small office</h2>
<p>Say a small office runs two desktop PCs, a billing printer, a Wi-Fi router and a 4-camera CCTV system. Add up the loads:</p>
<ul>
<li>Two PCs with monitors: about 2 × 150 W = 300 W</li>
<li>Router and ONT: about 20 W</li>
<li>CCTV with DVR: about 50 W</li>
<li>Printer on standby: about 10 W</li>
</ul>
<p>The total is about 380 W. A 25.6V 100Ah lithium battery stores 2,560 Wh; after about 20% for losses and reserve, that is roughly 2,050 Wh, or about <strong>5 hours</strong> of backup. A 25.6V 200Ah battery would give about 10 hours.</p>
<p>If only the router and CCTV need to stay on through the night, a 12.8V 100Ah battery gives about 14 hours for their 70 W. Many offices split loads this way: computers on a UPS for the working day, network and cameras on a separate small battery.</p>

<h2>Backup needs by use</h2>
{table(['Use','What matters most','Good starting point'],[
['Home Wi-Fi during cuts','very low load, long hours','12.8V lithium battery'],
['Work-from-home PC','steady 100–250 W for a few hours','12.8V 100Ah or 25.6V 100Ah'],
['Shop billing counter','PC, printer and router through long cuts','25.6V 100Ah or 150Ah'],
['CCTV that must never go off','24-hour recording','12.8V or 25.6V, sized for the longest cut'],
['Small office with several PCs','higher load, business hours','25.6V 150Ah to 300Ah'],
])}

<h2>Safety points for UPS batteries</h2>
<p>A lithium battery stores a lot of energy in a small box, so install it with care.</p>
<ul>
<li>Place it on a firm shelf or floor, not on top of the UPS where heat builds up.</li>
<li>Keep it away from water, direct sun and cooking areas.</li>
<li>Never short the terminals with a spanner or loose wire.</li>
<li>Turn off the UPS before connecting or disconnecting the battery.</li>
</ul>
'''
X['scooty-lithium-battery-kitne-ki-aati-hai'] = f'''
<h2>उदाहरण: 48V और 60V में से कौन सी लें?</h2>
<p>मान लीजिए आपकी स्कूटी 48V की है और आप रोज़ लगभग 30 किलोमीटर चलाते हैं। ऐसे में 48V की ही लिथियम बैटरी लें, जिसकी रेंज 40 किलोमीटर से ज़्यादा हो। इससे बैटरी रोज़ पूरी खाली नहीं होगी और ज़्यादा साल चलेगी।</p>
<p>अगर आपकी स्कूटी 60V की है, तो 48V की बैटरी लगाने की गलती न करें। स्कूटी चलेगी नहीं या बहुत कमज़ोर चलेगी। वोल्टेज हमेशा कंट्रोलर के हिसाब से ही चुनें। वोल्टेज बदलना हो तो कंट्रोलर भी बदलना पड़ता है, यह काम सिर्फ़ जानकार मैकेनिक से कराएं।</p>

<h2>फुल चार्ज वोल्टेज से बैटरी की पहचान</h2>
<p>बैटरी का लेबल मिट गया हो तो फुल चार्ज वोल्टेज से भी पता चल सकता है कि बैटरी किस वोल्टेज की है। Litpax स्कूटर बैटरी के आंकड़े:</p>
{table(['बैटरी','फुल चार्ज','कट-ऑफ (BMS सेटिंग के अनुसार)'],[
['48V (13S)','54.6V','लगभग 36V – 39V'],
['60V (16S)','67.2V','लगभग 44.8V – 48V'],
['74V (20S)','84.0V','लगभग 56V – 60V'],
])}
<p>चार्जर भी इसी वोल्टेज का होना चाहिए। 48V बैटरी पर 60V का चार्जर लगाना खतरनाक है। पूरी जानकारी के लिए पढ़ें <a href="/blog/48v-lithium-battery-voltage-chart">48V लिथियम बैटरी वोल्टेज चार्ट</a>।</p>

<h2>सस्ती बैटरी खरीदने से पहले सावधान</h2>
<p>बाज़ार में कुछ बैटरियां बहुत कम दाम में मिलती हैं। इनमें अक्सर पुराने या निकाले हुए सेल, कमज़ोर BMS या बिना बिल की बिक्री होती है। ऐसी बैटरी कुछ महीने में रेंज खो देती है और वारंटी का दावा भी मुश्किल होता है।</p>
<ul>
<li>पक्का बिल और वारंटी कार्ड ज़रूर लें।</li>
<li>बैटरी पर सीरियल नंबर का लेबल देखें और उसकी फोटो रखें।</li>
<li>पूछें कि खराबी आने पर कहां फोन करना है।</li>
<li>बैटरी के साथ मैच किया हुआ चार्जर लें।</li>
</ul>
'''
X['e-rickshaw-battery-warranty-what-is-covered'] = f'''
<h2>Signs to report early</h2>
<p>A problem reported early is easier to check and fix. Call service if you notice any of these, even if the battery still works:</p>
{table(['Sign','What it can mean'],[
['Range drops suddenly by a large amount','a weak cell group, BMS issue or controller fault'],
['Battery cuts out on climbs with charge still showing','BMS protection under high current'],
['Charging stops early or takes much longer','charger fault or BMS protection'],
['Battery case is very hot after normal driving','too much current, poor airflow or a fault'],
['Swelling, smell, smoke or noise','stop using it and call service at once'],
])}
<p>Write down the date, the symptoms and, on compatible packs, the readings from the Litpax Connect app. This makes the phone check faster.</p>

<h2>Warranty for fleets and dealers</h2>
<p>Fleet owners running many e-rickshaws should keep a simple register: vehicle number, battery serial number, purchase date and dealer. When one battery has a problem, the claim takes minutes instead of hours.</p>
<p>Dealers should explain the charger and care rules to every buyer at the time of sale and hand over the warranty card. Most warranty disputes start with a driver who was never told which charger to use. Dealers interested in selling Litpax batteries can <a href="/dealers">apply here</a>.</p>

<h2>Warranty is not the same as battery life</h2>
<p>A 36-month warranty does not mean the battery stops at 36 months. It is the period in which the maker promises to fix defects. A LiFePO₄ pack rated for more than 4,000 cycles at 80% depth of discharge can keep working well after the warranty ends, if it is charged and used correctly. Read more in <a href="/blog/e-rickshaw-lithium-battery-life">e-rickshaw battery life</a>.</p>
'''
X['portable-power-station-price-india'] = f'''
<h2>Portable power station vs other options</h2>
{table(['Option','Strengths','Limits'],[
['Portable power station','no installation, carry anywhere, silent, solar charging on many models','limited output for heavy loads'],
['Home inverter + lithium battery','runs more of the house for longer, automatic changeover','fixed installation, wiring needed'],
['Petrol or diesel generator','runs heavy loads','noise, fumes, fuel cost, maintenance'],
['Small power bank','cheap, pocket-sized','phones and small USB devices only'],
])}
<p>Many families use both: a home inverter for the whole house and a portable unit for the shop, farm, travel or a room the inverter does not reach.</p>

<h2>Charging from solar</h2>
<p>A portable unit with a solar input can refill from panels during the day, which makes it useful on farms, at stalls and during long outages. The Litpax Portable Inverter 1000W charges from both solar and a wall socket.</p>
<ul>
<li>Sunny hours, panel size and panel angle decide how fast it refills.</li>
<li>Dust on the panel lowers output; wipe it clean often.</li>
<li>Ask us what panel setup suits the unit before buying panels separately.</li>
</ul>

<h2>Who buys which size</h2>
<ul>
<li><strong>Students and remote workers:</strong> a ~300 Wh unit keeps a laptop and router going through a work day's cuts.</li>
<li><strong>Homes with short daily cuts:</strong> a ~2 kWh unit covers fans, lights and Wi-Fi without wiring.</li>
<li><strong>Shops and stalls:</strong> lights, a fan, a billing device and phone charging.</li>
<li><strong>Farms and remote sites:</strong> lights, a small pump controller or tools, charged by solar.</li>
</ul>
'''
for k, v in X.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)

Z = {
'scooty-lithium-battery-kitne-ki-aati-hai': '''
<h2>बैटरी बदलने का सही समय कब है?</h2>
<p>हर बैटरी धीरे-धीरे अपनी क्षमता खोती है। जब ये संकेत दिखें, तो नई बैटरी का बजट बनाना शुरू करें:</p>
<ul>
<li>रेंज पहले की तुलना में 60–70% से भी कम रह गई है।</li>
<li>चार्ज दिखने के बावजूद चढ़ाई पर स्कूटी बंद हो जाती है।</li>
<li>चार्जिंग में पहले से बहुत ज़्यादा समय लगता है या चार्जिंग बीच में रुक जाती है।</li>
<li>बैटरी फूल गई है, बहुत गर्म होती है या उससे गंध आती है। ऐसे में तुरंत इस्तेमाल बंद करें और <a href="/service">सर्विस टीम</a> को कॉल करें।</li>
</ul>
<p>कई बार पूरी बैटरी खराब नहीं होती, सिर्फ़ एक सेल ग्रुप या BMS में दिक्कत होती है। जांच के बाद ही तय करें कि रिपेयर सही है या नई बैटरी। पूरी जानकारी: <a href="/blog/electric-scooter-battery-replacement-cost">स्कूटर बैटरी बदलने का खर्च</a>।</p>
''',
'e-rickshaw-battery-warranty-what-is-covered': '''
<h2>Questions to ask the dealer at purchase</h2>
<ul>
<li>Is the warranty repair, replacement or pro-rata, and does that change over time?</li>
<li>Who do I call first: the dealer or the factory helpline?</li>
<li>Which charger is approved, and is it included?</li>
<li>Is fitting included, and will the pack be secured in the box?</li>
</ul>
<p>Clear answers at the counter save arguments later, and a good dealer will be happy to give them.</p>
''',
'portable-power-station-price-india': '''
<h2>Care tips that protect your money</h2>
<ul>
<li>Recharge after each use rather than storing it empty.</li>
<li>If you will not use it for a while, store it partly charged and top it up every few weeks.</li>
<li>Keep it out of direct sun and rain; use it on a dry, flat surface.</li>
<li>Do not block the cooling vents while it runs.</li>
<li>Stay within the rated output; switch off heavy loads if the unit warns of overload.</li>
</ul>
<p>Looked after this way, a lithium portable unit gives many years of quiet, dependable backup.</p>
''',
}
for k, v in Z.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)
