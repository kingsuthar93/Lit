from cluster_common import *

B = {}

B['lithium-battery-and-inverter-combo-price'] = f'''
<p>A lithium battery and inverter combo usually costs <strong>₹25,000 to ₹52,000</strong> for a small home set with a 12.8V 100Ah battery, and <strong>₹30,000 to ₹65,000</strong> for an all-in-one unit where the inverter and battery sit in one cabinet (typical Indian listings, December 2026). Bigger 25.6V and 51.2V sets for whole-home or solar backup cost more, because the battery is the most expensive part.</p>
<p>This guide explains what each type of combo includes, how much backup you get for the money, and the questions to ask before you buy, so you can compare quotes fairly.</p>

<h2>What a combo includes</h2>
<p>A combo is simply an inverter and a battery sold together, ideally matched by the seller. There are two common types.</p>
<ul>
<li><strong>Separate units:</strong> a normal inverter plus a lithium battery in its own case, wired together. Easy to upgrade later.</li>
<li><strong>All-in-one:</strong> inverter, charger and lithium battery in one cabinet. Neat and quick to install, but you replace or upgrade them together.</li>
</ul>
<p>Either way, the price depends mostly on the battery size in kWh, not on the inverter brand.</p>

<h2>Typical combo prices in India</h2>
{table(['Combo','Battery energy','Typical price (Dec 2026)','Good for'],[
['Inverter + 12.8V 100Ah lithium','1.28 kWh','₹25,000 – ₹52,000','fans, lights, Wi-Fi, TV in a 1–2 BHK'],
['All-in-one lithium inverter','about 1 – 2 kWh','₹30,000 – ₹65,000','flats and shops wanting a neat unit'],
['Inverter + 25.6V 100Ah lithium','2.56 kWh','battery alone ₹28,000 – ₹55,000','2–3 BHK, longer cuts'],
['Inverter + 25.6V 200Ah lithium','5.12 kWh','battery alone ₹45,000 – ₹62,000 and up','big homes, fridge on backup'],
['Hybrid solar inverter + 51.2V 100Ah','5.12 kWh','battery alone ₹40,000 – ₹1,10,000','solar homes, evening and night use'],
])}
{PRICE_NOTE}
<p>For 24V and 48V systems, most quotes list the battery and inverter separately. Add the inverter price your installer gives you to the battery range above.</p>

<h2>How much backup each combo gives</h2>
<p>Backup time is battery energy divided by the power you use. Allow about 15–20% for inverter losses and the reserve the battery keeps.</p>
{table(['Load running','Watts (approx.)','12.8V 100Ah','25.6V 100Ah','25.6V 200Ah'],[
['3 fans + 4 LED lights + Wi-Fi','about 250 W','about 4 hours','about 8 hours','about 16 hours'],
['Above + 43" TV','about 350 W','about 3 hours','about 6 hours','about 12 hours'],
['Above + fridge (average)','about 500 W','about 2 hours','about 4 hours','about 8 hours'],
])}
<p>These are estimates. Real backup depends on fan speed, how often the fridge compressor runs, and the age of the battery. For a detailed method, see <a href="/blog/inverter-battery-size-1bhk-2bhk-3bhk">inverter battery size for 1BHK, 2BHK and 3BHK homes</a>.</p>

<h2>Combo or separate purchase?</h2>
<p>Buying both together is convenient, but it is not the only way. Many homes already have a working inverter and only need a new battery.</p>
<ul>
<li><strong>Buy a combo</strong> if your old inverter is more than 6–7 years old, has no lithium setting, or you are setting up backup for the first time.</li>
<li><strong>Buy only the battery</strong> if your inverter is in good condition and lets you set the charging voltage. See <a href="/blog/lithium-battery-with-normal-inverter">using a lithium battery with a normal inverter</a>.</li>
<li><strong>Choose all-in-one</strong> if space is tight, you rent, or you want a clean wall-mounted unit.</li>
</ul>

<h2>What makes one combo cost more than another</h2>
<ul>
<li><strong>Battery capacity:</strong> doubling kWh roughly doubles the battery price.</li>
<li><strong>Cell quality:</strong> new, graded LiFePO₄ cells cost more than mixed or reused cells, and last far longer.</li>
<li><strong>BMS:</strong> a battery management system with proper protection, balancing and a display or app adds cost but protects your money.</li>
<li><strong>Inverter type:</strong> pure sine wave inverters cost more than square wave but are kinder to fans, fridges and electronics.</li>
<li><strong>Warranty:</strong> a longer battery warranty usually means better cells.</li>
<li><strong>Installation:</strong> cabling, a fuse and wall mounting are sometimes extra.</li>
</ul>

<h2>Questions to ask before you pay</h2>
{table(['Ask','Why it matters'],[
['Is the battery LiFePO₄, and how many cycles is it rated for?','LiFePO₄ suits daily backup; Litpax 12.8V batteries are rated for 3,000 cycles.'],
['Is the inverter set for lithium charging?','A lead-acid setting can undercharge or overcharge lithium.'],
['What is the battery warranty, and who handles claims?','You want a phone number, not just a bill.'],
['Is installation included?','Short, thick cables and a fuse are part of a safe setup.'],
['Can I add solar or a second battery later?','Saves money if your needs grow.'],
])}

<h2>Lithium combo vs tubular combo</h2>
<p>A tubular lead-acid combo is cheaper to buy. A 150Ah tubular battery is typically ₹14,000–₹20,000. But lithium uses more of its stored energy, charges faster, needs no water and lasts several times more cycles. If power cuts are frequent, a lithium combo usually costs less per year. Read the full <a href="/blog/tubular-vs-lithium-inverter-battery">tubular vs lithium comparison</a>.</p>

<h2>Choosing the right Litpax battery for your combo</h2>
<ul>
<li><a href="/products/inverter-battery-12-8v">12.8V LiFePO₄</a> for 12V inverters: about 12 kg for 100Ah, low self-discharge of about 1% a month.</li>
<li><a href="/products/inverter-battery-25-6v">25.6V LiFePO₄</a> for 24V inverters: 100–300Ah, 95% usable depth, replaces two 12V batteries.</li>
<li><a href="/products/inverter-battery-51-2v">51.2V LiFePO₄</a> for 48V hybrid and solar inverters: 100–300Ah.</li>
</ul>

{faq(('What is the price of a lithium battery and inverter combo?','A small set with a 12.8V 100Ah lithium battery is typically ₹25,000–₹52,000 in India (December 2026); all-in-one units are about ₹30,000–₹65,000.'),
('How long will a 100Ah lithium inverter combo run?','About 4 hours for 3 fans, 4 lights and Wi-Fi (around 250 W), less if you add a TV or fridge.'),
('Is a lithium inverter combo worth it?','Yes, if you have regular power cuts, because lithium lasts many more cycles and needs no maintenance.'),
('Can I use my old inverter with a new lithium battery?','Often yes, if the inverter allows its charging voltage to be set for lithium; otherwise replace the inverter too.'),
('Which is better, an all-in-one or separate inverter and battery?','Separate units are easier to upgrade; all-in-one units save space and look neater.'),
('Does a lithium combo need maintenance?','No water top-ups are needed; just keep it dry, ventilated and out of direct sun.'))}
{CTA['inv']}
'''

B['e-rickshaw-lithium-battery-charger-guide'] = f'''
<p>An e-rickshaw lithium battery needs a <strong>lithium charger matched to its voltage</strong>: about 58.4V for a 51.2V LiFePO₄ pack and 69.35V for a Litpax 60V pack. A lead-acid charger must not be used. The charger's current (amps) decides how long a full charge takes, typically 5–8 hours for a 105Ah or 150Ah battery on a 15–20A charger.</p>
<p>Below you will find the right charger settings, charging time tables, the signs of a faulty charger and simple habits that keep the battery healthy for years.</p>

<h2>Why the charger matters so much</h2>
<p>A lithium battery is charged in two stages: constant current, then constant voltage until full, after which the charger stops. A lead-acid charger works differently. It keeps a float voltage and may run equalisation, which a lithium pack does not want.</p>
<ul>
<li>Too high a voltage makes the BMS cut off charging, or stresses the cells.</li>
<li>Too low a voltage leaves the battery part-charged, so range falls.</li>
<li>A cheap charger with an unstable output can trip the BMS again and again.</li>
</ul>

<h2>Correct charger voltage by battery</h2>
{table(['E-rickshaw battery','Cells','Charger full voltage','Charger type'],[
['51.2V LiFePO₄','16 in series','about 58.4V','LiFePO₄, 16S'],
['Litpax 60V LiFePO₄','19 in series','69.35V','LiFePO₄, 19S'],
['48V lead-acid system (4 × 12V)','—','lead-acid charger','not for lithium'],
])}
<p>Check the label on your battery and charger. The charger should name the same chemistry and number of cells as the battery. If you are unsure, send a photo of both labels to the <a href="/service">Litpax service team</a> before charging.</p>

<h2>How long charging takes</h2>
<p>Simple rule: <strong>hours ≈ Ah to refill ÷ charger amps</strong>, plus about 30–60 minutes for the final top-off and cell balancing.</p>
{table(['Battery','Charger','From 20% to full (approx.)','From empty to full (approx.)'],[
['105Ah','15A','about 6 hours','about 7.5 hours'],
['105Ah','20A','about 4.5 hours','about 5.5 hours'],
['150Ah','20A','about 6.5 hours','about 8 hours'],
['150Ah','30A','about 4.5 hours','about 5.5 hours'],
])}
<p>Most drivers charge overnight, so a 15–20A charger is usually enough. A faster charger helps if you also top up at lunch. For worked examples, read <a href="/blog/e-rickshaw-battery-charging-time">e-rickshaw battery charging time</a>.</p>

<h2>Choosing a charger</h2>
<ul>
<li><strong>Match chemistry and voltage:</strong> LiFePO₄, 16S for 51.2V or 19S for 60V.</li>
<li><strong>Pick sensible current:</strong> 10–20% of battery Ah (15–20A for 105Ah, 20–30A for 150Ah).</li>
<li><strong>Look for protection:</strong> short-circuit, reverse polarity and overheating protection.</li>
<li><strong>Check the connector:</strong> it must match your battery's charging socket.</li>
<li><strong>Prefer the battery maker's charger:</strong> it is set for the pack's BMS.</li>
</ul>

<h2>Signs your charger may be faulty</h2>
{table(['What you see','Likely cause','What to do'],[
['Charger light never turns green','Wrong voltage, or BMS stopping charge','Check labels; call service'],
['Charging stops after a few minutes','Charger voltage too high, or a hot battery','Let the battery cool; check the charger output'],
['Range has dropped although charging looks normal','Charger stops early (voltage too low)','Have the full voltage measured'],
['Charger or plug gets very hot','Loose contact or overloaded socket','Stop using it; replace the plug or charger'],
['Sparks at the connector','Damaged pins','Replace the connector before charging again'],
])}

<h2>Charging habits that add years</h2>
<ul>
<li>Charge after the day's work, once the battery has cooled for 20–30 minutes.</li>
<li>Do not run the battery to zero; plug in at 20–30%.</li>
<li>Charge under a roof, away from rain and direct sun.</li>
<li>Use a proper earthed socket, not a loose extension cord.</li>
<li>Unplug when the charger shows full.</li>
<li>If the rickshaw stands unused for weeks, keep the battery at about 50–70%.</li>
</ul>
<p>More seasonal tips are in <a href="/blog/e-rickshaw-battery-summer-monsoon-care">e-rickshaw battery care in summer and monsoon</a>.</p>

<h2>Charging a Litpax e-rickshaw battery</h2>
<p>Litpax <a href="/products/electric-rikshaw-battery-51-2v">51.2V</a> and <a href="/products/electric-rikshaw-battery-60v">60V</a> e-rickshaw batteries are LiFePO₄ packs rated for more than 4,000 cycles at 80% depth of discharge, with an IP65 case. The 60V packs have a smart BMS. Use the charger supplied or approved for your pack, and call our 24×7 service line if anything looks wrong.</p>

{faq(('Can I charge a lithium e-rickshaw battery with a lead-acid charger?','No. Use a lithium (LiFePO₄) charger matched to the battery voltage and cell count.'),
('What charger voltage does a 51.2V lithium battery need?','About 58.4V, from a LiFePO₄ 16S charger.'),
('How long does a 150Ah e-rickshaw battery take to charge?','About 6–8 hours on a 20A charger, depending on how empty it is.'),
('Can I leave the charger on overnight?','A proper lithium charger stops when full, so overnight charging is fine; unplug in the morning.'),
('Why does my charger stop before the battery is full?','Usually the battery is hot, or the charger voltage does not match; let it cool and check the labels.'),
('Is fast charging bad for an e-rickshaw battery?','Occasional faster charging within the battery’s rating is fine; regular very fast charging adds heat and wear.'))}
{CTA['erick']}
'''

B['e-rickshaw-battery-voltage-48v-51v-60v-64v'] = f'''
<p>E-rickshaw batteries in India come in four common voltages. <strong>48V</strong> is the old lead-acid system of four 12V batteries. <strong>51.2V</strong> is the standard lithium (LiFePO₄) replacement. <strong>60V</strong> is a higher-power lithium option. <strong>64V</strong> appears on some vehicles with matching controllers. Your battery must match the voltage your motor controller is built for.</p>
<p>This guide explains what each voltage means, the charge and cut-off voltages, which vehicles use which system, and how to switch from lead-acid to lithium safely.</p>

<h2>The four voltages at a glance</h2>
{table(['System','Battery type','Nominal voltage','Typical use'],[
['48V','four 12V lead-acid batteries','48V','older and budget e-rickshaws'],
['51.2V','LiFePO₄, 16 cells in series','51.2V','most lithium e-rickshaws and conversions from 48V'],
['60V','LiFePO₄, 19 cells (Litpax)','about 60V','high-power e-rickshaws and loaders with a 60V controller'],
['64V','LiFePO₄, 20 cells','64V','some loaders and vehicles built for 64V'],
])}

<h2>Why a "48V" e-rickshaw takes a 51.2V lithium battery</h2>
<p>A 48V lead-acid set actually sits at about 50–52V when charged and in use. A 51.2V LiFePO₄ battery works in the same range. That is why 51.2V is the usual lithium replacement for a 48V lead-acid e-rickshaw. The controller sees a familiar voltage, and you gain a lighter battery that lasts many more cycles.</p>
<p>Important: you still need a lithium charger. The old lead-acid charger must go. See the <a href="/blog/e-rickshaw-lithium-battery-charger-guide">e-rickshaw lithium charger guide</a>.</p>

<h2>Charge, nominal and cut-off voltages</h2>
{table(['Battery','Full charge','Nominal','Approx. empty / cut-off'],[
['51.2V LiFePO₄ (16S)','about 58.4V','51.2V','about 40 – 44V'],
['Litpax 60V LiFePO₄ (19S)','69.35V','about 60V','about 48 – 52V'],
['64V LiFePO₄ (20S)','about 73V','64V','about 50 – 55V'],
['48V lead-acid (4 × 12V)','about 57 – 58V while charging','48V','about 42V'],
])}
<p>Exact cut-off values depend on the BMS and the controller settings. A battery meter that reads voltage gives a rough charge level, but a meter that reads from the BMS is more accurate. See <a href="/blog/e-rickshaw-battery-meter-soc-and-check-app">e-rickshaw battery meter and app</a>.</p>

<h2>Which voltage does your vehicle need?</h2>
<ul>
<li>Look at the <strong>motor controller label</strong>, usually under the seat. It states the voltage, such as 48V or 60V.</li>
<li>Check the <strong>vehicle manual</strong> or ask the dealer who sold the rickshaw.</li>
<li>Count the <strong>old batteries</strong>: four 12V batteries mean a 48V system.</li>
</ul>
<p>Never fit a higher-voltage battery to a controller that is not rated for it. It can damage the controller and motor. If you want more power, change the controller and battery together, with your dealer's help.</p>

<h2>51.2V or 60V: which to choose?</h2>
{table(['','51.2V','60V'],[
['Fits','48V and 51.2V controllers','60V controllers only'],
['Pick-up and climbing','good for city routes','stronger on loads and slopes'],
['Typical capacities','105Ah, 150Ah','105Ah, 150Ah'],
['Energy (105Ah / 150Ah)','5.37 kWh / 7.68 kWh','higher at the same Ah'],
['Best for','most passenger routes','loaders, hilly or heavy-load work'],
])}
<p>Read the full comparison in <a href="/blog/51-2v-or-60v-which-e-rickshaw-battery">51.2V or 60V: which e-rickshaw battery?</a></p>

<h2>Switching from lead-acid to lithium: step by step</h2>
<ol>
<li>Confirm your controller voltage (48V → choose 51.2V lithium; 60V → choose 60V lithium).</li>
<li>Choose capacity: 105Ah for most daily routes, 150Ah for longer days. See <a href="/blog/e-rickshaw-battery-capacity-km-kwh">battery capacity and km</a>.</li>
<li>Replace the charger with a matched lithium charger.</li>
<li>Have the battery fitted securely, with a proper fuse and tight terminals.</li>
<li>Check the meter reads correctly with the new battery.</li>
</ol>

<h2>Litpax e-rickshaw batteries</h2>
<p>Litpax makes <a href="/products/electric-rikshaw-battery-51-2v">51.2V 105Ah</a>, <a href="/products/electric-rikshaw-battery-51-2v">51.2V 150Ah</a>, <a href="/products/electric-rikshaw-battery-60v">60V 105Ah</a> and <a href="/products/electric-rikshaw-battery-60v">60V 150Ah</a> LiFePO₄ batteries. They are rated for more than 4,000 cycles at 80% depth of discharge and come in IP65 cases. The 51.2V packs carry a 36-month warranty.</p>

{faq(('What voltage battery is used in an e-rickshaw?','Most use a 48V lead-acid system or a 51.2V lithium battery; higher-power vehicles use 60V.'),
('Can I put a 51.2V lithium battery in a 48V e-rickshaw?','Yes, 51.2V LiFePO₄ is the usual lithium replacement for 48V lead-acid, with a matching lithium charger.'),
('Can I use a 60V battery in a 48V e-rickshaw?','No, not without changing the controller to one rated for 60V.'),
('What is the full charge voltage of a 51.2V lithium battery?','About 58.4V.'),
('Is 60V better than 51.2V?','Only if your controller is 60V; it gives stronger pick-up for loads and slopes.'),
('What does 16S or 19S mean?','It is the number of cells in series: 16 cells make 51.2V and 19 cells make the Litpax 60V pack.'))}
{CTA['erick']}
'''

B['which-battery-is-used-in-e-rickshaw'] = f'''
<p>Most e-rickshaws in India use either <strong>lead-acid batteries</strong> (four 12V batteries making a 48V system) or a <strong>lithium LiFePO₄ battery</strong>, usually 51.2V. Lithium is now the preferred choice for daily commercial use, because it is far lighter, charges faster and lasts many more cycles. Higher-power e-rickshaws and loaders use 60V lithium batteries.</p>
<p>Here is how the two types compare in daily use, how to work out the right size, and what to check before you buy.</p>

<h2>The two battery types used in e-rickshaws</h2>
{table(['','Lead-acid (4 × 12V)','Lithium LiFePO₄'],[
['Common voltage','48V','51.2V or 60V'],
['Weight (similar energy)','very heavy, often over 100 kg','much lighter'],
['Usable energy','about half of rated','most of rated'],
['Cycle life','a few hundred deep cycles','thousands (Litpax: over 4,000 at 80% DOD)'],
['Charging','slow, 8–10 hours','faster, often 5–7 hours'],
['Maintenance','water top-up, terminal cleaning','none'],
['Purchase price','lower','higher'],
['Cost per km over its life','usually higher','usually lower'],
])}

<h2>Why most drivers are moving to lithium</h2>
<ul>
<li><strong>More trips per day:</strong> a lighter vehicle and steady voltage mean better range and pick-up.</li>
<li><strong>Less time off the road:</strong> lithium charges faster and does not need weekly maintenance.</li>
<li><strong>Fewer replacements:</strong> lead-acid batteries in daily e-rickshaw use are often replaced within a year or two; a quality LiFePO₄ pack lasts years.</li>
<li><strong>Space:</strong> a single lithium pack frees space under the seat.</li>
</ul>
<p>The trade-off is the higher price at the start. For a full cost comparison, read <a href="/blog/lead-acid-vs-lithium-battery-for-e-rickshaw">lead-acid vs lithium battery for e-rickshaw</a>.</p>

<h2>Which lithium battery for which e-rickshaw</h2>
{table(['Your vehicle','Battery to use','Why'],[
['Standard passenger e-rickshaw with a 48V controller','51.2V LiFePO₄','drop-in voltage match for 48V systems'],
['E-rickshaw with a 51.2V lithium controller','51.2V LiFePO₄','direct replacement'],
['High-power rickshaw or loader with a 60V controller','60V LiFePO₄','matches the controller; more power'],
['Not sure','check the controller label','the controller decides the voltage'],
])}
<p>More detail: <a href="/blog/e-rickshaw-battery-voltage-48v-51v-60v-64v">e-rickshaw battery voltage explained</a>.</p>

<h2>Choosing the capacity: 105Ah or 150Ah?</h2>
<p>Capacity decides how far you go per charge. Multiply voltage by Ah to get energy: a 51.2V 105Ah battery holds 5.37 kWh, and a 51.2V 150Ah battery holds 7.68 kWh.</p>
{table(['Daily distance','Suggested capacity'],[
['up to about 90 km','105Ah'],
['90 – 140 km, or heavy loads','150Ah'],
['very long days or hilly routes','150Ah, or 60V if the vehicle supports it'],
])}
<p>Range depends on load, road, driving style and battery age. See <a href="/blog/e-rickshaw-battery-capacity-km-kwh">how many km an e-rickshaw battery gives</a>.</p>

<h2>What to check before you buy</h2>
<ul>
<li><strong>Chemistry:</strong> LiFePO₄ is the right choice for commercial daily use.</li>
<li><strong>New, graded cells:</strong> ask whether the cells are new and matched.</li>
<li><strong>BMS:</strong> protection against over-charge, deep discharge, over-current and heat.</li>
<li><strong>Water and dust protection:</strong> an IP65 case suits Indian roads and monsoons.</li>
<li><strong>Charger:</strong> a matched lithium charger, not the old lead-acid one.</li>
<li><strong>Warranty and service:</strong> how long, what is covered, and who you call. See <a href="/blog/e-rickshaw-battery-warranty-what-is-covered">e-rickshaw battery warranty explained</a>.</li>
</ul>

<h2>Typical prices</h2>
{table(['Battery','Typical price (Dec 2026)'],[
['51.2V 105Ah LiFePO₄','₹50,000 – ₹70,000'],
['51.2V 150Ah LiFePO₄','₹65,000 – ₹1,00,000'],
['60V 105Ah LiFePO₄','about ₹75,000 – ₹80,000'],
])}
{PRICE_NOTE}

<h2>Litpax e-rickshaw batteries</h2>
<p>Litpax builds 51.2V and 60V LiFePO₄ e-rickshaw batteries in 105Ah and 150Ah at its plant in Sirsa, Haryana. They are rated for more than 4,000 cycles at 80% depth of discharge, with IP65 cases. Phone service is available 24×7.</p>

{faq(('Which battery is best for an e-rickshaw?','A LiFePO₄ lithium battery matched to your controller voltage, usually 51.2V, is best for daily commercial use.'),
('Which battery is used in most e-rickshaws?','Older and budget models use four 12V lead-acid batteries (48V); newer ones increasingly use 51.2V lithium.'),
('Is lithium better than lead-acid for an e-rickshaw?','Yes, for daily use: it is lighter, charges faster, needs no maintenance and lasts far more cycles.'),
('How many batteries does an e-rickshaw need?','Lead-acid systems use four 12V batteries; a lithium system uses one 51.2V or 60V pack.'),
('What Ah battery do I need for an e-rickshaw?','105Ah suits most daily routes; choose 150Ah for longer days or heavy loads.'),
('Can I change my e-rickshaw from lead-acid to lithium?','Yes, with a lithium battery of matching voltage and a lithium charger.'))}
{CTA['erick']}
'''

B['e-rickshaw-battery-ki-kimat-hindi'] = f'''
<p>भारत में ई-रिक्शा की लिथियम बैटरी की कीमत आमतौर पर <strong>51.2V 105Ah के लिए ₹50,000 से ₹70,000</strong> और <strong>51.2V 150Ah के लिए ₹65,000 से ₹1,00,000</strong> के बीच होती है (दिसंबर 2026 के बाज़ार दाम)। 60V 105Ah बैटरी लगभग ₹75,000 से ₹80,000 में मिलती है। लेड-एसिड बैटरी सस्ती होती है, पर जल्दी बदलनी पड़ती है।</p>
<p>नीचे आसान भाषा में बताया गया है कि दाम किन बातों पर निर्भर करता है, कौन सी बैटरी कितने km चलती है, और खरीदने से पहले क्या पूछें।</p>

<h2>ई-रिक्शा बैटरी के आम दाम</h2>
{table(['बैटरी','ऊर्जा','आम दाम (दिसंबर 2026)'],[
['51.2V 105Ah लिथियम (LiFePO₄)','5.37 kWh','₹50,000 – ₹70,000'],
['51.2V 150Ah लिथियम','7.68 kWh','₹65,000 – ₹1,00,000'],
['60V 105Ah लिथियम','ज़्यादा','लगभग ₹75,000 – ₹80,000'],
['लेड-एसिड सेट (4 × 12V)','कम इस्तेमाल लायक ऊर्जा','लिथियम से कम'],
])}
<p><em>ये बाज़ार के आम दाम हैं, Litpax का रेट नहीं। आज का Litpax दाम जानने के लिए <a href="/contact">पूछताछ भेजें</a> या पेज के ऊपर दिए नंबर पर कॉल करें।</em></p>

<h2>दाम किन बातों पर निर्भर करता है</h2>
<ul>
<li><strong>Ah (क्षमता):</strong> 150Ah बैटरी ज़्यादा km देती है, इसलिए महंगी होती है।</li>
<li><strong>सेल की क्वालिटी:</strong> नए, जांचे हुए सेल ज़्यादा चलते हैं।</li>
<li><strong>BMS:</strong> अच्छा BMS बैटरी को ओवरचार्ज, ज़्यादा गर्मी और पूरी खाली होने से बचाता है।</li>
<li><strong>बॉडी:</strong> IP65 बॉडी धूल और बारिश से बचाती है।</li>
<li><strong>वारंटी:</strong> लंबी वारंटी का मतलब अक्सर बेहतर बैटरी।</li>
<li><strong>चार्जर:</strong> चार्जर साथ में है या अलग से लेना है।</li>
</ul>

<h2>कौन सी बैटरी कितने km चलती है</h2>
{table(['बैटरी','एक चार्ज में लगभग km','किसके लिए'],[
['51.2V 105Ah','लगभग 80 – 105 km','आम रोज़ के रूट'],
['51.2V 150Ah','लगभग 115 – 150 km','लंबे दिन, ज़्यादा सवारी'],
['60V 105Ah / 150Ah','वाहन और लोड पर निर्भर','60V कंट्रोलर वाले, लोडर'],
])}
<p>असली km सवारी, सड़क, चढ़ाई और चलाने के तरीके पर निर्भर करता है। ज़्यादा जानकारी: <a href="/blog/e-rickshaw-battery-kitne-km-chalti-hai">ई-रिक्शा बैटरी कितने km चलती है</a>।</p>

<h2>लिथियम या लेड-एसिड: पैसा कहां बचता है?</h2>
<p>लेड-एसिड बैटरी खरीदते समय सस्ती लगती है। पर रोज़ ई-रिक्शा चलाने पर वह अक्सर एक-दो साल में बदलनी पड़ती है, और उसमें पानी डालना पड़ता है। लिथियम बैटरी हज़ारों चार्ज चलती है। Litpax की ई-रिक्शा बैटरी 80% DOD पर 4,000 से ज़्यादा साइकिल के लिए बनी है।</p>
{table(['','लेड-एसिड','लिथियम'],[
['खरीद का दाम','कम','ज़्यादा'],
['वज़न','बहुत भारी','काफी हल्की'],
['चार्जिंग','धीमी','तेज़'],
['रखरखाव','पानी डालना पड़ता है','कोई नहीं'],
['कितने साल चलती है','कम','कई साल'],
['प्रति km खर्च','अक्सर ज़्यादा','अक्सर कम'],
])}

<h2>खरीदने से पहले ये ज़रूर पूछें</h2>
<ul>
<li>बैटरी LiFePO₄ है या नहीं?</li>
<li>सेल नए हैं या नहीं?</li>
<li>वारंटी कितने महीने की है और क्लेम कैसे होगा?</li>
<li>चार्जर लिथियम का है और बैटरी के वोल्टेज से मेल खाता है?</li>
<li>फिटिंग और फ्यूज़ दाम में शामिल है?</li>
</ul>

<h2>सही वोल्टेज कैसे चुनें</h2>
<p>सीट के नीचे लगे कंट्रोलर पर वोल्टेज लिखा होता है। 48V कंट्रोलर वाले ई-रिक्शा में आमतौर पर 51.2V लिथियम बैटरी लगती है। 60V कंट्रोलर हो तो 60V बैटरी लें। कभी भी कंट्रोलर से ज़्यादा वोल्टेज की बैटरी न लगाएं।</p>

<h2>Litpax ई-रिक्शा बैटरी</h2>
<p>Litpax सिरसा, हरियाणा के अपने प्लांट में 51.2V और 60V LiFePO₄ ई-रिक्शा बैटरी 105Ah और 150Ah में बनाती है। बैटरी IP65 बॉडी में आती है और फ़ोन पर 24×7 सर्विस मिलती है। <a href="/products/3-wheeler">Litpax ई-रिक्शा बैटरी देखें</a>।</p>

{faq(('ई-रिक्शा की लिथियम बैटरी कितने की आती है?','51.2V 105Ah बैटरी आमतौर पर ₹50,000–₹70,000 और 150Ah ₹65,000–₹1,00,000 में मिलती है (दिसंबर 2026)।'),
('150Ah ई-रिक्शा बैटरी का दाम क्या है?','51.2V 150Ah लिथियम बैटरी का आम दाम ₹65,000 से ₹1,00,000 है।'),
('ई-रिक्शा में कौन सी बैटरी सबसे अच्छी है?','रोज़ चलाने के लिए कंट्रोलर के वोल्टेज की LiFePO₄ लिथियम बैटरी सबसे अच्छी है।'),
('लिथियम बैटरी कितने साल चलती है?','अच्छी LiFePO₄ बैटरी सही चार्जिंग के साथ कई साल चलती है; Litpax बैटरी 4,000+ साइकिल के लिए बनी है।'),
('क्या पुराने चार्जर से लिथियम बैटरी चार्ज कर सकते हैं?','नहीं, लिथियम बैटरी के लिए उसी वोल्टेज का लिथियम चार्जर ही इस्तेमाल करें।'),
('105Ah लूं या 150Ah?','रोज़ 90 km तक चलाते हैं तो 105Ah, उससे ज़्यादा या भारी लोड हो तो 150Ah लें।'))}
<p>आज का दाम जानने के लिए <a href="/contact">पूछताछ भेजें</a>।</p>
'''

X = {}
X['lithium-battery-and-inverter-combo-price'] = '''
<h2>Worked example: a combo for a 2BHK flat</h2>
<p>Say you want 3 fans, 6 LED lights, Wi-Fi and a 43-inch TV during a 3-hour evening cut. That is roughly 350 W. Over 3 hours you need about 1,050 Wh. Add 20% for losses and reserve and you need about 1.3 kWh of battery.</p>
<ul>
<li>A <strong>12.8V 100Ah</strong> battery (1.28 kWh) is just enough, with little to spare.</li>
<li>A <strong>25.6V 100Ah</strong> battery (2.56 kWh) gives comfortable headroom, and covers longer cuts or a fridge.</li>
</ul>
<p>If your cuts are short and your load is light, the smaller combo is fine. If cuts last more than 3 hours or you want the fridge on backup, the 24V combo is the better buy, even though it costs more at the start.</p>

<h2>Installation and a safe setup</h2>
<p>A good installer does more than connect two cables. Ask for these points to be covered.</p>
<ul>
<li><strong>Short, thick cables</strong> between inverter and battery, sized for the inverter's current.</li>
<li>A <strong>DC fuse or breaker</strong> close to the battery terminal.</li>
<li>The inverter set to <strong>lithium mode</strong> or the correct charging voltage, with equalisation turned off.</li>
<li>A dry, ventilated spot, away from the kitchen stove, bathroom and direct sun.</li>
<li>A quick backup test with your real load before the installer leaves.</li>
</ul>
<p>Lithium batteries are much lighter than tubular ones (a Litpax 12.8V 100Ah weighs about 12 kg), so wall or shelf mounting is easy.</p>
'''
X['e-rickshaw-lithium-battery-charger-guide'] = '''
<h2>What the charger lights usually mean</h2>
<p>Most lithium chargers use two colours. Always check your charger's own label, because colours vary between makers.</p>
<ul>
<li><strong>Red or orange:</strong> charging is in progress.</li>
<li><strong>Green:</strong> the battery is full and the charger has stopped or is in standby.</li>
<li><strong>Green straight after plugging in:</strong> the charger is not seeing the battery. Check the plug, the fuse and the battery switch.</li>
<li><strong>Blinking or no light:</strong> a fault or no mains supply. Unplug and check the socket.</li>
</ul>

<h2>What one full charge costs in electricity</h2>
<p>A 51.2V 105Ah battery stores 5.37 kWh. With charger losses, refilling it from about 20% takes roughly 5 units of electricity. At an assumed ₹8 per unit, that is about <strong>₹40 per charge</strong>. A 150Ah battery takes roughly 7 units, about ₹56. Your actual tariff may be higher or lower, so multiply by your own rate per unit.</p>

<h2>Charging at a depot or shared point</h2>
<p>Many drivers charge at a shared depot. A few simple rules prevent most problems there.</p>
<ul>
<li>Keep your own charger with you, and do not swap chargers with other drivers.</li>
<li>Make sure the socket is earthed and not shared by too many chargers at once.</li>
<li>Do not stack charging rickshaws tightly together in summer; leave air around the batteries.</li>
<li>Check the cable and plug for cuts or burn marks every week.</li>
</ul>

<h2>Looking after the charger itself</h2>
<p>A charger has a fan and electronics inside, and it lasts longer with a little care.</p>
<ul>
<li>Keep it off the floor where water can collect.</li>
<li>Do not cover it with cloth or bags while it is working.</li>
<li>Clean dust from the vents every few weeks with a dry brush.</li>
<li>Store the cable loosely coiled, never tightly wrapped around the body.</li>
</ul>
'''
X['e-rickshaw-battery-voltage-48v-51v-60v-64v'] = '''
<h2>Checking your battery voltage with a meter</h2>
<p>A simple digital multimeter tells you a lot. Set it to DC volts, and touch the red probe to the battery positive and the black probe to negative. Do this with the rickshaw switched off and the battery rested for at least 30 minutes.</p>
<ul>
<li>A 51.2V LiFePO₄ battery reads about <strong>53–54V when well charged</strong> after resting.</li>
<li>Around <strong>51–52V</strong> it is roughly half full; LiFePO₄ voltage stays flat through the middle of its range.</li>
<li>Below about <strong>48V</strong> at rest, it is nearly empty and should be charged.</li>
</ul>
<p>Because LiFePO₄ voltage changes very little between 30% and 80%, voltage alone gives only a rough charge level. A BMS-based meter or app is more accurate.</p>

<h2>Why voltage drops on climbs</h2>
<p>When the motor pulls hard, on a slope or with a full load, battery voltage dips for a moment. This is normal. The voltage recovers as soon as the load eases. Problems start only when the dip goes so low that the BMS or controller cuts power. That usually points to a battery that is nearly empty, a weak cell group, or a battery too small for the load.</p>
<p>If your rickshaw cuts out on climbs while the meter still shows charge, have the battery checked. Our <a href="/service">service team</a> can often find the cause on the phone.</p>

<h2>Common voltage mistakes to avoid</h2>
<ul>
<li>Fitting a 60V battery to a 48V controller "for more speed".</li>
<li>Using the old lead-acid charger on a lithium battery.</li>
<li>Mixing one new 12V battery with three old ones in a lead-acid set.</li>
<li>Reading voltage straight after charging or driving, when it has not settled.</li>
<li>Ignoring a meter that still reads lead-acid levels after switching to lithium.</li>
</ul>
'''
X['which-battery-is-used-in-e-rickshaw'] = '''
<h2>A simple cost comparison</h2>
<p>The purchase price only tells half the story. What matters for a driver is the cost per day over the life of the battery. Lead-acid batteries in daily e-rickshaw use often need replacing within one to two years. A LiFePO₄ battery rated for 4,000 cycles can, in principle, cover more than ten years of one charge a day, though heat and usage mean you should plan for fewer.</p>
<p>So even when lithium costs about twice as much at the start, the cost per year usually works out lower, and you avoid the downtime of repeated replacements. Lithium also saves weight, which helps range and reduces wear on tyres and suspension.</p>

<h2>Looking after the battery you choose</h2>
<ul>
<li>Charge with the matched lithium charger, after the battery cools down.</li>
<li>Avoid running to zero; recharge at 20–30%.</li>
<li>Park in shade in summer, and keep connectors dry in the monsoon.</li>
<li>Do not overload the rickshaw beyond its rated capacity.</li>
<li>Have terminals checked for tightness every few months.</li>
</ul>
<p>Seasonal advice is in <a href="/blog/e-rickshaw-battery-summer-monsoon-care">e-rickshaw battery care in summer and monsoon</a>.</p>

<h2>Buying from a dealer or direct</h2>
<p>Most drivers buy through a local dealer, who fits the battery and helps with service. Fleet owners running many rickshaws often buy direct from the manufacturer. Either way, keep the invoice and the battery serial number safe, because you will need them for any warranty claim. If you are looking for a dealer, read <a href="/blog/e-rickshaw-lithium-battery-dealers-near-me">finding an e-rickshaw lithium battery dealer near you</a>.</p>
'''
X['e-rickshaw-battery-ki-kimat-hindi'] = '''
<h2>एक आसान हिसाब: किसमें पैसा बचता है</h2>
<p>मान लीजिए आप रोज़ एक बार बैटरी चार्ज करते हैं। लेड-एसिड बैटरी रोज़ गहरी डिस्चार्ज होने पर अक्सर एक-दो साल में बदलनी पड़ती है। इस बीच पानी डालना, टर्मिनल साफ़ करना और कम होता km झेलना पड़ता है। लिथियम बैटरी शुरू में महंगी है, पर हज़ारों चार्ज चलती है। इसलिए साल भर का खर्च देखें तो लिथियम अक्सर सस्ती पड़ती है।</p>
<p>बिजली का खर्च भी देखें। 51.2V 105Ah बैटरी को लगभग 20% से फुल करने में करीब 5 यूनिट बिजली लगती है। अगर एक यूनिट ₹8 की है, तो एक चार्ज लगभग ₹40 का पड़ता है। अपने बिल के रेट से गुणा करके अपना खर्च निकालें।</p>

<h2>बैटरी को लंबा चलाने के आसान तरीके</h2>
<ul>
<li>हमेशा बैटरी के वोल्टेज वाला लिथियम चार्जर ही लगाएं।</li>
<li>लंबी ड्राइव के बाद बैटरी को 20–30 मिनट ठंडा होने दें, फिर चार्ज करें।</li>
<li>बैटरी को 0% तक न चलाएं, 20–30% पर चार्ज कर लें।</li>
<li>गर्मी में रिक्शा छांव में खड़ा करें।</li>
<li>बारिश में चार्जिंग सॉकेट और कनेक्टर सूखे रखें।</li>
<li>रिक्शा पर तय सीमा से ज़्यादा वज़न न लादें।</li>
<li>कुछ महीनों में एक बार टर्मिनल कसवा लें।</li>
</ul>

<h2>वारंटी में क्या देखें</h2>
<p>वारंटी कार्ड और बिल संभाल कर रखें। बैटरी पर लिखा सीरियल नंबर भी नोट कर लें। पूछें कि वारंटी कितने महीने की है, किन हालात में क्लेम नहीं होगा (जैसे गलत चार्जर, पानी में डूबना, बैटरी खोलना), और क्लेम के लिए किसे फ़ोन करना है। Litpax की 51.2V ई-रिक्शा बैटरी पर 36 महीने की वारंटी है, और सर्विस के लिए 080 6985 9776 पर 24×7 फ़ोन कर सकते हैं।</p>

<h2>सस्ती बैटरी से सावधान</h2>
<p>अगर किसी बैटरी का दाम बाज़ार से बहुत कम है, तो पूछें कि सेल नए हैं या पुराने। पुराने या बिना जांचे सेल वाली बैटरी शुरू में ठीक चलती है, पर कुछ महीनों में km तेज़ी से घटने लगता है। कम दाम के चक्कर में बार-बार बैटरी बदलना ज़्यादा महंगा पड़ता है।</p>
'''
for k, v in X.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)

Y = {}
Y['e-rickshaw-lithium-battery-charger-guide'] = '''
<h2>Switching from a lead-acid charger</h2>
<p>When you move from lead-acid to lithium, the old charger has to be retired, even if it still works. A lead-acid charger for a 48V set may push the battery to the wrong voltage and keep it on float for hours. Ask the battery seller to supply or recommend a lithium charger with the same connector as the battery, and label the old one clearly so nobody uses it by mistake.</p>
<h2>When to stop and call for help</h2>
<p>Stop charging straight away and call service if the battery case feels very hot, swells, smells of burning, makes a hissing sound, or if the charger trips the house breaker. Do not open the battery or charger yourself. Litpax owners can call <strong>080 6985 9776</strong> (24×7) or send a photo or short video on WhatsApp to <strong>+91 79889 82922</strong>, and the team will guide you on the next step.</p>
'''
Y['e-rickshaw-battery-voltage-48v-51v-60v-64v'] = '''
<h2>Voltage and range: what to expect</h2>
<p>Voltage on its own does not decide how far you go. Range comes from <strong>energy</strong>, which is voltage multiplied by Ah. A 51.2V 150Ah battery (7.68 kWh) goes further than a 60V 105Ah battery, because it stores more energy, even though its voltage is lower.</p>
<p>Higher voltage helps in a different way. For the same power, a 60V system draws less current than a 51.2V system. Less current means less heat in cables and the controller, and stronger pick-up when the rickshaw is loaded. That is why loaders and vehicles on hilly routes often use 60V.</p>
<ul>
<li>Want <strong>more km</strong>? Choose more Ah at the voltage your controller supports.</li>
<li>Want <strong>more pulling power</strong>? Use a 60V controller and a 60V battery together.</li>
</ul>
<p>For typical km by battery size, see <a href="/blog/e-rickshaw-battery-price-105ah-150ah-200ah">e-rickshaw battery price and range by Ah</a>.</p>
'''
Y['which-battery-is-used-in-e-rickshaw'] = '''
<h2>Signs your current battery needs replacing</h2>
<p>Whatever battery your rickshaw has today, these signs mean it is near the end of its useful life.</p>
<ul>
<li><strong>Range has dropped</strong> by a third or more on your usual route.</li>
<li>The rickshaw <strong>cuts out on climbs</strong> or with a full load while the meter still shows charge.</li>
<li>Charging finishes much faster than before, but the charge does not last.</li>
<li>Lead-acid batteries need water more often, or one battery in the set is visibly swollen.</li>
<li>The battery case is cracked, bulging or very hot after normal use.</li>
</ul>
<p>If you see these signs, compare the cost of another lead-acid set against a lithium battery that will last much longer. And if your battery is already lithium and under warranty, call the maker before buying a new one; the fault may be a single cell group or the BMS. Read <a href="/blog/how-to-check-lithium-battery-health">how to check lithium battery health</a> for simple checks.</p>
'''
Y['e-rickshaw-battery-ki-kimat-hindi'] = '''
<h2>लेड-एसिड से लिथियम पर कैसे बदलें</h2>
<ol>
<li><strong>कंट्रोलर देखें:</strong> सीट के नीचे लगे कंट्रोलर पर वोल्टेज लिखा होता है। 48V हो तो 51.2V लिथियम बैटरी लें, 60V हो तो 60V बैटरी।</li>
<li><strong>क्षमता चुनें:</strong> रोज़ 90 km तक के लिए 105Ah, उससे ज़्यादा के लिए 150Ah।</li>
<li><strong>चार्जर बदलें:</strong> पुराना लेड-एसिड चार्जर हटा दें और बैटरी के वोल्टेज का लिथियम चार्जर लें।</li>
<li><strong>सही फिटिंग:</strong> बैटरी अच्छे से कसी हो, फ्यूज़ लगा हो और तार ढीले न हों।</li>
<li><strong>मीटर जांचें:</strong> नई बैटरी के साथ मीटर सही चार्ज दिखा रहा है या नहीं, देख लें।</li>
</ol>
<p>पुरानी लेड-एसिड बैटरी को कबाड़ में फेंकने के बजाय किसी अधिकृत बैटरी डीलर या रीसाइक्लर को दें। इसके बदले अक्सर कुछ पैसे भी मिल जाते हैं।</p>
'''
for k, v in Y.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)

Z = {
'e-rickshaw-battery-voltage-48v-51v-60v-64v': '<p>If you are still unsure which voltage your rickshaw needs, send a clear photo of the controller label and the current battery to our <a href="/contact">team</a>. We will tell you which Litpax battery matches, and whether your charger and meter need changing too.</p>',
'which-battery-is-used-in-e-rickshaw': '<p>A good rule of thumb: choose the battery by your controller voltage first, then by the distance you drive each day, and only then by price. A battery that is too small for your route wears out faster, so the cheapest option on the day is often the most expensive over time.</p>',
'e-rickshaw-battery-ki-kimat-hindi': '<p>अगर आपको समझ नहीं आ रहा कि आपके ई-रिक्शा में कौन सी बैटरी लगेगी, तो कंट्रोलर और पुरानी बैटरी के लेबल की साफ़ फोटो WhatsApp पर +91 79889 82922 भेजें। हमारी टीम बताएगी कि कौन सा वोल्टेज और कितने Ah की बैटरी सही रहेगी, और चार्जर बदलना है या नहीं। सही बैटरी चुनने से km भी अच्छा मिलता है और बैटरी भी लंबी चलती है। सस्ते दाम से ज़्यादा ज़रूरी है कि बैटरी आपके रूट और लोड के हिसाब से हो।</p>',
}
for k, v in Z.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)
B['e-rickshaw-battery-ki-kimat-hindi'] = B['e-rickshaw-battery-ki-kimat-hindi'].replace('<h2>FAQ</h2>', '<p>दाम पूछते समय हमेशा पूरी कीमत पूछें: बैटरी, चार्जर, फिटिंग और GST मिलाकर। इससे अलग-अलग दुकानों के रेट की सही तुलना हो पाती है और बाद में कोई छिपा खर्च नहीं निकलता।</p><h2>FAQ</h2>', 1)
