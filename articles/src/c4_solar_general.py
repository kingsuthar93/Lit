from cluster_common import *

A = []

# ───────────── SOLAR ─────────────
A.append(art(
'lithium battery for 5kw solar system', 'lithium-battery-for-5kw-solar-system',
'Lithium battery for a 5 kW solar system: size, voltage and backup',
'Lithium Battery for 5kW Solar System: Sizing | Litpax',
'How big a lithium battery does a 5 kW solar system need? Voltage, kWh for night use, backup hours, and how to size a 51.2V LiFePO4 battery for your home.',
'A 5 kW solar system usually pairs with a 48V hybrid inverter and a 51.2V lithium battery. Here is how much battery you need.',
f'''
<p>A 5 kW rooftop solar system produces roughly 18–22 kWh on a good sunny day in much of India. The battery stores part of that for the evening and night, or for power cuts.</p>
<h2>Voltage</h2>
<p>Most 5 kW hybrid and off-grid inverters run on 48V. The matching lithium battery is a <a href="/products/inverter-battery-51-2v">51.2V LiFePO₄</a> (16 cells), which works with popular 48V hybrid inverters.</p>
<h2>How many kWh you need</h2>
{table(['Goal','Typical night load','Battery to consider'],[
['Backup for lights, fans, fridge, TV, Wi-Fi','2 – 4 kWh','51.2V 100Ah (5.1 kWh)'],
['Most of the evening and night, no AC','4 – 7 kWh','51.2V 150Ah (7.7 kWh)'],
['Night use including an inverter AC for some hours','8 – 12 kWh','51.2V 200Ah (10.2 kWh) or more'],
['Off-grid home','depends on full day use','51.2V 300Ah (15.4 kWh) or several batteries'],
])}
<h2>Simple sizing method</h2>
<ol>
<li>List appliances you want after sunset and their hours.</li>
<li>Add up watt-hours (W × hours).</li>
<li>Divide by 0.8 for usable depth and inverter losses.</li>
<li>Choose the 51.2V battery with at least that many Wh.</li>
</ol>
<p>Backup hours for each size are in the <a href="/blog/51-2v-100ah-lithium-battery-backup-time">51.2V backup time table</a>.</p>
<h2>Why LiFePO₄ for solar</h2>
<ul><li>Daily cycling: rated for thousands of cycles.</li><li>Uses most of its capacity every night.</li><li>No water top-ups or fumes.</li><li>Low self-discharge (about 1% per month on Litpax batteries).</li></ul>
{faq(('How many batteries for a 5kW solar system?','Usually one 51.2V lithium battery of 100–200Ah, depending on your night-time use.'),
('Can a 5kW solar battery run an AC at night?','Yes, for some hours, with a 51.2V 200Ah or larger battery and a suitable inverter.'),
('What voltage battery for a 5kW solar inverter?','Most 5 kW hybrid inverters use 48V, so a 51.2V LiFePO₄ battery.'))}
{CTA['inv']}
''', cover='inv51', category='Buying guides', also=['which lithium battery is best for 5kw solar system','lithium battery for solar','lithium battery for solar inverter','lithium battery for hybrid solar system','solar battery for home','lithium battery for solar panel']))

A.append(art(
'solar battery 200ah price', 'solar-battery-200ah-price-lithium-vs-tubular',
'Solar battery 200Ah price: lithium vs tubular and real cost per year',
'Solar Battery 200Ah Price: Lithium vs Tubular | Litpax',
'200Ah solar battery price in India for tubular and lithium, usable kWh, how long each lasts with daily solar cycling, and the cost per year that really matters.',
'A 200Ah tubular solar battery looks cheap next to lithium. Here is the full comparison including usable energy and life.',
f'''
<p>Solar batteries are charged and discharged almost every day, which is very different from an inverter battery that waits for power cuts. That changes which battery is cheaper in the long run.</p>
<h2>Prices and usable energy</h2>
{table(['Battery','Nominal energy','Usable each day','Typical price (Dec 2026)'],[
['12V 200Ah tubular','2.4 kWh','about 1.2 kWh','₹16,000 – ₹26,000'],
['12.8V 200Ah LiFePO₄','2.56 kWh','about 2.3 kWh','₹35,000 – ₹85,000'],
['25.6V 200Ah LiFePO₄','5.12 kWh','about 4.6 kWh','₹45,000 – ₹62,000 and up'],
])}
{PRICE_NOTE}
<h2>Life with daily solar use</h2>
<ul>
<li><strong>Tubular:</strong> deep daily cycling wears it out in a few years.</li>
<li><strong>LiFePO₄:</strong> rated for thousands of cycles (Litpax 12.8V: 3,000), so many years of daily use.</li>
</ul>
<h2>Cost per usable kWh over its life</h2>
<p>Divide the price by (usable kWh per day × number of days it lasts). Because lithium gives about twice the usable energy each day and lasts much longer, its cost per kWh delivered is usually lower, even though the purchase price is higher.</p>
<h2>Other differences</h2>
<ul><li>Lithium charges faster, so it fills up even on short sunny spells.</li><li>No distilled water or acid fumes.</li><li>Much lighter: easier on rooftops and walls.</li></ul>
<p>For bigger systems, see <a href="/blog/lithium-battery-for-5kw-solar-system">batteries for a 5kW solar system</a>.</p>
{faq(('What is the price of a 200Ah solar battery?','A 12V 200Ah tubular is about ₹16,000–₹26,000; a 12.8V 200Ah lithium about ₹35,000–₹85,000 (December 2026).'),
('Which is better for solar, lithium or tubular?','For daily solar cycling, lithium usually gives the lower cost per kWh over its life.'),
('How much energy does a 200Ah solar battery give per day?','A 12V tubular gives about 1.2 kWh usable; a 12.8V LiFePO₄ about 2.3 kWh.'))}
{CTA['inv']}
''', cover='inv12', category='Comparisons', also=['solar battery 200ah price','solar battery 150ah price','solar battery 100ah price','solar battery price','solar battery 200ah','lifepo4 solar battery','lithium ion solar batteries for sale']))

A.append(art(
'off grid solar system with lithium battery', 'off-grid-solar-system-lithium-battery',
'Off-grid solar with a lithium battery: how to size it for homes and farms',
'Off-Grid Solar Lithium Battery: Sizing Guide | Litpax',
'Planning off-grid solar with a lithium battery? Work out daily kWh, days of autonomy and battery size for homes, farms and remote sites, with examples.',
'Off-grid solar depends entirely on the battery after sunset. Here is how to size a LiFePO₄ battery for homes, farms and remote sites.',
f'''
<p>An off-grid system has no grid to fall back on, so the battery must cover every night and cloudy spells. LiFePO₄ suits this because it handles daily deep cycling.</p>
<h2>Step-by-step sizing</h2>
<ol>
<li><strong>Daily energy:</strong> add W × hours for everything you run in 24 hours.</li>
<li><strong>Night share:</strong> estimate how much of that is used after sunset.</li>
<li><strong>Autonomy:</strong> decide how many cloudy days to cover (often 1–2).</li>
<li><strong>Battery Wh</strong> ≈ night use × days of autonomy ÷ 0.8.</li>
</ol>
<h2>Examples</h2>
{table(['Site','Night use','Autonomy','Battery'],[
['Small farm hut: lights, fan, phone, small pump in day','about 1 kWh','2 days','12.8V 200Ah or 25.6V 100Ah'],
['Rural home: lights, fans, TV, fridge','about 3 kWh','1.5 days','51.2V 150Ah'],
['Remote shop or clinic','about 4 kWh','2 days','51.2V 200Ah'],
])}
<h2>Panels and charge controller</h2>
<p>The panels must refill the battery and power daytime loads. A good rule is panel kW ≈ daily kWh ÷ 4 to 5 sun-hours. Use a charge controller or inverter set for LiFePO₄. See <a href="/blog/charging-lithium-battery-from-solar-panel">charging lithium from solar panels</a>.</p>
<h2>Choosing the battery</h2>
<ul>
<li>12V for very small systems, 24V for medium, 48V for whole homes.</li>
<li>Litpax <a href="/products/inverter-battery-25-6v">25.6V</a> and <a href="/products/inverter-battery-51-2v">51.2V</a> batteries come in 100–300Ah.</li>
</ul>
<p>For portable off-grid use, the <a href="/products/portable-inverter-1000w">Portable Inverter 1000W</a> charges from solar too.</p>
{faq(('What size lithium battery do I need for off-grid?','Night-time energy × days of autonomy ÷ 0.8, then choose the nearest battery size at your system voltage.'),
('Is lithium good for off-grid solar?','Yes. LiFePO₄ handles daily deep cycling and lasts far longer than lead-acid in off-grid use.'),
('Can I add more batteries later?','Often, if the battery and inverter support parallel connection. Ask before buying.'))}
{CTA['inv']}
''', cover='inv51', also=['lithium battery for off grid solar','lithium battery for off grid','off grid solar system with lithium battery','lifepo4 battery for solar home system']))

A.append(art(
'lithium battery solar charger', 'charging-lithium-battery-from-solar-panel',
'Charging a lithium battery from solar panels: controller and settings',
'Charging Lithium Battery from Solar Panel | Litpax',
'How to charge a LiFePO4 battery from solar panels: PWM vs MPPT controllers, lithium settings, panel size for 12V, 24V and 48V batteries and common mistakes.',
'Solar can charge a lithium battery well if the controller and settings are right. Here is what to set and how big the panels should be.',
f'''
<p>A solar panel cannot be connected straight to a battery. It needs a <strong>charge controller</strong> (or a hybrid inverter with one built in) set for lithium.</p>
<h2>PWM or MPPT?</h2>
{table(['','PWM','MPPT'],[
['Cost','lower','higher'],['Efficiency','lower; panel voltage must be close to battery','higher, especially in heat and with higher-voltage panels'],['Best for','very small 12V systems','most home systems'],
])}
<h2>Lithium settings</h2>
{table(['Battery','Absorption','Float','Equalise'],[
['12.8V LiFePO₄','14.2 – 14.6V','13.4 – 13.6V','off'],
['25.6V LiFePO₄','28.4 – 29.2V','26.8 – 27.2V','off'],
['51.2V LiFePO₄','56.8 – 57.6V','53.6 – 54.4V','off'],
])}
<p>Choose the controller's "LiFePO₄" or "User" profile. Temperature compensation, used for lead-acid, should be off unless the battery maker says otherwise.</p>
<h2>Panel size</h2>
<p>Rough guide: panel watts ≈ battery Wh ÷ 4 to fill it in a sunny day from about empty. A 12.8V 100Ah battery (1,280 Wh) pairs with around 300–400 W of panels; a 51.2V 100Ah (5.1 kWh) with about 1.3–1.6 kW.</p>
<h2>Common mistakes</h2>
<ul><li>Leaving a lead-acid profile on.</li><li>Undersized cables from controller to battery.</li><li>No fuse between controller and battery.</li><li>Panels shaded part of the day.</li></ul>
{faq(('Can I charge a lithium battery with a solar panel?','Yes, through a charge controller or hybrid inverter set for LiFePO₄.'),
('Is MPPT necessary for lithium?','Not strictly, but MPPT is more efficient and suits most home systems.'),
('How many panels for a 100Ah lithium battery?','About 300–400 W of panels for a 12.8V 100Ah battery.'))}
{CTA['inv']}
''', cover='inv', also=['lithium battery for solar panel','48v lithium battery solar charger','lifepo4 battery charger','solar battery charger controller','solar battery charger','lithium battery solar charger']))

A.append(art(
'solar battery kwh', 'how-many-kwh-battery-for-home-solar',
'How many kWh of battery does your home need? A simple calculator',
'How Many kWh Battery Does My Home Need? | Litpax',
'Work out how many kWh of lithium battery your home needs for power cuts or solar. A simple appliance-by-appliance method with examples and battery sizes.',
'A plain-language way to work out battery kWh for power cuts or solar, with appliance wattages and worked examples.',
f'''
<p>Battery size in <strong>kWh</strong> is the clearest way to compare options. 1 kWh = 1,000 Wh = running a 100 W load for 10 hours.</p>
<h2>Typical appliance power</h2>
{table(['Appliance','Typical watts'],[['LED bulb','9 – 12 W'],['Ceiling fan','50 – 75 W (BLDC about 30 W)'],['LED TV 32–43"','60 – 100 W'],['Wi-Fi router','10 – 20 W'],['Refrigerator (average)','100 – 200 W'],['Laptop','45 – 90 W'],['Inverter AC 1.5 ton (average)','1,000 – 1,500 W'],['Water pump 0.5 HP','about 375 W']])}
<h2>The method</h2>
<ol><li>Write each appliance's watts × hours you want it during a cut or at night.</li><li>Add them: that is Wh per day or per cut.</li><li>Divide by 0.8 for usable depth and inverter losses.</li><li>Pick the battery with at least that many Wh.</li></ol>
<h2>Worked examples</h2>
{table(['Home','Daily backup need','Battery kWh','Example battery'],[
['3 fans + 4 lights + Wi-Fi, 4 h','about 1.0 kWh','1.25 kWh','12.8V 100Ah (1.28 kWh)'],
['Add TV + fridge, 4 h','about 1.8 kWh','2.25 kWh','25.6V 100Ah (2.56 kWh)'],
['Solar home, evening + night without AC','about 4 kWh','5 kWh','51.2V 100Ah (5.12 kWh)'],
['Solar home with AC 4 h','about 9 kWh','11 kWh','51.2V 200Ah + more'],
])}
<h2>Converting Ah to kWh</h2>
<p>kWh = volts × Ah ÷ 1000. A 25.6V 150Ah battery = 3.84 kWh. Always compare in kWh, not Ah.</p>
{faq(('How many kWh battery do I need for my house?','Add watts × hours for what you want to run, divide by 0.8, and convert to kWh.'),
('Is a 5 kWh battery enough for a home?','For lights, fans, TV, Wi-Fi and a fridge through an evening and night, often yes, without AC.'),
('How do I convert Ah to kWh?','Multiply volts by Ah and divide by 1000.'))}
{CTA['inv']}
''', cover='inv51', also=['e rickshaw battery capacity in kwh','25 kwh battery price in india','5kwh lithium battery','lithium battery wh calculator','1280 wh lithium battery backup time']))

A.append(art(
'सोलर के लिए लिथियम बैटरी', 'solar-ke-liye-lithium-battery-hindi',
'सोलर के लिए लिथियम बैटरी: कौन सी, कितनी बड़ी और कितने की',
'सोलर के लिए लिथियम बैटरी: साइज और कीमत | Litpax',
'घर के सोलर सिस्टम के लिए लिथियम बैटरी कैसे चुनें: 12.8V, 25.6V या 51.2V, कितने kWh चाहिए, आम दाम और ट्यूबलर बैटरी से तुलना।',
'घर के सोलर सिस्टम के लिए सही लिथियम बैटरी चुनने की आसान जानकारी।',
f'''
<p>सोलर बैटरी रोज़ चार्ज और डिस्चार्ज होती है। इसलिए ऐसी बैटरी चाहिए जो हज़ारों साइकिल चले। <strong>LiFePO₄ लिथियम बैटरी</strong> इसके लिए सबसे अच्छी मानी जाती है।</p>
<h2>कौन सा वोल्टेज</h2>
{table(['सोलर सिस्टम','बैटरी'],[['छोटा सिस्टम (12V)','12.8V लिथियम'],['मीडियम (24V)','25.6V लिथियम'],['घर का पूरा सिस्टम, 3–5 kW (48V)','51.2V लिथियम']])}
<h2>कितनी बड़ी बैटरी</h2>
<p>रात में जो चलाना है उसके वॉट × घंटे जोड़ें, 0.8 से भाग दें। उदाहरण: 3 पंखे, 6 लाइट, टीवी, फ्रिज रात में ≈ 3 kWh → 3 ÷ 0.8 ≈ 3.75 kWh → 51.2V 100Ah (5.12 kWh) बैटरी।</p>
<h2>आम दाम (दिसंबर 2026)</h2>
{table(['बैटरी','ऊर्जा','आम दाम'],[['12.8V 100Ah','1.28 kWh','₹15,000 – ₹28,000'],['25.6V 200Ah','5.12 kWh','₹45,000 – ₹62,000 और ऊपर'],['51.2V 100Ah','5.12 kWh','₹40,000 – ₹1,10,000']])}
<p><em>ये बाज़ार के आम दाम हैं, Litpax का रेट नहीं। <a href="/contact">दाम पूछें</a>।</em></p>
<h2>ट्यूबलर से बेहतर क्यों</h2>
<ul><li>रोज़ लगभग दोगुनी इस्तेमाल लायक ऊर्जा</li><li>कई गुना ज़्यादा साइकिल</li><li>पानी डालना नहीं पड़ता</li><li>जल्दी चार्ज होती है</li></ul>
{faq(('सोलर के लिए कौन सी बैटरी सबसे अच्छी है?','रोज़ इस्तेमाल के लिए LiFePO₄ लिथियम बैटरी, आपके इन्वर्टर के वोल्टेज की।'),
('5 kW सोलर के लिए कितनी बैटरी चाहिए?','आमतौर पर एक 51.2V 100–200Ah लिथियम बैटरी, रात के इस्तेमाल के हिसाब से।'),
('क्या सोलर बैटरी में पानी डालना पड़ता है?','लिथियम में नहीं; ट्यूबलर में पड़ता है।'))}
<p>Litpax की <a href="/catalogue#cat-inv">सोलर और इन्वर्टर बैटरी</a> देखें।</p>
''', cover='inv51', category='हिंदी गाइड', language='hi', also=['lifepo4 solar battery','solar battery','लिथियम बैटरी इन्वर्टर प्राइस']))

# ───────────── GENERAL & TECHNICAL ─────────────
A.append(art(
'lithium battery price', 'lithium-battery-price-in-india',
'Lithium battery price in India (December 2026): every common type in one table',
'Lithium Battery Price in India 2026: All Types | Litpax',
'Lithium battery price in India by type: inverter, solar, e-rickshaw, electric scooter and portable power. Typical ranges, price per kWh and what changes the cost.',
'Typical market prices for every common lithium battery in India, from 12.8V inverter batteries to e-rickshaw and scooter packs.',
f'''
<p>"Lithium battery price" depends completely on the type and size. The fairest way to compare is <strong>price per kWh</strong> of stored energy (kWh = volts × Ah ÷ 1000).</p>
<h2>Typical prices by type</h2>
{table(['Battery','Energy','Typical price range (Dec 2026)'],[
['12.8V 100Ah inverter (LiFePO₄)','1.28 kWh','₹15,000 – ₹28,000'],
['12.8V 150Ah inverter','1.92 kWh','₹25,000 – ₹45,000'],
['12.8V 200Ah inverter','2.56 kWh','₹35,000 – ₹85,000'],
['25.6V 100Ah inverter','2.56 kWh','₹28,000 – ₹55,000'],
['25.6V 200Ah inverter','5.12 kWh','₹45,000 – ₹62,000 and up'],
['51.2V 100Ah solar','5.12 kWh','₹40,000 – ₹1,10,000'],
['51.2V 105Ah e-rickshaw','5.37 kWh','₹50,000 – ₹70,000'],
['51.2V 150Ah e-rickshaw','7.68 kWh','₹65,000 – ₹1,00,000'],
['48V 24–30Ah scooter','1.2 – 1.4 kWh','₹18,000 – ₹27,000'],
['60V 30Ah scooter','1.8 kWh','₹15,000 – ₹35,000'],
['72V 40–45Ah scooter','about 3 kWh','₹55,000 – ₹60,000'],
])}
{PRICE_NOTE}
<h2>What makes one battery cost more</h2>
<ul><li>New, graded cells versus mixed or reused cells.</li><li>Chemistry: LiFePO₄ or NMC.</li><li>BMS features: smart monitoring, current rating, balancing.</li><li>Case: IP rating, metal or plastic, display.</li><li>Warranty length and service network.</li><li>Charger included or not.</li></ul>
<h2>Price vs cost</h2>
<p>A cheaper battery that lasts half as long costs more per year. Compare cycle life and warranty along with price.</p>
<h2>Detailed guides</h2>
<ul>
<li><a href="/blog/e-rickshaw-battery-price-105ah-150ah-200ah">E-rickshaw battery price by Ah</a></li>
<li><a href="/blog/electric-scooter-lithium-battery-price-india">Electric scooter battery price</a></li>
<li><a href="/blog/lithium-battery-200ah-price-india">200Ah lithium battery price</a></li>
<li><a href="/blog/12v-100ah-lithium-battery-price-guide">12V 100Ah lithium battery price</a></li>
</ul>
{faq(('What is the price of a lithium battery in India?','It ranges from about ₹15,000 for a 12.8V 100Ah inverter battery to over ₹1,00,000 for large solar or e-rickshaw batteries (December 2026).'),
('Why are lithium batteries expensive?','They use more costly cells and electronics, but last many more cycles than lead-acid, so cost per year is often lower.'),
('How do I compare two lithium batteries?','Compare price per kWh, cycle life, BMS features and warranty.'))}
{CTA['gen']}
''', cover='3w', category='Buying guides', also=['lithium battery price','lithium battery price in india','lithium ion battery price','lithium battery rate','lithium battery price in india 2026','lifepo4 battery price','lifepo4 battery price in india','lithium battery price list']))

A.append(art(
'lithium ion vs lifepo4', 'lithium-ion-vs-lifepo4-which-is-better',
'Lithium-ion vs LiFePO₄ (lithium ferro phosphate): which is better?',
'Lithium-ion vs LiFePO4: Which Is Better? | Litpax',
'Lithium-ion (NMC) vs LiFePO4 (lithium ferro phosphate): differences in safety, life, weight, cost and voltage, and which one suits inverters, e-rickshaws and scooters.',
'"Lithium-ion" and "LiFePO₄" are both lithium batteries with different strengths. Here is which suits which job.',
f'''
<p>All these batteries are lithium-ion. In everyday Indian usage, "lithium-ion" usually means <strong>NMC</strong> chemistry, while <strong>LiFePO₄</strong> (LFP, lithium ferro phosphate) is a separate type.</p>
<h2>The differences</h2>
{table(['','NMC lithium-ion','LiFePO₄ (LFP)'],[
['Cell voltage','3.6 – 3.7V','3.2V'],
['Energy per kg','higher','lower'],
['Cycle life','hundreds to about 1,200 in many packs','thousands (Litpax e-rickshaw: over 4,000 at 80% DOD)'],
['Heat tolerance','good with a proper BMS','very good'],
['Cost per cycle','higher','lower'],
['Typical use','phones, laptops, scooters','inverters, solar, e-rickshaws, buses'],
])}
<h2>Which is better for what</h2>
<ul>
<li><strong>Home inverter and solar:</strong> LiFePO₄. Weight matters little; long life and stability matter a lot. Litpax <a href="/catalogue#cat-inv">inverter batteries</a> are LiFePO₄.</li>
<li><strong>E-rickshaw:</strong> LiFePO₄ for daily commercial cycling. See <a href="/products/3-wheeler">Litpax e-rickshaw batteries</a>.</li>
<li><strong>Electric scooter:</strong> usually NMC, because space and weight are tight. Litpax <a href="/products/e-mobility">scooter packs</a> are NMC 18650.</li>
<li><strong>Medical and portable devices:</strong> depends on size and weight needs.</li>
</ul>
<h2>Safety</h2>
<p>Both are safe in a well-built pack with a BMS and correct charger. LiFePO₄ is more forgiving of heat and abuse, which is why it is preferred for home and commercial use.</p>
{faq(('Which is better, lithium-ion or LiFePO4?','LiFePO₄ is better for inverters, solar and e-rickshaws; NMC lithium-ion is better where light weight and small size matter, like scooters.'),
('Is LiFePO4 a lithium-ion battery?','Yes, technically. It is a lithium-ion battery that uses iron phosphate in the cathode.'),
('Does LiFePO4 last longer?','Generally yes; it is rated for many more cycles than typical NMC packs.'))}
{CTA['gen']}
''', cover='inv', category='Comparisons', also=['lithium ion battery vs lithium ferro phosphate which is better','lifepo4 battery vs lithium ion battery which is better','lifepo4 battery vs lithium ion battery','lithium ion battery vs lithium phosphate battery','lithium battery vs lithium ion battery','lithium iron battery','lithium phosphate battery','lfp battery']))

A.append(art(
'lithium battery types', 'types-of-lithium-batteries',
'Types of lithium batteries: chemistries, cell shapes and where each is used',
'Types of Lithium Batteries Explained | Litpax',
'Types of lithium batteries in simple words: LiFePO4, NMC, LCO, LTO and lithium polymer, cylindrical, prismatic and pouch cells, and where each type is used.',
'Lithium batteries differ by chemistry and by cell shape. Here is a simple map of the types you will see in India.',
f'''
<p>"Lithium battery" covers many types. They differ in two ways: the <strong>chemistry</strong> inside, and the <strong>shape</strong> of the cells.</p>
<h2>By chemistry</h2>
{table(['Type','Cell voltage','Known for','Common uses'],[
['LiFePO₄ (LFP)','3.2V','long life, stability','inverters, solar, e-rickshaws'],
['NMC','3.6 – 3.7V','high energy per kg','scooters, EVs, power tools'],
['LCO','3.7V','compact','phones, small electronics'],
['LTO','2.4V','very fast charging, very long life, low energy','special uses'],
['Lithium polymer (Li-Po)','3.7V','thin, flexible shapes','phones, drones, gadgets'],
])}
<h2>By cell shape</h2>
<ul>
<li><strong>Cylindrical</strong> (18650, 21700, 32140): small round cells joined in large numbers. Litpax scooter packs use 18650 cells. See <a href="/blog/lithium-battery-cells-18650-32140-prismatic">cell types</a>.</li>
<li><strong>Prismatic:</strong> large rectangular cells, fewer per pack. Litpax 25.6V inverter batteries use LiFePO₄ prismatic cells.</li>
<li><strong>Pouch:</strong> flat, light cells in a soft case.</li>
</ul>
<h2>Which type for which job</h2>
<ul><li>Home and solar backup: LiFePO₄, usually prismatic.</li><li>Electric scooter: NMC cylindrical.</li><li>E-rickshaw: LiFePO₄ prismatic.</li><li>Medical and portable: depends on size; Litpax makes 3.2V to 14.8V packs on request.</li></ul>
{faq(('How many types of lithium batteries are there?','The main chemistries are LiFePO₄, NMC, LCO, LTO and lithium polymer, built in cylindrical, prismatic or pouch cells.'),
('Which lithium battery type is safest?','LiFePO₄ is generally considered the most thermally stable common chemistry.'),
('Which lithium battery is used in inverters?','Mostly LiFePO₄.'))}
{CTA['gen']}
''', cover='inv', also=['lithium battery types','lithium battery kitne prakar ki hoti hai','लिथियम बैटरी कितने प्रकार की होती है','lipo battery','lithium ion','li ion battery','lithium-ion battery','lithium ion battery']))

A.append(art(
'what is bms in lithium battery', 'what-is-bms-in-lithium-battery',
'What is a BMS in a lithium battery and why it matters',
'What Is BMS in a Lithium Battery? Simple Guide | Litpax',
'What a battery management system (BMS) does in a lithium battery: protection, cell balancing, monitoring and smart BMS features, explained simply with examples.',
'Every safe lithium battery has a BMS. Here is what it does, what a smart BMS adds, and why a cheap BMS causes problems.',
f'''
<p>A <strong>BMS (battery management system)</strong> is the electronic circuit inside a lithium battery that watches every cell and protects the battery. Without it, lithium cells can be damaged by over-charging, deep discharge or heat.</p>
<h2>What a BMS does</h2>
{table(['Job','What it means for you'],[
['Over-charge protection','stops charging when cells are full'],
['Over-discharge protection','cuts power before cells are drained too far'],
['Over-current and short-circuit protection','cuts power if too much current flows'],
['Temperature protection','stops charging or discharging if too hot or cold'],
['Cell balancing','keeps all cells at the same level so the pack lasts'],
['Monitoring (smart BMS)','shows charge %, voltage, temperature and alarms'],
])}
<h2>Smart BMS</h2>
<p>A smart BMS can talk to an app or an inverter. On compatible Litpax packs, the Litpax Connect app shows the battery's state, and our <a href="/service">service team</a> can use the readings to help on the phone. Litpax 60V e-rickshaw batteries have a smart BMS.</p>
<h2>Why a weak BMS causes trouble</h2>
<ul><li>Cuts off too early on climbs or heavy loads.</li><li>Poor balancing leaves some cells weaker, so range falls early.</li><li>Missing temperature protection.</li></ul>
<h2>What to ask before buying</h2>
<ul><li>Continuous and peak current rating.</li><li>Does it balance cells?</li><li>Temperature sensors?</li><li>Display or app?</li></ul>
{faq(('What is BMS in a lithium battery?','The battery management system: electronics that protect and balance the cells and, in smart packs, report the battery’s state.'),
('Can a lithium battery work without BMS?','It should not. Without a BMS, cells can be over-charged or over-discharged, which is unsafe.'),
('What is a smart BMS?','A BMS that also communicates data to an app, display or inverter.'))}
{CTA['gen']}
''', cover='erick60', also=['bms lithium','lifepo4 battery bms','48v lithium battery bms','60v lithium ion bms','bms for lithium battery','lithium battery with bms','12v lithium battery bms']))

A.append(art(
'lithium battery charging', 'how-to-charge-lithium-battery-correctly',
'How to charge a lithium battery correctly (inverter, e-rickshaw, scooter)',
'How to Charge a Lithium Battery Correctly | Litpax',
'How to charge a lithium battery the right way: correct charger, voltages, charging time, partial charging, heat, storage and the mistakes that shorten battery life.',
'Simple charging rules that keep any lithium battery healthy, with the voltages for common packs.',
f'''
<p>Lithium batteries are easy to charge, but they need the right charger and a few good habits.</p>
<h2>Rule 1: use the right charger</h2>
{table(['Battery','Charger full voltage'],[
['12.8V LiFePO₄','14.2 – 14.6V'],['25.6V LiFePO₄','28.4 – 29.2V'],['51.2V LiFePO₄','56.8 – 58.4V'],['48V NMC scooter (13S)','54.6V'],['60V NMC scooter (16S)','67.2V'],['72V-class NMC (20S)','84V'],
])}
<p>Never use a lead-acid charger on a lithium battery.</p>
<h2>Rule 2: partial charging is fine</h2>
<p>Lithium has no "memory". Top up whenever convenient. Charging from 20–30% is healthier than running to empty.</p>
<h2>Rule 3: mind the heat</h2>
<ul><li>Let a hot battery cool before charging.</li><li>Charge in a ventilated, shaded place.</li><li>Do not charge below freezing.</li></ul>
<h2>Rule 4: storage</h2>
<p>For weeks of storage, leave it at about 50–70%, and recharge every few months. Litpax inverter batteries self-discharge only about 1% per month.</p>
<h2>Charging time</h2>
<p>Hours ≈ Ah ÷ charger amps, plus a little for balancing. Details: <a href="/blog/e-rickshaw-lithium-battery-charger-guide">e-rickshaw charger</a>, <a href="/blog/electric-scooter-battery-charging-time-charger">scooter charging time</a>.</p>
<h2>Warning signs</h2>
<p>Stop charging and call <a href="/service">service</a> if the battery gets very hot, swells, smells or makes noise.</p>
{faq(('How should I charge a lithium battery?','With a lithium charger at the right voltage, in a cool ventilated place, topping up before it runs flat.'),
('Should I charge a lithium battery to 100%?','For daily use it is fine; for long storage keep it around 50–70%.'),
('Can I leave a lithium battery on charge?','With a proper charger and BMS it stops when full, but unplugging when full is a good habit.'))}
{CTA['gen']}
''', cover='inv12', also=['lithium battery charging','lithium battery charging voltage','lithium battery voltage for charging','lithium battery charging time','how to charge a 48v lithium battery','lithium battery charging cycle']))

A.append(art(
'lithium battery life cycle', 'lithium-battery-cycle-life-explained',
'Lithium battery cycle life explained: cycles, DOD and real years',
'Lithium Battery Cycle Life & DOD Explained | Litpax',
'What do 3,000 or 4,000 cycles mean? Lithium battery cycle life and depth of discharge explained, with examples for inverters, e-rickshaws and scooters.',
'Cycle ratings decide how long a lithium battery lasts. Here is how to read them and what affects them.',
f'''
<p>Battery makers rate life in <strong>cycles</strong>. One cycle is using and recharging 100% of the capacity, whether in one go or in parts (two 50% uses = one cycle).</p>
<h2>Depth of discharge (DOD)</h2>
<p>DOD is how much of the battery you use before recharging. A rating like "more than 4,000 cycles at 80% DOD" (Litpax e-rickshaw batteries) means the battery can be used to 80% and recharged over 4,000 times before falling to its end-of-life capacity.</p>
<h2>Typical ratings</h2>
{table(['Battery','Rated cycles'],[
['Litpax 51.2V / 60V e-rickshaw (LiFePO₄)','more than 4,000 at 80% DOD'],
['Litpax 12.8V inverter (LiFePO₄)','3,000'],
['Litpax scooter packs (NMC)','800 – 1,200'],
['Typical tubular lead-acid','far fewer when deeply cycled'],
])}
<h2>Cycles to years</h2>
<p>Years ≈ rated cycles ÷ cycles you use per year. A 4,000-cycle e-rickshaw battery charged once a day: about 4,000 ÷ 330 ≈ 12 years of cycling, though calendar ageing and heat mean you should plan on fewer.</p>
<h2>What "end of life" means</h2>
<p>At end of rated life the battery still works but holds less, usually about 70–80% of its original capacity.</p>
<h2>What lowers cycle life</h2>
<ul><li>High heat.</li><li>Regular 100% DOD.</li><li>Charging or discharging faster than rated.</li><li>Wrong charger.</li></ul>
{faq(('What is the cycle life of a lithium battery?','It depends on chemistry: LiFePO₄ is often rated 3,000–4,000+ cycles, NMC packs often 800–1,200.'),
('What does DOD mean?','Depth of discharge: the share of capacity used before recharging.'),
('Does a half charge count as a cycle?','Two half uses add up to one full cycle.'))}
{CTA['gen']}
''', cover='inv', also=['lithium battery cycle','lithium battery life cycle','lifepo4 battery cycle life','lithium battery life cycle meaning','3000 cycles battery','lifepo4 battery dod','100 dod lithium battery','lithium battery dod']))

A.append(art(
'how to check lithium battery health', 'how-to-check-lithium-battery-health',
'How to check a lithium battery\'s health at home',
'How to Check Lithium Battery Health at Home | Litpax',
'Simple ways to check lithium battery health: range or backup test, resting voltage, charging time, BMS app readings and warning signs that need a technician.',
'Five simple checks that tell you whether your lithium battery is healthy, and when to call a technician.',
f'''
<p>You do not need special tools to get a good idea of a lithium battery's health. These checks work for inverter, e-rickshaw and scooter batteries.</p>
<h2>1. Compare range or backup with when it was new</h2>
<p>The best single test. If an e-rickshaw battery that gave 95 km now gives 70 km on the same route, it has about 75% of its capacity left.</p>
<h2>2. Check resting voltage after a full charge</h2>
{table(['Battery','Healthy resting voltage after full charge (approx.)'],[
['12.8V LiFePO₄','about 13.3 – 13.6V'],['51.2V LiFePO₄','about 53.2 – 54.4V'],['48V NMC scooter','about 53.5 – 54.6V'],['60V NMC scooter','about 66 – 67.2V'],
])}
<p>Much lower values may mean a weak cell group or charger fault.</p>
<h2>3. Time the charge</h2>
<p>A pack that "fills" much faster than before, but runs out quickly, has lost capacity.</p>
<h2>4. Read the BMS or app</h2>
<p>Smart packs show cell voltages and temperature. Large differences between cells mean imbalance. Compatible Litpax packs work with the Litpax Connect app.</p>
<h2>5. Look and feel</h2>
<ul><li>Swelling or a bulging case</li><li>Heat during light use</li><li>Corroded or burnt connectors</li><li>Unusual smell</li></ul>
<p>If you see any of these, stop using the battery and call <a href="/service">Litpax service</a>.</p>
{faq(('How do I know if my lithium battery is weak?','Range or backup drops clearly, it cuts out under load, or the resting voltage after full charge is low.'),
('Can I test battery health with a multimeter?','A multimeter gives resting voltage, a useful first check, but a range or backup test is more telling.'),
('Is a swollen lithium battery dangerous?','Yes. Stop using it, keep it away from people and call a technician.'))}
{CTA['svc']}
''', cover='erick', also=['lithium battery kaise check kare','lithium battery tester','48v lithium battery tester','battery performance','lithium battery health']))

A.append(art(
'lithium battery safety features', 'lithium-battery-safety-fire-swelling',
'Lithium battery safety: fire risk, swelling and how to stay safe',
'Lithium Battery Safety: Fire & Swelling Risks | Litpax',
'Are lithium batteries safe? What causes fires and swelling, how LiFePO4 and a good BMS reduce risk, and simple safety rules for homes, e-rickshaws and scooters.',
'Lithium batteries are safe when built and used properly. Here is what causes problems and the simple rules that prevent them.',
f'''
<p>Lithium batteries power phones, cars and homes safely every day. Problems usually come from poor cells, a weak BMS, wrong chargers, damage or heat.</p>
<h2>What causes fires and swelling</h2>
{table(['Cause','How it is prevented'],[
['Over-charging','correct charger + BMS over-charge cut-off'],
['Short circuit','fuses, BMS, proper insulation'],
['Physical damage','strong case, secure mounting'],
['Poor or reused cells','new, graded cells from a known maker'],
['Heat','shade, ventilation, BMS temperature cut-off'],
['Water entry','sealed case (Litpax e-rickshaw packs are IP65)'],
])}
<h2>Why LiFePO₄ is preferred for homes and commercial vehicles</h2>
<p>Lithium iron phosphate is among the most thermally stable common lithium chemistries. That is why Litpax uses it for inverter, solar and e-rickshaw batteries.</p>
<h2>Safety rules</h2>
<ul>
<li>Use only the charger made for your battery.</li>
<li>Charge on a hard surface, away from curtains, fuel and exits.</li>
<li>Do not open, puncture or modify a battery pack.</li>
<li>Do not use a battery that has been crushed, dropped hard or submerged.</li>
<li>Keep batteries out of direct sun and closed hot spaces.</li>
</ul>
<h2>If something goes wrong</h2>
<p>If a battery is swollen, very hot, smoking or smells of burning: disconnect it if safe, keep people away, do not use water on a large battery fire unless trained, call emergency services if there is fire, and call <a href="/service">Litpax service</a>.</p>
{faq(('Are lithium batteries safe at home?','Yes, quality LiFePO₄ batteries with a proper BMS, used with the right charger, are safe for home use.'),
('Why do lithium batteries swell?','Usually from over-charging, damage, heat or ageing cells. A swollen battery should not be used.'),
('Is LiFePO4 safer than other lithium batteries?','It is generally more thermally stable than NMC or LCO.'))}
{CTA['svc']}
''', cover='inv', also=['lithium battery fire','lifepo4 battery explosion','lifepo4 battery dangers','lithium battery safe','lithium battery safety features']))

A.append(art(
'how long can lithium batteries be stored before use', 'lithium-battery-storage-shelf-life',
'Lithium battery storage and shelf life: how to store a battery safely',
'Lithium Battery Shelf Life & Storage Tips | Litpax',
'How long can a lithium battery be stored? Shelf life, self-discharge, the best charge level and temperature for storage, and how to wake a battery after months.',
'Storing a lithium battery for weeks or months? The right charge level and place keep it healthy.',
f'''
<p>Lithium batteries lose charge slowly when stored. Litpax inverter batteries self-discharge about <strong>1% per month</strong>. Stored well, a battery can sit for months and come back ready to use.</p>
<h2>Best way to store</h2>
{table(['Factor','Best practice'],[
['Charge level','about 50 – 70%'],['Temperature','cool and dry, out of direct sun'],['Connections','disconnect from loads and chargers'],['Check','every 3 months; top up to 50–70%'],
])}
<h2>Why not store full or empty?</h2>
<ul><li><strong>Full:</strong> high charge in heat speeds up ageing.</li><li><strong>Empty:</strong> slow self-discharge plus BMS draw can take cells too low, and the BMS may lock out.</li></ul>
<h2>Shelf life</h2>
<p>Even unused, a battery ages with time and temperature. Buy batteries close to when you will use them, and ask the seller how long stock has been stored.</p>
<h2>Bringing a stored battery back</h2>
<ol><li>Check for swelling or damage.</li><li>Connect the correct charger and charge fully.</li><li>If it does not take charge, the BMS may need waking; leave the charger on for some time, then call <a href="/service">service</a> if needed.</li></ol>
<h2>Seasonal vehicles and spare packs</h2>
<p>For an e-rickshaw or scooter parked for weeks, switch it off fully, store the battery at mid-charge and check it monthly.</p>
{faq(('How long can a lithium battery be stored?','Many months, at about 50–70% charge in a cool place, topped up every 3 months.'),
('What is the shelf life of a lithium-ion battery?','It ages slowly even unused; buy fresh stock and store it at mid-charge.'),
('Should I store a lithium battery fully charged?','No. About 50–70% is best for storage.'))}
{CTA['gen']}
''', cover='inv12', also=['lithium battery shelf life','lithium ion battery shelf life','shelf life of lithium ion battery','battery shelf life','how long do batteries last in storage','how to increase shelf life','shelf life on batteries']))

A.append(art(
'lithium battery kitne saal chalti hai', 'lithium-battery-kitne-saal-chalti-hai',
'Lithium battery kitne saal chalti hai? Inverter, e-rickshaw aur scooty',
'Lithium Battery Kitne Saal Chalti Hai? | Litpax',
'Lithium battery kitne saal chalti hai: inverter, e-rickshaw aur scooty battery ki life cycles aur saalon mein, aur life badhane ke aasaan tarike.',
'Inverter, e-rickshaw aur scooty ki lithium battery aam taur par kitne saal chalti hai, aur life kaise badhaayein.',
f'''
<p>Lithium battery ki life <strong>cycles</strong> mein naapi jaati hai. Ek cycle matlab battery ko poora use karke dobara charge karna. Kitne saal chalegi, yeh is par depend karta hai ki aap roz kitna use karte hain.</p>
<h2>Andaazan life</h2>
{table(['Battery','Rated cycles','Aam use mein'],[
['Inverter (Litpax 12.8V LiFePO₄)','3,000','8 – 12 saal (roz power cut)'],
['E-rickshaw (Litpax 51.2V/60V LiFePO₄)','4,000+ (80% DOD par)','kai saal roz chalane par'],
['Scooty (Litpax NMC pack)','800 – 1,200','3 – 6 saal'],
])}
<p>Garmi aur galat charger se life kam hoti hai, isliye in aankdon ko andaaza maaniye.</p>
<h2>Life kaise badhaayein</h2>
<ul>
<li>Sirf lithium charger use karein.</li>
<li>Battery ko 0% tak na chalayein; 20–30% par charge karein.</li>
<li>Dhoop aur band garam jagah se bachayein.</li>
<li>Lambe samay ke liye rakhna ho to 50–70% charge par rakhein.</li>
</ul>
<h2>Lead-acid se tulna</h2>
<p>Lead-acid battery roz gehri discharge par jaldi kharab hoti hai. Lithium kai guna zyada cycles deti hai, isliye saalon ka kharcha kam padta hai.</p>
<h2>Battery kab badlein?</h2>
<p>Jab range ya backup naye se lagbhag 70% reh jaaye, ya battery phoole, zyada garam ho, ya jalne ki smell aaye. Turant <a href="/service">Litpax service</a> ko call karein.</p>
{faq(('Lithium battery kitne saal chalti hai?','Inverter LiFePO₄ battery roz use par lagbhag 8–12 saal, scooty ki NMC battery lagbhag 3–6 saal.'),
('E-rickshaw ki lithium battery kitne saal chalti hai?','4,000+ cycle wali LiFePO₄ battery sahi dekhbhaal ke saath kai saal chalti hai.'),
('Kya lithium battery repair ho sakti hai?','Kabhi-kabhi, agar sirf ek cell group ya BMS kharab ho. Technician se check karwayein.'))}
{CTA['gen']}
''', cover='inv', category='हिंदी गाइड', language='hi', also=['lithium battery kitne saal chalti hai','lithium battery kitne sal tak chalti hai','lithium battery kitne saal tak chalti hai','lithium battery life kitni hoti hai','लिथियम बैटरी की लाइफ कितनी होती है']))

A.append(art(
'लिथियम बैटरी कितने की आती है', 'lithium-battery-kitne-ki-aati-hai',
'लिथियम बैटरी कितने की आती है? इन्वर्टर, ई-रिक्शा और स्कूटी के दाम',
'लिथियम बैटरी कितने की आती है? 2026 दाम | Litpax',
'लिथियम बैटरी कितने की आती है: इन्वर्टर, सोलर, ई-रिक्शा और स्कूटी बैटरी के दिसंबर 2026 के आम दाम, एक टेबल में, और दाम क्यों बदलते हैं।',
'इन्वर्टर, सोलर, ई-रिक्शा और स्कूटी की लिथियम बैटरी के आम दाम एक जगह।',
f'''
<p>लिथियम बैटरी का दाम उसके प्रकार और साइज पर निर्भर करता है। नीचे भारत में दिसंबर 2026 के आम बाज़ार दाम हैं।</p>
<h2>आम दाम</h2>
{table(['बैटरी','आम दाम'],[
['इन्वर्टर 12.8V 100Ah','₹15,000 – ₹28,000'],['इन्वर्टर 12.8V 200Ah','₹35,000 – ₹85,000'],['इन्वर्टर 25.6V 100Ah','₹28,000 – ₹55,000'],['सोलर 51.2V 100Ah','₹40,000 – ₹1,10,000'],['ई-रिक्शा 51.2V 105Ah','₹50,000 – ₹70,000'],['ई-रिक्शा 51.2V 150Ah','₹65,000 – ₹1,00,000'],['स्कूटी 48V 24–30Ah','₹18,000 – ₹27,000'],['स्कूटी 60V 30Ah','₹15,000 – ₹35,000'],
])}
<p><em>ये बाज़ार के आम दाम हैं, Litpax का रेट नहीं। आज का दाम जानने के लिए <a href="/contact">पूछताछ भेजें</a>।</em></p>
<h2>दाम अलग क्यों होते हैं?</h2>
<ul><li>सेल की क्वालिटी (नए या पुराने सेल)</li><li>केमिस्ट्री: LiFePO₄ या NMC</li><li>BMS और ऐप</li><li>वारंटी</li><li>चार्जर शामिल है या नहीं</li></ul>
<h2>सस्ती बैटरी से बचें</h2>
<p>बाज़ार से बहुत कम दाम वाली बैटरी में अक्सर कमज़ोर सेल और छोटी वारंटी होती है। साल भर का खर्च देखें, सिर्फ खरीद का दाम नहीं।</p>
{faq(('लिथियम बैटरी कितने की आती है?','इन्वर्टर की 12.8V 100Ah बैटरी लगभग ₹15,000–₹28,000 और ई-रिक्शा की 51.2V 105Ah लगभग ₹50,000–₹70,000 (दिसंबर 2026)।'),
('सबसे सस्ती लिथियम बैटरी कौन सी है?','छोटी 12.8V बैटरी सबसे कम दाम की होती है, पर अपने काम के हिसाब से साइज चुनें।'),
('क्या लिथियम बैटरी पैसे वसूल है?','ज़्यादा साइकिल और कम रखरखाव के कारण लंबे समय में अक्सर सस्ती पड़ती है।'))}
<p>Litpax का <a href="/catalogue">पूरा कैटलॉग</a> देखें।</p>
''', cover='3w', category='हिंदी गाइड', language='hi', also=['lithium battery kitne ki aati hai','लिथियम बैटरी कितने की आती है','lithium battery kitne ka aata hai','lithium battery kitne mein aati hai','लिथियम बैटरी प्राइस','लिथियम बैटरी']))

A.append(art(
'lithium battery kaise charge kare', 'lithium-battery-kaise-charge-kare',
'Lithium battery kaise charge karein: sahi charger aur charging time',
'Lithium Battery Kaise Charge Karein? Sahi Tarika | Litpax',
'Lithium battery kaise charge karein: sahi charger, voltage, charging time, kab charge karein aur kin galtiyon se battery jaldi kharab hoti hai.',
'Inverter, e-rickshaw aur scooty ki lithium battery ko sahi tarike se charge karne ke aasaan niyam.',
f'''
<p>Lithium battery charge karna aasaan hai, bas sahi charger aur kuch aadatein zaroori hain.</p>
<h2>1. Sahi charger</h2>
{table(['Battery','Charger full voltage'],[['12.8V inverter','14.2 – 14.6V'],['51.2V e-rickshaw','lagbhag 58.4V'],['60V e-rickshaw (LiFePO₄)','69.35V (Litpax)'],['48V scooty (NMC)','54.6V'],['60V scooty (NMC)','67.2V']])}
<p>Lead-acid charger kabhi use na karein.</p>
<h2>2. Kab charge karein</h2>
<p>Battery ko 20–30% par charge karein. Poori khaali karne ki zaroorat nahi; lithium mein "memory" nahi hoti.</p>
<h2>3. Charging time</h2>
<p>Ghante ≈ Ah ÷ charger amps. Jaise 105Ah e-rickshaw battery 20A charger se lagbhag 5–6 ghante, 60V 30Ah scooty battery 5A charger se lagbhag 6–7 ghante.</p>
<h2>4. Garmi se bachayein</h2>
<ul><li>Lambi ride ke baad battery thandi hone dein.</li><li>Hawa daar, chhaanv wali jagah charge karein.</li></ul>
<h2>Galtiyan jo battery kharab karti hain</h2>
<ul><li>Galat voltage ka charger</li><li>Baarish mein charging</li><li>Phooli ya garam battery ko charge karna</li><li>Sasta, bina brand ka charger</li></ul>
<p>Battery garam ho, phoole ya smell aaye to charging band karein aur <a href="/service">Litpax service</a> ko call karein.</p>
{faq(('Lithium battery ko kitne percent par charge karna chahiye?','20–30% par charge karna accha hai.'),
('Kya lithium battery raat bhar charge kar sakte hain?','Sahi charger aur BMS ke saath charging full hone par ruk jaati hai, phir bhi full hone par unplug karna accha hai.'),
('Kya lead-acid charger se lithium charge ho sakti hai?','Nahi, sirf lithium charger use karein.'))}
{CTA['gen']}
''', cover='scoot60', category='हिंदी गाइड', language='hi', also=['lithium battery kaise charge kare','lithium battery kaise charge hoti hai','lithium battery kitne ghante mein charge hoti hai','lithium battery charging time']))

A.append(art(
'लिथियम और लेड एसिड बैटरी में अंतर', 'lithium-aur-lead-acid-battery-mein-antar',
'लिथियम और लेड-एसिड बैटरी में अंतर: कौन सी बेहतर है?',
'लिथियम और लेड एसिड बैटरी में अंतर | Litpax',
'लिथियम और लेड-एसिड बैटरी में क्या अंतर है? वज़न, लाइफ, चार्जिंग, रखरखाव, दाम और इन्वर्टर, ई-रिक्शा, स्कूटी के लिए कौन सी बेहतर, आसान भाषा में।',
'लिथियम और लेड-एसिड बैटरी की आसान तुलना, और इन्वर्टर, ई-रिक्शा व स्कूटी के लिए कौन सी सही है।',
f'''
<p>लेड-एसिड बैटरी पुरानी और सस्ती तकनीक है। लिथियम बैटरी नई है, महंगी है, पर लंबी चलती है। दोनों में मुख्य अंतर नीचे हैं।</p>
<h2>तुलना</h2>
{table(['','लेड-एसिड','लिथियम (LiFePO₄)'],[
['इस्तेमाल लायक ऊर्जा','लगभग 50%','80 – 95%'],['वज़न','बहुत भारी','बहुत हल्की'],['लाइफ','कुछ सौ साइकिल','हज़ारों साइकिल'],['चार्जिंग','धीमी','तेज़'],['रखरखाव','पानी डालना, टर्मिनल साफ करना','कोई नहीं'],['खरीद का दाम','कम','ज़्यादा'],['साल भर का खर्च','अक्सर ज़्यादा','अक्सर कम'],
])}
<h2>कहां कौन सी बेहतर</h2>
<ul>
<li><strong>इन्वर्टर:</strong> बार-बार बिजली जाती हो या सोलर हो तो लिथियम।</li>
<li><strong>ई-रिक्शा:</strong> रोज़ चलाने के लिए लिथियम, हल्की और लंबी चलने वाली।</li>
<li><strong>स्कूटी:</strong> लिथियम से रेंज और पिकअप बेहतर।</li>
<li>कम इस्तेमाल और कम बजट हो तो लेड-एसिड।</li>
</ul>
<h2>लेड-एसिड से लिथियम पर कैसे बदलें</h2>
<ol><li>उसी वोल्टेज की लिथियम बैटरी लें।</li><li>लिथियम चार्जर लगाएं।</li><li>इन्वर्टर की सेटिंग लिथियम के लिए ठीक करवाएं।</li></ol>
<p>अंग्रेज़ी में विस्तार से: <a href="/blog/difference-between-lithium-ion-and-lead-acid-battery">difference between lithium-ion and lead-acid</a>।</p>
{faq(('लिथियम और लेड-एसिड में कौन सी बेहतर है?','रोज़ इस्तेमाल के लिए लिथियम; कभी-कभार इस्तेमाल और कम बजट में लेड-एसिड।'),
('क्या लिथियम बैटरी में एसिड होता है?','नहीं, लिथियम बैटरी में लेड-एसिड जैसा एसिड नहीं होता।'),
('क्या लेड-एसिड की जगह लिथियम लग सकती है?','हां, उसी वोल्टेज और लिथियम चार्जर के साथ।'))}
{CTA['gen']}
''', cover='inv', category='हिंदी गाइड', language='hi', also=['lithium battery or lead acid battery mein antar','lithium battery aur lead acid battery mein kya antar hai','lithium battery aur normal battery mein kya antar hai','lithium battery aur lead battery mein kya antar hai','lithium battery vs lead acid battery in hindi','lithium battery vs lead acid battery which is better in hindi','does lithium battery have acid','lithium acid battery']))

A.append(art(
'what is lithium battery', 'what-is-a-lithium-battery-how-it-works',
'What is a lithium battery and how does it work?',
'What Is a Lithium Battery & How Does It Work? | Litpax',
'What is a lithium battery? A simple explanation of how lithium-ion batteries store energy, what is inside, why they are replacing lead-acid, and where they are used.',
'A plain-language explanation of what is inside a lithium battery and why it is replacing lead-acid in homes and vehicles.',
f'''
<p>A lithium battery stores energy by moving <strong>lithium ions</strong> between two electrodes. When you charge it, ions move one way; when you use it, they move back and electricity flows to your appliance or motor.</p>
<h2>What is inside</h2>
{table(['Part','What it does'],[
['Cathode (+)','stores lithium; LiFePO₄ or NMC material'],['Anode (−)','usually graphite; holds lithium when charged'],['Electrolyte','lets ions move between the electrodes'],['Separator','thin film that keeps electrodes apart'],['BMS (in a pack)','protects and balances the cells'],
])}
<h2>From cell to battery pack</h2>
<p>One cell gives about 3.2V (LiFePO₄) or 3.7V (NMC). Cells are joined in <strong>series</strong> to raise voltage and in <strong>parallel</strong> to raise capacity. For example, 16 LiFePO₄ cells in series make a 51.2V pack; Litpax scooter packs join many 18650 cells in groups (9P to 20P).</p>
<h2>Why it is replacing lead-acid</h2>
<ul><li>Stores more energy for its weight.</li><li>Uses more of its capacity.</li><li>Lasts many more cycles.</li><li>Charges faster and needs no maintenance.</li></ul>
<h2>Where lithium batteries are used</h2>
<ul><li>Home inverters and solar: <a href="/catalogue#cat-inv">Litpax LiFePO₄ batteries</a></li><li>E-rickshaws and loaders: <a href="/products/3-wheeler">Litpax 51.2V and 60V</a></li><li>Electric scooters: <a href="/products/e-mobility">Litpax 48V, 60V, 74V</a></li><li>Portable power, e-cycles and medical devices</li></ul>
{faq(('What is a lithium battery?','A rechargeable battery that stores energy by moving lithium ions between two electrodes.'),
('Is lithium battery and lithium-ion battery the same?','In everyday use, yes: rechargeable lithium batteries are lithium-ion. Non-rechargeable lithium cells (like coin cells) are different.'),
('Why are lithium batteries better?','They are lighter, last longer, charge faster and use more of their stored energy than lead-acid.'))}
{CTA['gen']}
''', cover='inv', also=['lithium battery kya hai','लिथियम बैटरी क्या होती है','lithium battery kya hoti hai','lithium battery kaise kam karti hai','lithium battery','what is this','lithium battery kaise banti hai']))

A.append(art(
'lithium battery wh calculator', 'ah-wh-kwh-battery-calculator-explained',
'Ah, Wh and kWh explained: how to compare battery sizes correctly',
'Ah vs Wh vs kWh: Compare Battery Sizes | Litpax',
'Ah, Wh, kWh and mAh explained simply, with formulas and examples, so you can compare inverter, e-rickshaw, scooter and power bank batteries correctly.',
'Ah alone does not tell you how big a battery is. Here is how to convert to Wh and kWh and compare any two batteries.',
f'''
<p>Battery labels use different units. To compare two batteries fairly, convert them to <strong>watt-hours (Wh)</strong> or <strong>kWh</strong>.</p>
<h2>The formulas</h2>
<ul>
<li><strong>Wh = volts × Ah</strong></li>
<li><strong>kWh = Wh ÷ 1000</strong></li>
<li><strong>Ah = mAh ÷ 1000</strong></li>
<li><strong>Hours of use ≈ usable Wh ÷ load W</strong></li>
</ul>
<h2>Examples</h2>
{table(['Battery','Calculation','Energy'],[
['12.8V 100Ah inverter','12.8 × 100','1,280 Wh (1.28 kWh)'],
['25.6V 200Ah inverter','25.6 × 200','5,120 Wh (5.12 kWh)'],
['51.2V 105Ah e-rickshaw','51.2 × 105','5,376 Wh (5.37 kWh)'],
['60V 30Ah scooter','60 × 30','1,800 Wh (1.8 kWh)'],
['84,150 mAh power bank at 3.7V','84.15 × 3.7','311 Wh'],
])}
<h2>Why Ah alone misleads</h2>
<p>A 12.8V 200Ah battery and a 25.6V 100Ah battery both hold 2.56 kWh. A 48V 200Ah lead-acid set may look bigger than a 51.2V 150Ah lithium pack, but you can only use about half of the lead-acid energy.</p>
<h2>Usable energy</h2>
<p>Multiply by depth of discharge: about 50% for lead-acid, 80–95% for LiFePO₄ (Litpax 25.6V: 95%). Then allow about 10–15% for inverter or motor losses.</p>
<p>Next: <a href="/blog/how-many-kwh-battery-for-home-solar">how many kWh your home needs</a>.</p>
{faq(('How do I convert Ah to kWh?','Multiply volts by Ah, then divide by 1000.'),
('What is the difference between Ah and Wh?','Ah is charge; Wh is energy. Wh = volts × Ah, and Wh is the right unit for comparing batteries.'),
('How many Wh is a 100Ah battery?','At 12.8V, 1,280 Wh; at 51.2V, 5,120 Wh.'))}
{CTA['gen']}
''', cover='inv', also=['100ah lithium battery','100 ah lithium battery price in india','lithium battery wh calculator','lithium battery 24v','100amp lithium battery','lithium cell 100ah','4ah battery']))

A.append(art(
'lithium cell', 'lithium-battery-cells-18650-32140-prismatic',
'Lithium battery cells explained: 18650, 21700, 32140 and prismatic',
'Lithium Cells: 18650, 21700, 32140, Prismatic | Litpax',
'What do 18650, 21700, 32140 and prismatic mean? Lithium cell types explained, where each is used, and why cell quality decides how long a battery pack lasts.',
'Battery packs are built from cells. Here is what the common cell names mean and why cell quality matters.',
f'''
<p>A battery pack is made of many <strong>cells</strong>. The cell type affects size, weight, cost and how long the pack lasts.</p>
<h2>Common cell types</h2>
{table(['Cell','Shape and size','Typical chemistry','Typical use'],[
['18650','cylindrical, 18 mm × 65 mm','NMC','scooters, power tools, laptops'],
['21700','cylindrical, 21 mm × 70 mm','NMC','EVs, newer scooter packs'],
['32140 / 32650','cylindrical, 32 mm wide','LiFePO₄','scooter and small storage packs'],
['Prismatic','rectangular, large','LiFePO₄','inverters, solar, e-rickshaws'],
['Pouch','flat, soft case','NMC / polymer','phones, some EVs'],
])}
<p>The name usually gives the size: 18650 = 18 mm diameter, 65 mm long.</p>
<h2>What Litpax uses</h2>
<ul><li>Scooter packs: NMC 18650 cells, 9P to 20P groups.</li><li>25.6V inverter batteries: LiFePO₄ prismatic cells.</li><li>E-rickshaw batteries: LiFePO₄, 16S (51.2V) or 19S (60V).</li></ul>
<h2>Why cell quality matters</h2>
<ul><li>New, graded cells match each other, so the pack ages evenly.</li><li>Reused or ungraded cells cause early capacity loss and BMS cut-offs.</li><li>Ask what cells a pack uses and whether they are new.</li></ul>
<h2>Cells for DIY?</h2>
<p>Building packs needs spot-welding, balancing, a matched BMS and safety testing. For custom needs, ask a manufacturer to build a <a href="/products/custom">custom pack</a>.</p>
{faq(('What is an 18650 cell?','A cylindrical lithium cell 18 mm across and 65 mm long, widely used in scooter and laptop packs.'),
('Which is better, cylindrical or prismatic?','Prismatic suits large stationary and e-rickshaw packs; cylindrical suits compact packs like scooters.'),
('Does cell brand matter?','Yes. Quality, matched cells decide how long and how safely a pack performs.'))}
{CTA['gen']}
''', cover='scoot48', also=['lithium cell','lithium cell battery','lithium-ion cell','li ion cell manufacturers','lithium ion cell manufacturers','32140 battery low price','lithium battery ke cell','लिथियम सेल','lifepo4 battery cell','lithium battery cell']))
