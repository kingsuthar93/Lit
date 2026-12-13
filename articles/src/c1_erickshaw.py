from cluster_common import *

A = []

A.append(art(
'e rickshaw battery 150ah price', 'e-rickshaw-battery-price-105ah-150ah-200ah',
'E-rickshaw battery price in India by Ah: 105Ah, 150Ah and 200Ah compared',
'E-Rickshaw Battery Price: 105Ah, 150Ah, 200Ah | Litpax',
'E-rickshaw battery price by capacity: what 105Ah, 150Ah and 200Ah lithium batteries cost in India, what you get for the money, and how to pick the right size.',
'What a 105Ah, 150Ah or 200Ah e-rickshaw battery costs in India, how far each one runs, and which size pays back fastest for your daily route.',
f'''
<p>Most e-rickshaw owners compare batteries by <strong>Ah (amp-hours)</strong>. More Ah means more stored energy, more kilometres per charge and a higher price. This guide shows typical market prices for lithium e-rickshaw batteries in India, what each size gives you, and how to choose.</p>
<h2>Typical lithium e-rickshaw battery prices</h2>
{table(['Battery','Stored energy','Typical price range (Dec 2026)','Best for'],[
['51.2V 105Ah LiFePO₄','about 5.4 kWh','₹50,000 – ₹70,000','Normal city routes, one charge a day'],
['51.2V 150Ah LiFePO₄','about 7.7 kWh','₹65,000 – ₹1,00,000','Long shifts, hilly routes, heavy loads'],
['60V 105Ah LiFePO₄','about 6.4 kWh','around ₹75,000 – ₹80,000','60V vehicles and loaders'],
['Lead-acid set (4 × 12V, 120–150Ah)','about 5.8–7.2 kWh on paper','much lower upfront','Short life; replaced often'],
])}
{PRICE_NOTE}
<h2>Why 150Ah costs more, and when it is worth it</h2>
<p>Price follows energy. A 150Ah pack holds about 45% more energy than a 105Ah pack at the same voltage, so it needs more cells, a larger case and a bigger BMS. It is worth it when:</p>
<ul>
<li>you run more than about 90–100 km a day and do not want to top up in the afternoon;</li>
<li>your route has slopes, or you often carry four passengers or goods;</li>
<li>you want the battery to work at a lower depth of discharge each day, which helps it last longer.</li>
</ul>
<p>If your daily run is shorter, a 105Ah battery usually gives the best value. You can see both sizes on the <a href="/products/electric-rikshaw-battery-51-2v">Litpax 51.2V e-rickshaw battery</a> page.</p>
<h2>What "200Ah" usually means</h2>
<p>Many 200Ah listings are <strong>lead-acid</strong> sets or 48V packs with a different cell layout. Always convert to <strong>kWh</strong> before comparing: volts × Ah ÷ 1000. A 51.2V 150Ah lithium pack (7.7 kWh) holds more usable energy than a 48V 200Ah lead-acid set, because lead-acid should only be discharged to about half.</p>
<h2>What else is in the price</h2>
<ul>
<li><strong>Cells:</strong> grade-A LiFePO₄ prismatic cells cost more than mixed or reused cells.</li>
<li><strong>BMS:</strong> a smart BMS that protects against over-charge, deep discharge, short circuit and heat.</li>
<li><strong>Charger:</strong> some prices include a matched lithium charger, some do not.</li>
<li><strong>Warranty:</strong> compare months and what is covered. Litpax 51.2V e-rickshaw batteries carry a 36-month warranty.</li>
<li><strong>Case:</strong> an IP65 case keeps out dust and rain on Indian roads.</li>
</ul>
<h2>Running cost: the number that matters</h2>
<p>A LiFePO₄ battery rated for more than 4,000 cycles at 80% depth of discharge lasts many years of daily charging. Divide the price by the number of charges it will give you and the cost per day is often lower than lead-acid, which may need replacing every year or so. Read <a href="/blog/lead-acid-vs-lithium-battery-for-e-rickshaw">lead-acid vs lithium for e-rickshaws</a> for the full comparison.</p>
{faq(('What is the price of a 150Ah e-rickshaw battery?','A 51.2V 150Ah LiFePO₄ e-rickshaw battery typically lists between about ₹65,000 and ₹1,00,000 in India (December 2026), depending on cells, BMS, charger and warranty.'),
('Is 105Ah enough for an e-rickshaw?','For most city routes of up to about 90–100 km a day, yes. Choose 150Ah for longer shifts, slopes or heavy loads.'),
('Does the price include the charger?','It depends on the seller. Always ask whether a matched lithium charger is included, because a lead-acid charger should not be used.'))}
{CTA['erick']}
''', cover='erick', category='Buying guides', also=['e rickshaw lithium battery 150ah price','e rickshaw battery price 150ah','e rickshaw lithium battery 105ah price','e rickshaw lithium battery 200ah price','150ah lithium battery e rickshaw price','toto battery price 150ah']))

A.append(art(
'e rickshaw battery capacity in km', 'e-rickshaw-battery-capacity-km-kwh',
'E-rickshaw battery capacity: kWh, km per charge and what affects range',
'E-Rickshaw Battery Capacity in km and kWh | Litpax',
'How many km does an e-rickshaw battery give per charge? Convert Ah to kWh, see typical range for 105Ah and 150Ah lithium batteries, and what cuts it.',
'Convert your e-rickshaw battery from Ah to kWh, see how many kilometres a 105Ah or 150Ah lithium battery gives, and what reduces range.',
f'''
<p>"Capacity" on an e-rickshaw battery is written in Ah, but range depends on <strong>energy in kWh</strong>. The formula is simple: <strong>kWh = volts × Ah ÷ 1000</strong>. A 51.2V 105Ah battery stores about 5.4 kWh; a 51.2V 150Ah battery stores about 7.7 kWh.</p>
<h2>Range per charge, worked out</h2>
<p>An e-rickshaw typically uses around 45–60 Wh per km, depending on load, road and driving. Using about 90% of a lithium battery's energy, the estimate is:</p>
{table(['Battery','Energy','Estimated range per charge'],[
['51.2V 105Ah LiFePO₄','5.37 kWh','about 80 – 105 km'],
['51.2V 150Ah LiFePO₄','7.68 kWh','about 115 – 150 km'],
['60V 105Ah LiFePO₄','about 6.4 kWh','about 95 – 125 km'],
['60V 150Ah LiFePO₄','about 9.1 kWh','about 135 – 180 km'],
])}
<p>These are estimates for planning. Your real range depends on the points below.</p>
<h2>What reduces range</h2>
<ul>
<li><strong>Load:</strong> four passengers or goods use more energy than an empty run.</li>
<li><strong>Slopes and bad roads:</strong> climbs and potholes take more power.</li>
<li><strong>Tyre pressure:</strong> soft tyres can cut range noticeably.</li>
<li><strong>Stop-start traffic:</strong> repeated hard starts drain the battery faster.</li>
<li><strong>Motor and controller:</strong> an old or badly matched controller wastes energy.</li>
<li><strong>Heat:</strong> very hot days and parking in the sun affect performance; see <a href="/blog/e-rickshaw-battery-summer-monsoon-care">summer and monsoon care</a>.</li>
</ul>
<h2>Capacity in kWh vs lead-acid</h2>
<p>A lead-acid set may show a similar kWh on paper, but you should only use about half of it if you want it to last. Lithium iron phosphate can be used to 80–90% every day. That is why a lithium pack with fewer Ah on the label often runs further than a lead-acid set.</p>
<h2>Choosing the right capacity</h2>
<p>Write down your longest normal day in km, add 20% for traffic and detours, then pick the battery whose range covers it. If you are between sizes, the larger one keeps daily depth of discharge lower, which helps battery life. Litpax builds <a href="/products/electric-rikshaw-battery-51-2v">51.2V</a> and <a href="/products/electric-rikshaw-battery-60v">60V</a> e-rickshaw batteries in 105Ah and 150Ah.</p>
{faq(('How many km does a 105Ah e-rickshaw battery run?','A 51.2V 105Ah lithium battery typically gives about 80–105 km per charge, depending on load, roads and driving.'),
('What is the capacity of an e-rickshaw battery in kWh?','Multiply volts by Ah and divide by 1000. A 51.2V 105Ah battery is about 5.4 kWh and a 51.2V 150Ah battery about 7.7 kWh.'),
('Why is my range lower than the label?','Heavy loads, slopes, soft tyres, stop-start traffic, heat and an ageing controller all reduce range.'))}
{CTA['erick']}
''', cover='erick', also=['e rickshaw battery capacity','e rickshaw battery capacity in kwh','e rickshaw battery range','e rickshaw battery power','e rickshaw mileage per charge','e rickshaw battery watt']))

A.append(art(
'e rickshaw battery weight', 'e-rickshaw-battery-weight-lithium-vs-lead-acid',
'E-rickshaw battery weight: lithium vs lead-acid and why it matters',
'E-Rickshaw Battery Weight in kg: Lithium vs Lead | Litpax',
'How much does an e-rickshaw battery weigh? Compare lithium and lead-acid weight in kg, and see how a lighter battery helps range, tyres and payload.',
'A lithium e-rickshaw battery weighs far less than a lead-acid set. Here is roughly how much each weighs and what that changes on the road.',
f'''
<p>Weight is one of the biggest differences between lithium and lead-acid e-rickshaw batteries. A lighter battery means the motor moves less dead weight every kilometre, which helps range, tyres and suspension.</p>
<h2>Typical weights</h2>
{table(['Battery','Typical weight','Notes'],[
['Lead-acid set, 4 × 12V (120–150Ah)','about 120 – 160 kg in total','Four separate batteries, heavy to lift'],
['51.2V 105Ah LiFePO₄ pack','roughly 40 – 50 kg','One pack, often listed around 45 kg'],
['51.2V 150Ah LiFePO₄ pack','roughly 55 – 70 kg','More cells, still far lighter than lead-acid'],
])}
<p>Exact weight depends on the case, cell type and BMS. Ask for the weight of the exact model you are buying.</p>
<h2>Why lighter is better</h2>
<ul>
<li><strong>More range:</strong> carrying 80–100 kg less means less energy per km.</li>
<li><strong>More payload:</strong> the weight you save can be passengers or goods, within the vehicle's legal limit.</li>
<li><strong>Less wear:</strong> tyres, brakes, bearings and suspension last longer.</li>
<li><strong>Easier service:</strong> one compact pack is easier to remove and check than four heavy batteries.</li>
</ul>
<h2>Weight per kWh</h2>
<p>The fairest comparison is kg per kWh of <em>usable</em> energy. Lead-acid should only be discharged to about half, so its usable energy is low for its weight. LiFePO₄ can use 80–90% daily, so it gives several times more usable energy per kilogram.</p>
<h2>Fitting a lithium pack in an old e-rickshaw</h2>
<p>Most e-rickshaws can take a lithium pack in the same battery box. Check the space, secure the pack so it cannot slide, and use a lithium charger. A 51.2V lithium pack replaces a 48V lead-acid set in most vehicles; a 60V pack needs a 60V controller. See <a href="/blog/51-2v-or-60v-which-e-rickshaw-battery">51.2V or 60V: which to choose</a>.</p>
{faq(('How heavy is an e-rickshaw lithium battery?','A 51.2V 105Ah LiFePO₄ pack usually weighs roughly 40–50 kg, compared with about 120–160 kg for a set of four lead-acid batteries.'),
('Does battery weight affect e-rickshaw mileage?','Yes. Less weight means less energy per kilometre, so a lighter lithium pack helps range.'),
('Can I put a lithium battery in the same box?','Usually yes, if it fits and is secured firmly. Always use a charger made for lithium batteries.'))}
{CTA['erick']}
''', cover='erick', also=['e rickshaw battery weight in kg','48v lithium battery weight']))

A.append(art(
'which battery is used in e rickshaw', 'which-battery-is-used-in-e-rickshaw',
'Which battery is used in an e-rickshaw? Lead-acid, LiFePO₄ and NMC explained',
'Which Battery Is Used in E-Rickshaw? Types Explained | Litpax',
'Which battery is used in an e-rickshaw: lead-acid, LiFePO4 or NMC? See voltages, how each type performs, cost per km and which one most owners choose now.',
'E-rickshaws use lead-acid or lithium batteries, mostly at 48V/51.2V or 60V. Here is how the types differ and which suits daily commercial use.',
f'''
<p>An e-rickshaw runs on a <strong>battery pack of about 48–60 volts</strong>. Older vehicles use four 12V lead-acid batteries connected together. Newer ones, and most owners replacing old batteries, now use a single lithium pack.</p>
<h2>The three types</h2>
{table(['Type','Common voltages','Daily usable energy','Life','Weight'],[
['Lead-acid (4 × 12V)','48V','about 50%','often 1–1.5 years in daily use','heaviest'],
['LiFePO₄ (lithium iron phosphate)','51.2V, 60V','80–90%','thousands of cycles','light'],
['NMC lithium-ion','48V, 60V','80–90%','fewer cycles than LiFePO₄','lightest'],
])}
<h2>Why LiFePO₄ is the usual choice now</h2>
<ul>
<li><strong>Long cycle life:</strong> Litpax e-rickshaw packs are rated above 4,000 cycles at 80% depth of discharge.</li>
<li><strong>Stable chemistry:</strong> LiFePO₄ handles heat and heavy daily use well.</li>
<li><strong>Flat voltage:</strong> the rickshaw keeps its pickup until the battery is nearly empty.</li>
<li><strong>Fast charging:</strong> it accepts charge faster than lead-acid. See <a href="/blog/e-rickshaw-battery-charging-time">e-rickshaw battery charging time</a>.</li>
</ul>
<p>NMC is lighter and more compact, which is why it suits two-wheelers. For a commercial three-wheeler charged every day, LiFePO₄ usually gives the lowest cost per km.</p>
<h2>Which voltage does your e-rickshaw need?</h2>
<p>Check the controller label or the old battery set. Four 12V batteries mean a 48V system, which a <a href="/products/electric-rikshaw-battery-51-2v">51.2V LiFePO₄ pack</a> replaces. Five 12V batteries mean a 60V system, which needs a <a href="/products/electric-rikshaw-battery-60v">60V pack</a>. More on this in <a href="/blog/e-rickshaw-battery-voltage-48v-51v-60v-64v">e-rickshaw battery voltage explained</a>.</p>
<h2>Is lead-acid still worth it?</h2>
<p>Lead-acid costs less to buy, so it can make sense for a vehicle that runs only a few hours a day. For full-day commercial use, the lithium battery's longer life and lower weight usually win over a few years.</p>
{faq(('Which battery is best for an e-rickshaw?','For daily commercial use, a LiFePO₄ lithium battery is usually the best choice because of its long cycle life, stable chemistry and light weight.'),
('Is an e-rickshaw battery 48V or 60V?','Most e-rickshaws run on 48V (replaced by a 51.2V lithium pack); some high-power models and loaders use 60V.'),
('Can I change lead-acid to lithium in my e-rickshaw?','Yes, in most cases. Match the voltage to your controller and use a lithium charger.'))}
{CTA['erick']}
''', cover='3w', also=['e rickshaw lithium battery kitne volt ki hoti hai','battery in e rickshaw','e rickshaw battery lithium','lithium ion battery for e rickshaw','lithium battery for e rickshaw','lithium battery e rickshaw']))

A.append(art(
'best battery for e rickshaw', 'best-battery-for-e-rickshaw-how-to-choose',
'Best battery for e-rickshaw: a 7-point checklist before you buy',
'Best Battery for E-Rickshaw: 7-Point Checklist | Litpax',
'How to choose the best e-rickshaw battery: chemistry, voltage, Ah, BMS, IP rating, charger and warranty. A simple checklist to avoid costly mistakes.',
'The best e-rickshaw battery is the one that matches your vehicle and route, with proper cells, BMS and warranty. Use this checklist before you pay.',
f'''
<p>There is no single best e-rickshaw battery for everyone. The best one matches your vehicle's voltage, your daily kilometres and your budget, and is built well enough to last. Use these seven checks.</p>
<h2>The checklist</h2>
<ol>
<li><strong>Chemistry:</strong> LiFePO₄ for daily commercial use. Ask for it in writing.</li>
<li><strong>Voltage:</strong> 51.2V for 48V vehicles, 60V for 60V controllers. A mismatch can damage the controller.</li>
<li><strong>Capacity:</strong> 105Ah for most city routes, 150Ah for long shifts or slopes. See <a href="/blog/e-rickshaw-battery-capacity-km-kwh">capacity in km and kWh</a>.</li>
<li><strong>Cycle life:</strong> ask for the rated cycles and at what depth of discharge. Litpax e-rickshaw packs are rated above 4,000 cycles at 80% DOD.</li>
<li><strong>BMS:</strong> it should protect against over-charge, deep discharge, over-current, short circuit and heat. A smart BMS lets you see the battery's state.</li>
<li><strong>Protection rating:</strong> an IP65 case keeps out dust and water from rain and washing.</li>
<li><strong>Warranty and service:</strong> how many months, what is covered, and who you call. Litpax offers 36 months on 51.2V e-rickshaw batteries and a 24×7 <a href="/service">service helpline</a>.</li>
</ol>
<h2>Questions to ask the seller</h2>
{table(['Ask','Good answer'],[
['Which cells are inside?','New, graded LiFePO₄ prismatic cells'],
['Is a lithium charger included?','Yes, matched to the pack voltage'],
['What does the warranty cover?','Capacity and defects, with a clear claim process'],
['Who services it near me?','A named dealer or a factory helpline'],
['Is there a battery meter or app?','SOC display or app on compatible packs'],
])}
<h2>Red flags</h2>
<ul>
<li>A price far below the market range for the same voltage and Ah.</li>
<li>No written chemistry, cycle rating or warranty terms.</li>
<li>"Fits any rickshaw" without asking your controller voltage.</li>
<li>No charger, or advice to keep using a lead-acid charger.</li>
</ul>
<p>For prices by size, read <a href="/blog/e-rickshaw-battery-price-105ah-150ah-200ah">e-rickshaw battery price by Ah</a>.</p>
{faq(('Which company battery is best for e-rickshaw?','Choose a maker that states cell chemistry, cycle life, BMS features and warranty in writing, and has service near you. Compare those, not only the price.'),
('Is lithium better than lead-acid for e-rickshaw?','For daily use, usually yes: it lasts many more cycles, weighs far less and can use more of its stored energy.'),
('Which Ah is best for e-rickshaw?','105Ah suits most city routes; 150Ah suits long shifts, hills and heavy loads.'))}
{CTA['erick']}
''', cover='3w', category='Buying guides', also=['best e rickshaw battery','e rickshaw best battery','best lithium battery for e rickshaw','best battery for auto rickshaw']))

A.append(art(
'e rickshaw battery charger lithium', 'e-rickshaw-lithium-battery-charger-guide',
'E-rickshaw lithium battery charger: voltage, current and charging time',
'E-Rickshaw Lithium Battery Charger Guide | Litpax',
'Which charger does a lithium e-rickshaw battery need? Charge voltage for 51.2V and 60V packs, charger current, charging time and why a lead-acid charger is risky.',
'A lithium e-rickshaw battery needs a charger made for its chemistry and voltage. Here are the numbers to check and how long charging takes.',
f'''
<p>A lithium e-rickshaw battery is only as good as its charger. The wrong charger can stop short of a full charge, or push the voltage too high and trip the BMS every day.</p>
<h2>Charge voltage by pack</h2>
{table(['Battery','Cells','Full charge voltage'],[
['51.2V LiFePO₄','16 cells in series (16S)','about 58.4V (3.65V per cell)'],
['60V LiFePO₄','19S','about 69.35V'],
['48V lead-acid set (for comparison)','4 × 12V','different charge profile'],
])}
<p>Litpax lists 69.35V as the charge voltage for its 60V e-rickshaw battery. Always use the voltage given for your exact pack.</p>
<h2>Charger current and charging time</h2>
<p>Charging time is roughly <strong>Ah ÷ charger amps</strong>, plus a little at the end for balancing.</p>
{table(['Battery','15A charger','20A charger','30A charger'],[
['105Ah','about 7 hours','about 5–6 hours','about 3.5–4 hours'],
['150Ah','about 10 hours','about 7.5–8 hours','about 5–5.5 hours'],
])}
<p>Times are from empty; most days you start from partly charged. More in <a href="/blog/e-rickshaw-battery-charging-time">e-rickshaw battery charging time</a>.</p>
<h2>Why not use the old lead-acid charger?</h2>
<ul>
<li>Its voltage and charge stages are made for lead-acid, not lithium.</li>
<li>It may never fully charge the lithium pack, or it may over-charge it and trigger the BMS.</li>
<li>Repeated stress shortens battery life and can void the warranty.</li>
</ul>
<h2>Good charging habits</h2>
<ul>
<li>Charge in a dry, shaded, ventilated place.</li>
<li>Let a hot battery cool for a while after a long run before charging.</li>
<li>Check the charger cable and connector for damage or loose pins.</li>
<li>Top up whenever convenient; lithium does not need a full discharge first.</li>
</ul>
{faq(('Can I use a lead-acid charger for a lithium e-rickshaw battery?','No. Use a charger made for lithium at your pack\'s voltage. A lead-acid charger can under-charge or over-charge the battery.'),
('How long does a 105Ah e-rickshaw battery take to charge?','About 5–6 hours from empty with a 20A charger, less with a higher-current charger or when partly charged.'),
('What is the charging voltage of a 51.2V lithium battery?','About 58.4V for a 16-cell LiFePO₄ pack (3.65V per cell).'))}
{CTA['erick']}
''', cover='erick', also=['e rickshaw battery charger','e rickshaw battery charger price','e rickshaw lithium battery charger price','lithium battery charger','60v lithium battery charger']))

A.append(art(
'e rickshaw battery meter', 'e-rickshaw-battery-meter-soc-and-check-app',
'E-rickshaw battery meter and check app: how to read battery charge correctly',
'E-Rickshaw Battery Meter & Check App Explained | Litpax',
'How to read an e-rickshaw battery meter: voltage vs percentage, why lithium meters differ from lead-acid, and how a battery app and smart BMS help.',
'Your e-rickshaw meter shows how much charge is left, but lithium and lead-acid read differently. Here is how to read it and when an app helps.',
f'''
<p>An e-rickshaw battery meter tells you how much charge is left so you do not get stuck mid-route. With a lithium battery, the meter needs to be set up for lithium, or it can mislead you.</p>
<h2>Voltage meter vs percentage (SOC) meter</h2>
<ul>
<li><strong>Voltage meter:</strong> shows pack volts. Fine for lead-acid, whose voltage falls steadily.</li>
<li><strong>SOC meter:</strong> shows state of charge in % using the BMS. Better for lithium.</li>
</ul>
<p>LiFePO₄ holds an almost flat voltage for most of its charge, then drops near the end. A simple voltage meter can show "full" for a long time and then fall quickly. That is normal for the chemistry.</p>
<h2>Approximate resting voltage of a 51.2V LiFePO₄ pack</h2>
{table(['Charge left','Pack voltage at rest (approx.)'],[
['100%','about 54.4V'],['70%','about 52.8V'],['40%','about 52.2V'],['20%','about 51.2V'],['10%','about 48V'],['Empty (BMS cut-off)','about 40–44V'],
])}
<p>Values vary by cell and temperature, and voltage reads lower while driving. Use them only as a rough guide.</p>
<h2>Battery check apps</h2>
<p>A smart BMS can send the battery's state to an app: charge %, voltage, temperature and alarms. On compatible packs, the <strong>Litpax Connect app</strong> shows this, and our service team can use the same readings to help you over the phone.</p>
<h2>When the meter seems wrong</h2>
<ul>
<li>After fitting lithium, ask the dealer to set or replace the meter for lithium.</li>
<li>Fully charge once so the BMS can re-calibrate its percentage.</li>
<li>If range drops suddenly, call <a href="/service">Litpax service</a> before driving further.</li>
</ul>
{faq(('Why does my lithium e-rickshaw meter stay full then drop fast?','LiFePO₄ voltage is flat for most of its charge. A voltage meter cannot show the change until near the end. An SOC meter or app is more accurate.'),
('Is there an app to check e-rickshaw battery health?','Some smart lithium packs have one. Compatible Litpax packs work with the Litpax Connect app.'),
('What voltage is a full 51.2V lithium battery?','About 58.4V on charge and around 54V at rest after charging.'))}
{CTA['erick']}
''', cover='erick', also=['e rickshaw lithium battery meter','e rickshaw battery check app','e rickshaw battery off app','e rickshaw lithium battery meter price','e rickshaw battery meter price']))

A.append(art(
'e rickshaw battery warranty', 'e-rickshaw-battery-warranty-what-is-covered',
'E-rickshaw battery warranty: what is covered and how to claim',
'E-Rickshaw Battery Warranty: Cover & Claims | Litpax',
'What an e-rickshaw battery warranty covers, what voids it, how lithium and lead-acid warranties compare, and the documents you need to claim quickly.',
'A battery warranty is only useful if you know what it covers and how to claim. Here is what to check before buying and what to keep ready.',
f'''
<p>An e-rickshaw battery is a big purchase, so the warranty matters as much as the price. Lithium batteries usually carry longer warranties than lead-acid, but the details differ between sellers.</p>
<h2>What to check before you buy</h2>
{table(['Check','Why it matters'],[
['Length in months','Litpax 51.2V e-rickshaw batteries: 36 months'],
['What is covered','Defects and loss of capacity beyond a stated level'],
['Replacement or repair','Whether a faulty pack is repaired, replaced or pro-rated'],
['Where you claim','Dealer, factory helpline or both'],
['What voids it','Opening the pack, wrong charger, water damage, overloading'],
])}
<h2>Common reasons claims are refused</h2>
<ul>
<li>The pack was opened or the BMS was bypassed.</li>
<li>A lead-acid or wrong-voltage charger was used.</li>
<li>Physical damage, accident or water entry beyond the pack's rating.</li>
<li>The serial number label is missing or damaged.</li>
</ul>
<h2>How to claim with Litpax</h2>
<ol>
<li>Call the 24×7 helpline or WhatsApp the service number shown on the <a href="/service">service page</a>.</li>
<li>Share the serial number, invoice or purchase date, dealer name and a photo or video of the problem.</li>
<li>Our technician checks the problem with you on the phone, using app readings on compatible packs.</li>
<li>If covered, we arrange repair or replacement through your dealer or our Sirsa service centre.</li>
</ol>
<h2>Keep these safe</h2>
<ul><li>The invoice and warranty card</li><li>A photo of the serial number label</li><li>The charger that came with the battery</li></ul>
{faq(('How many years warranty does an e-rickshaw lithium battery have?','It varies by brand. Litpax 51.2V e-rickshaw batteries carry a 36-month warranty.'),
('Does using a different charger void the warranty?','Using the wrong type or voltage of charger is a common reason claims are refused. Use the matched lithium charger.'),
('Can I claim directly with the company?','With Litpax, yes: call the helpline even if you bought from a dealer.'))}
{CTA['svc']}
''', cover='erick', also=['e rickshaw lithium battery warranty','electric scooter battery warranty','lithium battery warranty','48v lithium battery warranty']))

A.append(art(
'e loader battery', 'e-loader-lithium-battery-guide',
'E-loader battery guide: choosing a lithium battery for cargo three-wheelers',
'E-Loader Lithium Battery: Voltage, Ah & Range | Litpax',
'Choosing a lithium battery for an e-loader: 51.2V or 60V, 105Ah or 150Ah, range with load, charging between trips and what a heavy-duty BMS needs.',
'Cargo e-loaders work harder than passenger e-rickshaws. Here is how to size a lithium battery for heavy loads and long days.',
f'''
<p>An e-loader carries goods, gas cylinders, vegetables or parcels, often all day. Heavy loads pull more current, so the battery needs enough capacity and a BMS that can handle it.</p>
<h2>Voltage and capacity for loaders</h2>
{table(['Use','Suggested battery','Why'],[
['Light loads, city deliveries','51.2V 105Ah LiFePO₄','Good value for shorter days'],
['Heavy loads, long days','51.2V 150Ah LiFePO₄','More energy, lower daily depth of discharge'],
['60V loader controllers','60V 105Ah or 150Ah LiFePO₄','More power for pulling and slopes'],
])}
<p>Litpax builds the <a href="/products/electric-rikshaw-battery-60v">60V e-rickshaw battery</a> for high-power e-rickshaws and loaders, with IP65 protection and a smart BMS.</p>
<h2>Range with a load</h2>
<p>A loaded vehicle can use 20–40% more energy per km than an empty one. Plan with the lower end of the range figures in <a href="/blog/e-rickshaw-battery-capacity-km-kwh">e-rickshaw battery capacity</a>, or choose 150Ah.</p>
<h2>What a loader battery needs</h2>
<ul>
<li><strong>High continuous current</strong> without the BMS cutting off on climbs.</li>
<li><strong>Strong case and mounting</strong> to handle vibration on rough roads.</li>
<li><strong>IP65 protection</strong> for rain and washing.</li>
<li><strong>Opportunity charging:</strong> LiFePO₄ can be topped up during lunch or between trips.</li>
</ul>
<h2>Running cost</h2>
<p>Loaders run more hours than most passenger rickshaws, so long cycle life matters even more. A battery rated above 4,000 cycles at 80% DOD spreads its cost over many years of work.</p>
{faq(('Which battery is best for an e-loader?','A LiFePO₄ battery, 51.2V or 60V depending on the controller, with 150Ah for heavy daily loads.'),
('Can I charge an e-loader battery during the day?','Yes. Lithium can be topped up between trips without harm.'),
('Does load reduce e-loader battery range?','Yes, often by 20–40% compared with running empty.'))}
{CTA['erick']}
''', cover='erick60', also=['lithium battery for loader','e loader lithium battery','battery for loader e rickshaw']))

A.append(art(
'e rickshaw battery in summer heat', 'e-rickshaw-battery-summer-monsoon-care',
'E-rickshaw battery care in summer and monsoon',
'E-Rickshaw Battery Care in Summer & Monsoon | Litpax',
'How to protect an e-rickshaw lithium battery in Indian summer heat and monsoon rain: parking, charging, water, cables and the signs that need a service check.',
'Heat and rain are the two biggest stresses for e-rickshaw batteries in India. Simple habits keep a lithium battery healthy through both.',
f'''
<p>Indian summers and monsoons are hard on batteries. Lithium iron phosphate handles heat better than many chemistries, but a few habits make a real difference to how long it lasts.</p>
<h2>Summer: keep it cool</h2>
<ul>
<li>Park in shade whenever you can, especially at midday.</li>
<li>After a long hot run, let the battery cool before charging.</li>
<li>Charge in a ventilated place, not a closed tin shed in the sun.</li>
<li>Do not cover the battery box with plastic or sacks that trap heat.</li>
<li>If the BMS cuts power on a very hot day, stop, let it cool and call service if it repeats.</li>
</ul>
<h2>Monsoon: keep water out</h2>
<ul>
<li>Litpax e-rickshaw packs have an <strong>IP65</strong> case against dust and water jets, but do not drive through deep standing water.</li>
<li>Check the battery box drain holes so water does not collect.</li>
<li>Keep the charger and its socket dry; never charge in the rain.</li>
<li>Look for corrosion on terminals and connectors after heavy rain.</li>
</ul>
<h2>Every week, all year</h2>
{table(['Check','What to look for'],[
['Cables and connectors','Loose, burnt or green-corroded terminals'],
['Battery case','Cracks, swelling or a new smell'],
['Mounting','Pack should not slide or rattle'],
['Range','A sudden drop is worth a call to service'],
])}
<h2>When to call service</h2>
<p>Call the <a href="/service">Litpax helpline</a> straight away if the battery is swollen, very hot, smells of burning or leaks. Stop using it and keep people away.</p>
{faq(('Does heat damage e-rickshaw batteries?','High heat speeds up ageing. Parking in shade and cooling before charging help a lot.'),
('Can I wash my e-rickshaw with the lithium battery inside?','An IP65 pack resists water jets, but avoid pointing a pressure washer at the connectors and never submerge it.'),
('What should I do if the battery gets very hot?','Stop, switch off, let it cool, and call service if it happens again.'))}
{CTA['svc']}
''', cover='erick', also=['e rickshaw battery in summer','how to increase e rickshaw battery life']))

A.append(art(
'e rickshaw battery shop near me', 'e-rickshaw-lithium-battery-dealers-near-me',
'Finding an e-rickshaw lithium battery dealer near you: what to ask',
'E-Rickshaw Lithium Battery Dealers Near Me | Litpax',
'Looking for an e-rickshaw lithium battery shop near you? How to check a dealer, what to ask before buying, and how to reach Litpax dealers across India.',
'A good local dealer fits the battery properly and helps with service. Here is how to find one and what to check before you buy.',
f'''
<p>Searching "e-rickshaw battery shop near me" gives many results. A good dealer does more than sell: they check your controller, fit the pack safely, set up the charger and help when you need service.</p>
<h2>What a good dealer does</h2>
<ul>
<li>Asks your vehicle model, controller voltage and daily kilometres.</li>
<li>Shows the battery's chemistry, cycle rating and warranty in writing.</li>
<li>Supplies a matched lithium charger and explains charging.</li>
<li>Secures the pack and checks the meter after fitting.</li>
<li>Knows how to raise a warranty claim with the maker.</li>
</ul>
<h2>Questions to ask</h2>
{table(['Question','Why'],[
['Is this LiFePO₄?','Best for daily commercial use'],
['51.2V or 60V for my rickshaw?','Must match the controller'],
['Is the charger included?','Lead-acid chargers are not suitable'],
['Who handles warranty?','You want a clear, quick process'],
['Do you keep spares?','Less downtime if something fails'],
])}
<h2>Buying a Litpax battery near you</h2>
<p>Litpax supplies e-rickshaw batteries through dealers and brand partners across 28 states. Check the <a href="/dealers">dealers page</a>, or <a href="/contact">send an enquiry</a> with your city and we will connect you to the nearest dealer or supply directly.</p>
<h2>Are you a shop owner?</h2>
<p>If you sell e-rickshaw parts or batteries, you can <a href="/dealers">apply to become a Litpax dealer</a> for dealer pricing and factory warranty support.</p>
{faq(('Where can I buy an e-rickshaw lithium battery near me?','Ask local e-rickshaw dealers for LiFePO₄ packs, or contact Litpax with your city to find the nearest dealer.'),
('Should I buy from a dealer or directly?','A local dealer makes fitting and service easier. Litpax supports both.'),
('What documents should I get?','An invoice, a warranty card and a note of the serial number.'))}
{CTA['dealer']}
''', cover='3w', category='Buying guides', also=['e rickshaw lithium battery dealers near me','e rickshaw battery dealer haryana','lithium battery shop near me','e rickshaw battery shop near me']))

A.append(art(
'ई रिक्शा बैटरी की कीमत', 'e-rickshaw-battery-ki-kimat-hindi',
'ई-रिक्शा बैटरी की कीमत: 105Ah, 150Ah लिथियम बैटरी कितने की आती है',
'ई-रिक्शा बैटरी की कीमत 2026: लिथियम 105Ah, 150Ah | Litpax',
'ई-रिक्शा लिथियम बैटरी की कीमत क्या है? 105Ah और 150Ah बैटरी के आम दाम, कितना चलती है, और खरीदने से पहले क्या देखें, आसान भाषा में।',
'ई-रिक्शा की लिथियम बैटरी के आम दाम, कौन सा साइज आपके लिए सही है और खरीदने से पहले किन बातों को जांचें।',
f'''
<p>ई-रिक्शा की बैटरी खरीदने से पहले सबसे पहला सवाल होता है: <strong>कितने की आती है?</strong> नीचे भारत में दिसंबर 2026 के आम बाज़ार दाम दिए हैं। ये अंदाज़े हैं, असली दाम ब्रांड, सेल और वारंटी पर निर्भर करता है।</p>
<h2>लिथियम ई-रिक्शा बैटरी के आम दाम</h2>
{table(['बैटरी','ऊर्जा','आम दाम (दिसंबर 2026)'],[
['51.2V 105Ah LiFePO₄','लगभग 5.4 kWh','₹50,000 – ₹70,000'],
['51.2V 150Ah LiFePO₄','लगभग 7.7 kWh','₹65,000 – ₹1,00,000'],
['60V 105Ah LiFePO₄','लगभग 6.4 kWh','लगभग ₹75,000 – ₹80,000'],
])}
<p><em>ये दाम बाज़ार की आम लिस्टिंग हैं, Litpax का रेट नहीं। आज का Litpax दाम जानने के लिए <a href="/contact">पूछताछ भेजें</a> या ऊपर दिए नंबर पर कॉल करें।</em></p>
<h2>कौन सा साइज लें?</h2>
<ul>
<li><strong>105Ah:</strong> शहर में रोज़ लगभग 80–100 किमी चलाने वालों के लिए।</li>
<li><strong>150Ah:</strong> लंबी शिफ्ट, चढ़ाई या भारी सवारी/सामान के लिए।</li>
</ul>
<h2>दाम में क्या-क्या देखें</h2>
<ul>
<li><strong>केमिस्ट्री:</strong> LiFePO₄ हो, यह लिखित में लें।</li>
<li><strong>चार्जर:</strong> लिथियम चार्जर साथ है या नहीं। पुराना लेड-एसिड चार्जर न चलाएं।</li>
<li><strong>BMS:</strong> ओवर-चार्ज, गहरे डिस्चार्ज और गर्मी से सुरक्षा।</li>
<li><strong>वारंटी:</strong> कितने महीने और क्लेम कहां करें। Litpax 51.2V ई-रिक्शा बैटरी पर 36 महीने की वारंटी है।</li>
</ul>
<h2>लेड-एसिड से सस्ता कैसे पड़ता है?</h2>
<p>लिथियम बैटरी पहले महंगी लगती है, पर यह हज़ारों बार चार्ज होती है, वज़न कम है और रोज़ ज़्यादा ऊर्जा देती है। कुछ सालों में प्रति किलोमीटर खर्च अक्सर लेड-एसिड से कम आता है।</p>
{faq(('ई-रिक्शा की लिथियम बैटरी कितने की आती है?','51.2V 105Ah लिथियम बैटरी आमतौर पर ₹50,000 से ₹70,000 के बीच मिलती है (दिसंबर 2026)।'),
('150Ah ई-रिक्शा बैटरी की कीमत क्या है?','51.2V 150Ah LiFePO₄ बैटरी आमतौर पर ₹65,000 से ₹1,00,000 के बीच होती है।'),
('क्या चार्जर दाम में शामिल होता है?','यह विक्रेता पर निर्भर है। खरीदने से पहले ज़रूर पूछें।'))}
<p>Litpax की <a href="/products/3-wheeler">ई-रिक्शा बैटरी रेंज</a> देखें या <a href="/contact">दाम पूछें</a>।</p>
''', cover='erick', category='हिंदी गाइड', language='hi', also=['e rickshaw battery ki kimat kya hai','e rickshaw lithium battery ka price','e rickshaw lithium battery kitne ki hai','लिथियम बैटरी ई रिक्शा कीमत','ई रिक्शा बैटरी']))

A.append(art(
'ई रिक्शा बैटरी कितने किलोमीटर चलती है', 'e-rickshaw-battery-kitne-km-chalti-hai',
'ई-रिक्शा बैटरी एक चार्ज में कितने किलोमीटर चलती है?',
'ई-रिक्शा बैटरी कितने km चलती है? 105Ah, 150Ah | Litpax',
'ई-रिक्शा की लिथियम बैटरी एक चार्ज में कितने किलोमीटर चलती है? 105Ah और 150Ah का अंदाज़ा, रेंज कम होने के कारण और बैटरी की उम्र कैसे बढ़ाएं।',
'105Ah और 150Ah लिथियम ई-रिक्शा बैटरी एक चार्ज में लगभग कितना चलती है और रेंज किन बातों से घटती है।',
f'''
<p>ई-रिक्शा चालकों का सबसे आम सवाल: <strong>एक बार चार्ज करने पर बैटरी कितने किलोमीटर चलेगी?</strong> जवाब बैटरी की ऊर्जा (kWh), सवारी, सड़क और चलाने के तरीके पर निर्भर करता है।</p>
<h2>अंदाज़न रेंज</h2>
{table(['बैटरी','ऊर्जा','एक चार्ज में अंदाज़न'],[
['51.2V 105Ah लिथियम','5.37 kWh','लगभग 80 – 105 किमी'],
['51.2V 150Ah लिथियम','7.68 kWh','लगभग 115 – 150 किमी'],
['60V 105Ah लिथियम','लगभग 6.4 kWh','लगभग 95 – 125 किमी'],
])}
<p>यह अंदाज़ा लगभग 45–60 Wh प्रति किमी खर्च मानकर है। असली रेंज अलग हो सकती है।</p>
<h2>रेंज कम क्यों होती है?</h2>
<ul>
<li>चार सवारी या भारी सामान</li>
<li>चढ़ाई और खराब सड़क</li>
<li>टायरों में कम हवा</li>
<li>बार-बार तेज़ झटके से चलाना</li>
<li>पुराना या ठीक से मैच न हुआ कंट्रोलर</li>
<li>बहुत ज़्यादा गर्मी</li>
</ul>
<h2>बैटरी कितने साल चलती है?</h2>
<p>Litpax ई-रिक्शा बैटरी 80% डिस्चार्ज पर 4,000 से ज़्यादा साइकिल के लिए रेटेड है। रोज़ एक बार चार्ज करने पर यह कई साल चल सकती है, अगर सही चार्जर और देखभाल हो। ज़्यादा जानकारी: <a href="/blog/e-rickshaw-lithium-battery-life">ई-रिक्शा बैटरी लाइफ</a>।</p>
<h2>रेंज बढ़ाने के आसान तरीके</h2>
<ul><li>टायर प्रेशर हर हफ्ते जांचें</li><li>धीरे-धीरे स्पीड बढ़ाएं</li><li>छांव में खड़ा करें</li><li>सिर्फ लिथियम चार्जर इस्तेमाल करें</li></ul>
{faq(('105Ah बैटरी कितने किलोमीटर चलती है?','51.2V 105Ah लिथियम बैटरी आमतौर पर एक चार्ज में लगभग 80–105 किमी चलती है।'),
('150Ah बैटरी कितने किलोमीटर चलती है?','51.2V 150Ah लिथियम बैटरी लगभग 115–150 किमी चल सकती है।'),
('रेंज अचानक कम हो जाए तो क्या करें?','टायर और कनेक्शन जांचें, फिर Litpax सर्विस हेल्पलाइन पर कॉल करें।'))}
<p>Litpax की <a href="/products/3-wheeler">ई-रिक्शा बैटरी</a> देखें या <a href="/service">सर्विस टीम</a> से बात करें।</p>
''', cover='erick', category='हिंदी गाइड', language='hi', also=['e rickshaw battery kitni hoti hai','ई रिक्शा बैटरी कितने दिन चलती है','lithium battery kitne kilometre chalti hai']))

A.append(art(
'e rickshaw lithium battery 48 volt price', 'e-rickshaw-battery-voltage-48v-51v-60v-64v',
'E-rickshaw battery voltage explained: 48V, 51.2V, 60V and 64V',
'E-Rickshaw Battery Voltage: 48V vs 51.2V vs 60V | Litpax',
'48V, 51.2V, 60V or 64V? What e-rickshaw battery voltages mean, which one your controller needs, and how voltage changes power, range and price.',
'E-rickshaw batteries are sold as 48V, 51.2V, 60V and 64V. Here is what the numbers mean and how to pick the one your rickshaw needs.',
f'''
<p>E-rickshaw battery listings show many voltages. They are not interchangeable: the battery must match what your <strong>controller</strong> is built for.</p>
<h2>What each voltage means</h2>
{table(['Label','What it usually is','Used with'],[
['48V','4 × 12V lead-acid, or an NMC/LFP pack rated 48V','48V controllers'],
['51.2V','16-cell LiFePO₄ pack (16 × 3.2V)','48V controllers, the lithium replacement for 48V lead-acid'],
['60V','5 × 12V lead-acid, or a 19-cell LiFePO₄ pack','60V controllers, high-power rickshaws and loaders'],
['64V','a 20-cell LiFePO₄ pack (20 × 3.2V)','controllers rated for it'],
])}
<p>A LiFePO₄ cell is 3.2V nominal, so lithium packs show "odd" numbers like 51.2V. A 51.2V lithium pack works with most 48V systems because their voltage ranges overlap.</p>
<h2>Higher voltage: what changes</h2>
<ul>
<li><strong>More power</strong> for slopes and loads, at the same current.</li>
<li><strong>More energy</strong> at the same Ah, so more range.</li>
<li><strong>Higher price</strong>, because there are more cells.</li>
<li><strong>Needs a matching controller</strong>, otherwise it can damage it.</li>
</ul>
<h2>How to check your rickshaw</h2>
<ol><li>Read the controller label (48V or 60V).</li><li>Count the 12V batteries in the old set: four = 48V, five = 60V.</li><li>Ask your dealer before switching voltage.</li></ol>
<p>Litpax builds <a href="/products/electric-rikshaw-battery-51-2v">51.2V</a> and <a href="/products/electric-rikshaw-battery-60v">60V</a> e-rickshaw batteries. Compare them in <a href="/blog/51-2v-or-60v-which-e-rickshaw-battery">51.2V or 60V: which to choose</a>.</p>
{faq(('Can I use a 51.2V battery in a 48V e-rickshaw?','In most cases yes. A 51.2V LiFePO₄ pack is the usual lithium replacement for a 48V lead-acid set. Check with your dealer.'),
('Can I fit a 60V battery in a 48V rickshaw?','Not without a 60V controller and a check of the motor. Never change voltage without professional advice.'),
('Why do lithium e-rickshaw batteries say 51.2V?','Each LiFePO₄ cell is 3.2V, and 16 cells in series make 51.2V.'))}
{CTA['erick']}
''', cover='erick60', also=['e rickshaw lithium battery 48 v','e rickshaw lithium battery 60 v','e rickshaw lithium battery 51 v','e rickshaw lithium battery 64 volt price','e rickshaw lithium battery 60 volt price','60v lithium battery e rickshaw']))
