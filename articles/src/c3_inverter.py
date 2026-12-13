from cluster_common import *

A = []

def bt(v, ah, loads, f=0.8):
    wh = v * ah * f
    return [[f'{w} W', f'about {wh / w:.1f} hours'] for w in loads]

A.append(art(
'lithium battery 200ah price', 'lithium-battery-200ah-price-india',
'Lithium battery 200Ah price in India: 12.8V vs 25.6V and what you get',
'Lithium Battery 200Ah Price in India (12.8V, 25.6V) | Litpax',
'What does a 200Ah lithium battery cost in India? Typical prices for 12.8V and 25.6V 200Ah LiFePO4, energy in kWh, backup time and how it compares with tubular.',
'200Ah lithium batteries cost very different amounts depending on voltage. Here is what each holds, what it runs and typical prices.',
f'''
<p>"200Ah" alone does not tell you how much energy a battery holds. A <strong>12.8V 200Ah</strong> battery stores about 2.56 kWh; a <strong>25.6V 200Ah</strong> battery stores about 5.12 kWh, twice as much. That is why their prices differ so much.</p>
<h2>Typical prices</h2>
{table(['Battery','Energy','Typical price range (Dec 2026)','Fits'],[
['12.8V 200Ah LiFePO₄','2.56 kWh','₹35,000 – ₹85,000','12V inverters (one battery)'],
['25.6V 200Ah LiFePO₄','5.12 kWh','₹45,000 – ₹62,000 and up','24V inverters (replaces two 12V batteries)'],
['12V 200Ah tubular (for comparison)','2.4 kWh, about half usable','₹18,000 – ₹26,000','12V inverters'],
])}
{PRICE_NOTE}
<h2>What a 200Ah lithium battery runs</h2>
<p>Backup hours ≈ battery Wh × 0.8 ÷ load in watts (allowing for usable depth and inverter losses).</p>
{table(['Load','12.8V 200Ah','25.6V 200Ah'],[
['300 W (fans, lights, TV)','about 6.8 h','about 13.6 h'],
['500 W','about 4.1 h','about 8.2 h'],
['800 W','about 2.6 h','about 5.1 h'],
])}
<h2>12.8V or 25.6V?</h2>
<ul>
<li>Choose <a href="/products/inverter-battery-12-8v">12.8V</a> if your inverter uses one 12V battery.</li>
<li>Choose <a href="/products/inverter-battery-25-6v">25.6V</a> if your inverter uses two 12V batteries (a 24V system). Litpax 25.6V comes in 100, 150, 200 and 300Ah, with 95% usable depth.</li>
</ul>
<h2>Is lithium worth it over tubular?</h2>
<p>A tubular battery costs less upfront but should only be used to about half its capacity and needs water top-ups. A LiFePO₄ battery uses far more of its capacity, needs no maintenance, charges faster and is rated for thousands of cycles (3,000 for Litpax 12.8V). See <a href="/blog/tubular-vs-lithium-inverter-battery">tubular vs lithium</a>.</p>
{faq(('What is the price of a 200Ah lithium battery?','A 12.8V 200Ah LiFePO₄ battery typically lists around ₹35,000–₹85,000, and a 25.6V 200Ah around ₹45,000–₹62,000 and up (December 2026).'),
('How long will a 200Ah lithium battery last on a 500W load?','About 4 hours at 12.8V and about 8 hours at 25.6V.'),
('Can a 200Ah lithium battery replace two 150Ah tubular batteries?','A 25.6V lithium battery replaces two 12V batteries in a 24V inverter; size it by the backup you need.'))}
{CTA['inv']}
''', cover='inv25', category='Buying guides', also=['lithium battery price 200ah','lithium battery 200ah','lithium battery for inverter 200ah price','lithium ion battery for inverter 200ah','200ah lithium battery','lithium battery for home inverter 200ah','lithium battery for home 200ah','12v lithium battery 200ah','lifepo4 battery 12v 200ah']))

A.append(art(
'lithium battery for inverter 150ah price', 'lithium-battery-150ah-for-inverter-price',
'150Ah lithium battery for inverter: price, backup time and sizing',
'150Ah Lithium Inverter Battery: Price & Backup | Litpax',
'150Ah lithium battery for a home inverter: typical price in India, backup hours at common loads, 12.8V vs 25.6V, and when 150Ah is the right size.',
'A 150Ah lithium battery suits many homes. Here is what it costs, how long it runs your fans and lights, and how to choose voltage.',
f'''
<p>150Ah is a popular middle size for home backup: more than a 100Ah battery, without the cost of 200Ah.</p>
<h2>Energy and price</h2>
{table(['Battery','Energy','Typical price range (Dec 2026)'],[
['12.8V 150Ah LiFePO₄','1.92 kWh','₹25,000 – ₹45,000'],
['25.6V 150Ah LiFePO₄','3.84 kWh','₹38,000 – ₹55,000'],
['12V 150Ah tubular (for comparison)','1.8 kWh, about half usable','₹14,000 – ₹20,000'],
])}
{PRICE_NOTE}
<h2>Backup time</h2>
{table(['Load','12.8V 150Ah','25.6V 150Ah'],[
['200 W','about 7.7 h','about 15.4 h'],['400 W','about 3.8 h','about 7.7 h'],['700 W','about 2.2 h','about 4.4 h'],
])}
<p>Typical loads: ceiling fan 50–75 W, LED bulb 9–12 W, LED TV 60–100 W, Wi-Fi router 10 W, refrigerator 100–200 W while running.</p>
<h2>Is 150Ah right for you?</h2>
<ul>
<li><strong>1 BHK, 12V inverter:</strong> 12.8V 100–150Ah is usually enough.</li>
<li><strong>2 BHK, 24V inverter:</strong> 25.6V 150Ah gives a comfortable evening of backup.</li>
<li><strong>Long power cuts or a fridge:</strong> consider 200Ah.</li>
</ul>
<p>See <a href="/blog/inverter-battery-size-1bhk-2bhk-3bhk">inverter battery size by home</a>.</p>
{faq(('What is the price of a 150Ah lithium inverter battery?','A 12.8V 150Ah LiFePO₄ battery typically lists around ₹25,000–₹45,000 in India (December 2026).'),
('How long does a 150Ah lithium battery last?','At 12.8V, about 3.8 hours on a 400 W load; at 25.6V about twice that.'),
('Can I use a 150Ah lithium battery with my old inverter?','Usually, if the inverter voltage matches and its charging can be set for lithium. See our compatibility guide.'))}
{CTA['inv']}
''', cover='inv12', category='Buying guides', also=['lithium battery price 150ah','lithium inverter battery 150ah price','150ah lithium battery','lithium battery 150ah price','lithium battery for inverter 150ah price']))

A.append(art(
'lithium battery for inverter', 'lithium-battery-for-inverter-buying-guide',
'Lithium battery for inverter: how to choose voltage, Ah and the right model',
'Lithium Battery for Inverter: Buying Guide | Litpax',
'How to choose a lithium battery for your home inverter: 12.8V or 25.6V, 100Ah to 300Ah, inverter compatibility, backup time and what to check before buying.',
'A step-by-step way to pick a lithium battery for your home inverter, from voltage and capacity to compatibility and warranty.',
f'''
<p>Moving your home inverter to a lithium battery means no water top-ups, faster charging and much longer life. Four decisions get you the right battery.</p>
<h2>1. Match the inverter voltage</h2>
{table(['Your inverter','Battery to choose'],[
['12V (one battery)','<a href="/products/inverter-battery-12-8v">12.8V LiFePO₄</a>'],
['24V (two batteries)','<a href="/products/inverter-battery-25-6v">25.6V LiFePO₄</a>'],
['48V solar or hybrid inverter','<a href="/products/inverter-battery-51-2v">51.2V LiFePO₄</a>'],
])}
<h2>2. Choose capacity from your load</h2>
<p>Add the watts of what you run during a power cut, then: <strong>Ah ≈ load W × hours ÷ (battery V × 0.8)</strong>.</p>
<p>Example: 400 W for 4 hours on a 24V system → 400 × 4 ÷ (25.6 × 0.8) ≈ 78Ah → choose 100Ah.</p>
<h2>3. Check inverter compatibility</h2>
<ul>
<li>Many newer inverters have a lithium or "Li-ion" battery setting.</li>
<li>Older inverters can often work with LiFePO₄ if their charge voltage suits it; ask a technician. See <a href="/blog/lithium-battery-with-normal-inverter">lithium battery with a normal inverter</a>.</li>
</ul>
<h2>4. Compare quality, not only price</h2>
<ul>
<li>LiFePO₄ chemistry (Litpax 12.8V: 3,000 cycles).</li>
<li>A BMS with over-charge, deep-discharge and temperature protection.</li>
<li>Low self-discharge (about 1% per month on Litpax inverter batteries).</li>
<li>Warranty and a service number you can call.</li>
</ul>
<h2>What you gain</h2>
{table(['','Tubular lead-acid','LiFePO₄'],[
['Maintenance','water top-ups','none'],['Usable capacity','about half','80 – 95%'],['Weight (100Ah, 12V)','about 50 – 60 kg','12 kg (Litpax 12.8V)'],['Charging','slow','faster'],
])}
{faq(('Which lithium battery is best for inverter?','A LiFePO₄ battery that matches your inverter voltage, sized for your load and backup hours, with a proper BMS and warranty.'),
('Is lithium battery good for home inverter?','Yes. It lasts longer, needs no maintenance, charges faster and uses more of its capacity than tubular batteries.'),
('Which Ah lithium battery do I need for my inverter?','Multiply load watts by backup hours and divide by battery volts × 0.8.'))}
{CTA['inv']}
''', cover='inv', category='Buying guides', also=['lithium battery for inverter','lithium ion battery for inverter','lithium inverter battery','inverter lithium battery','which lithium battery is best for inverter','best lithium battery for inverter','lithium battery for home inverter','lithium battery for home','lithium battery inverter for home']))

A.append(art(
'25.6v 100ah lithium battery price', '25-6v-100ah-lithium-battery-price-backup',
'25.6V 100Ah lithium battery: price, backup time and who it suits',
'25.6V 100Ah Lithium Battery: Price & Backup | Litpax',
'25.6V 100Ah LiFePO4 battery for 24V inverters: typical price in India, energy, backup time at common loads, and why it replaces two 12V batteries.',
'The 25.6V 100Ah battery is the lithium replacement for two 12V batteries in a 24V inverter. Here is its price, backup and fit.',
f'''
<p>Many home inverters run on 24V using two 12V batteries. A single <strong>25.6V lithium battery</strong> replaces both. The 100Ah size stores 2.56 kWh.</p>
<h2>Price</h2>
<p>25.6V 100Ah LiFePO₄ batteries typically list around <strong>₹28,000 – ₹55,000</strong> in India (December 2026), depending on cells, BMS, display and warranty.</p>
{PRICE_NOTE}
<h2>Backup time</h2>
{table(['Load','Backup (approx.)'], bt(25.6,100,[200,300,500,800]))}
<p>Litpax 25.6V batteries allow 95% depth of discharge, so they deliver close to their full rating.</p>
<h2>Why choose 25.6V</h2>
<ul>
<li>One battery instead of two: less wiring, no mismatch between batteries.</li>
<li>Half the current of a 12V system for the same power, so cables run cooler.</li>
<li>Available in 100, 150, 200 and 300Ah on the <a href="/products/inverter-battery-25-6v">Litpax 25.6V page</a>.</li>
</ul>
<h2>Voltage reference</h2>
{table(['State','25.6V LiFePO₄ (8S)'],[['Full charge','about 29.2V'],['Nominal','25.6V'],['Low (about 10%)','about 24V'],['BMS cut-off','about 20–22V']])}
{faq(('What is the price of a 25.6V 100Ah lithium battery?','Typically around ₹28,000–₹55,000 in India as of December 2026.'),
('How long does a 25.6V 100Ah battery last on 300W?','About 6.8 hours.'),
('Is 25.6V the same as 24V?','Yes. 25.6V is the nominal voltage of an 8-cell LiFePO₄ battery used in 24V systems.'))}
{CTA['inv']}
''', cover='inv25', category='Buying guides', also=['25.6v 100ah lithium battery price','25.6 v 100ah lithium battery price','25.6 volt lithium battery','25.6v lithium battery','25v 100ah lithium battery','25.6v 100ah lithium battery backup time','24v 100ah lithium ion battery price in india','25 volt lithium battery','25 volt battery','lithium battery 25.6 v 100ah']))

A.append(art(
'51.2v 100ah lithium battery backup time', '51-2v-100ah-lithium-battery-backup-time',
'51.2V 100Ah lithium battery backup time: table for every load',
'51.2V 100Ah Lithium Battery Backup Time Table | Litpax',
'How long does a 51.2V 100Ah lithium battery last? Backup time for 300W to 3kW loads, with solar, plus 150Ah and 200Ah figures and how to size for your home.',
'A 51.2V 100Ah LiFePO₄ battery stores about 5 kWh. Here is how long it runs common household loads.',
f'''
<p>A 51.2V 100Ah LiFePO₄ battery stores about <strong>5.12 kWh</strong>. It is the usual battery for 48V solar and hybrid inverters.</p>
<h2>Backup time table</h2>
{table(['Load','51.2V 100Ah','51.2V 150Ah','51.2V 200Ah'],[
['300 W','about 13.7 h','about 20 h','about 27 h'],
['500 W','about 8.2 h','about 12.3 h','about 16.4 h'],
['1,000 W','about 4.1 h','about 6.1 h','about 8.2 h'],
['1,500 W','about 2.7 h','about 4.1 h','about 5.5 h'],
['2,000 W','about 2 h','about 3.1 h','about 4.1 h'],
['3,000 W','about 1.4 h','about 2 h','about 2.7 h'],
])}
<p>Formula: hours ≈ 5,120 Wh × 0.8 ÷ load W. Real time varies with inverter efficiency, battery age and temperature.</p>
<h2>What 1,000 W looks like</h2>
<p>About 6 fans, 10 LED lights, a TV, Wi-Fi and a refrigerator running together. An air conditioner alone can draw 1,000–1,800 W.</p>
<h2>With solar</h2>
<p>With solar panels, the battery recharges during the day, so night-time backup is what matters. A 5 kWh battery covers a typical evening and night for many homes without AC.</p>
<h2>Choosing size</h2>
<p>Litpax <a href="/products/inverter-battery-51-2v">51.2V batteries</a> come in 100, 150, 200 and 300Ah and work with popular 48V hybrid inverters. See also <a href="/blog/lithium-battery-for-5kw-solar-system">lithium battery for a 5kW solar system</a>.</p>
{faq(('How long will a 51.2V 100Ah battery last?','About 8 hours on a 500W load and about 4 hours on 1,000W.'),
('Can a 51.2V 100Ah battery run an AC?','Yes, for a limited time: roughly 2–4 hours for a 1–1.5 ton inverter AC, depending on its draw.'),
('How many kWh is a 51.2V 100Ah battery?','About 5.12 kWh.'))}
{CTA['inv']}
''', cover='inv51', also=['51.2v 100ah lithium battery backup time','51.2 v 100ah lithium battery backup time','51.2v 100ah lithium battery price in india','51.2v lithium battery','51 volt lithium battery','51.2 volt lithium battery','51.2v 150ah lithium battery','51.2v 200ah lithium battery backup time','lithium battery 51 volt']))

A.append(art(
'12.8v lithium battery voltage chart', '12v-lifepo4-battery-voltage-chart',
'12V (12.8V) LiFePO₄ battery voltage chart and charge settings',
'12V LiFePO4 Battery Voltage Chart & Settings | Litpax',
'12.8V LiFePO4 battery voltage chart: full charge, float, nominal, percentage at rest and cut-off, plus the right inverter charge settings for lithium.',
'Voltage, percentage and charge settings for a 12.8V LiFePO₄ inverter battery, in one table.',
f'''
<p>A 12.8V LiFePO₄ battery has four cells in series (4S). Its voltage stays flat for most of its charge, so small voltage changes mean large changes in percentage.</p>
<h2>Voltage chart (at rest)</h2>
{table(['Charge','12.8V LiFePO₄'],[
['100% (just charged)','13.6 – 14.4V, settles to about 13.4V'],['90%','about 13.3V'],['70%','about 13.2V'],['50%','about 13.1V'],['30%','about 13.0V'],['20%','about 12.9V'],['10%','about 12.0V'],['0% (cut-off)','about 10.0 – 11.2V'],
])}
<p>Read after the battery has rested an hour with no load. Values vary by cell and temperature.</p>
<h2>Charge settings for inverters</h2>
{table(['Setting','Typical for 12.8V LiFePO₄'],[
['Bulk/absorption','14.2 – 14.6V'],['Float','13.4 – 13.6V (or off)'],['Low-voltage cut-off','about 11.0 – 11.5V'],['Equalisation','off (not used for lithium)'],
])}
<p>Use your battery maker's figures where they differ. Litpax's <a href="/products/inverter-battery-12-8v">12.8V battery</a> is LiFePO₄ with a built-in BMS.</p>
<h2>Why lithium reads "higher" than lead-acid</h2>
<p>A resting 12V lead-acid battery is full at about 12.7V. A 12.8V LiFePO₄ battery is around 13.3V even at 90%. A lead-acid meter can therefore misread lithium.</p>
<h2>24V and 48V systems</h2>
<p>Multiply by 2 for a <a href="/blog/25-6v-100ah-lithium-battery-price-backup">25.6V battery</a> and by 4 for a <a href="/blog/51-2v-lithium-battery-voltage-soc-chart">51.2V battery</a>.</p>
{faq(('What is the full charge voltage of a 12.8V lithium battery?','About 14.2–14.6V while charging; it settles to about 13.4V at rest.'),
('What voltage is a dead 12V LiFePO4 battery?','The BMS usually cuts off around 10–11V.'),
('Should I use equalise mode with lithium?','No. Turn equalisation off for LiFePO₄ batteries.'))}
{CTA['inv']}
''', cover='inv12', also=['12v lithium battery full charge voltage','12.8 volt lithium battery','12.8v lithium battery','12v lithium battery','lifepo4 battery 12v','12.8v battery','12.8 battery','lifepo4 battery charge and discharge voltage']))

A.append(art(
'51.2v lithium battery voltage chart', '51-2v-lithium-battery-voltage-soc-chart',
'51.2V LiFePO₄ battery voltage and SOC chart (solar and inverter)',
'51.2V LiFePO4 Voltage & SOC Chart | Litpax',
'51.2V LiFePO4 solar battery voltage chart: SOC percentage, full charge, float, cut-off and recommended hybrid inverter settings for 16-cell lithium batteries.',
'State-of-charge, full charge, float and cut-off voltages for a 51.2V LiFePO₄ solar or inverter battery.',
f'''
<p>A 51.2V LiFePO₄ battery has 16 cells in series (16S). It is used with 48V solar and hybrid inverters. Below are the voltages installers and owners need.</p>
<h2>SOC chart (at rest)</h2>
{table(['State of charge','Pack voltage (approx.)','Per cell'],[
['100%','about 53.6V','3.35V'],['90%','about 53.2V','3.33V'],['70%','about 52.8V','3.30V'],['50%','about 52.3V','3.27V'],['30%','about 52.0V','3.25V'],['20%','about 51.2V','3.20V'],['10%','about 48.0V','3.00V'],['0% (BMS cut-off)','about 40 – 44V','2.5 – 2.75V'],
])}
<h2>Inverter settings</h2>
{table(['Setting','Typical for 51.2V LiFePO₄'],[
['Bulk/absorption','56.8 – 57.6V'],['Float','53.6 – 54.4V'],['Low-voltage cut-off','about 46 – 48V'],['Re-start voltage','about 50 – 51V'],['Equalisation','off'],
])}
<p>Where your inverter talks to the battery's BMS, use the battery communication mode instead of voltage settings. Litpax <a href="/products/inverter-battery-51-2v">51.2V batteries</a> work with popular 48V hybrid inverters.</p>
<h2>Why voltage alone is a poor guide</h2>
<p>Between about 20% and 90%, the voltage changes by only about 2V. A BMS that counts energy in and out gives a far better percentage.</p>
{faq(('What is the full charge voltage of a 51.2V LiFePO4 battery?','About 57.6V maximum while charging; it settles to about 53.6V at rest.'),
('What is the cut-off voltage of a 51.2V lithium battery?','Inverter low-voltage cut-off is usually set around 46–48V; the BMS protects the cells below that.'),
('What float voltage should I use?','About 53.6–54.4V, or follow the battery maker’s figures.'))}
{CTA['inv']}
''', cover='inv51', also=['51.2v lithium battery cut off voltage','51.2v lithium battery voltage chart','51.2 v lithium battery soc chart','51.2 v lithium battery float voltage','51.2 v lithium battery full charge voltage','51.2 v lithium battery settings','48v lithium battery soc chart']))

A.append(art(
'tubular vs lithium inverter battery', 'tubular-vs-lithium-inverter-battery',
'Tubular vs lithium inverter battery: which should you buy?',
'Tubular vs Lithium Inverter Battery: Which to Buy? | Litpax',
'Tubular or lithium battery for your home inverter? Compare price, backup, life, maintenance, weight and cost per year to decide which suits your home.',
'Tubular lead-acid is cheaper to buy; lithium is cheaper to own. Here is a clear comparison for home inverters.',
f'''
<p>Most Indian homes have used tubular lead-acid inverter batteries for years. Lithium (LiFePO₄) is now a common upgrade. The right choice depends on how often you lose power and how long you plan to keep the battery.</p>
<h2>Comparison (12V, 150Ah class)</h2>
{table(['','Tubular lead-acid','Lithium LiFePO₄'],[
['Typical price (Dec 2026)','₹14,000 – ₹20,000','₹25,000 – ₹45,000'],
['Usable energy','about 50% of rating','80 – 95%'],
['Maintenance','distilled water top-ups','none'],
['Weight','about 50 – 60 kg','about 15 – 20 kg'],
['Charging after a cut','slow','fast'],
['Life','a few years','3,000 cycles (Litpax 12.8V)'],
['Space and fumes','needs ventilation','compact, sealed'],
])}
{PRICE_NOTE}
<h2>When lithium is the better buy</h2>
<ul>
<li>Frequent or long power cuts.</li>
<li>Solar systems that cycle the battery every day.</li>
<li>Flats where weight, space and maintenance matter.</li>
<li>You plan to keep the battery for many years.</li>
</ul>
<h2>When tubular can still make sense</h2>
<ul><li>Rare, short power cuts.</li><li>A tight upfront budget.</li><li>An old inverter that cannot be set for lithium.</li></ul>
<h2>Switching over</h2>
<p>Check your inverter's voltage and whether it has a lithium setting. See <a href="/blog/lithium-battery-with-normal-inverter">using lithium with a normal inverter</a> and the <a href="/blog/lithium-battery-for-inverter-buying-guide">buying guide</a>.</p>
{faq(('Which is better for inverter, tubular or lithium?','Lithium for frequent cuts, solar and long-term value; tubular for rare cuts and the lowest upfront cost.'),
('How long does a lithium inverter battery last?','Litpax 12.8V LiFePO₄ is rated for 3,000 cycles, many years of normal home use.'),
('Is lithium inverter battery safe at home?','Yes, LiFePO₄ with a proper BMS is a stable chemistry and is sealed, with no acid or fumes.'))}
{CTA['inv']}
''', cover='inv12', category='Comparisons', also=['lithium inverter battery vs tubular battery','lithium battery vs tubular battery','lithium battery for inverter vs normal battery','lithium battery inverter vs lead acid battery inverter','lead acid battery vs lithium ion battery for home inverter','lithium ion vs lead acid battery for inverter','lithium battery vs lead acid battery which is better for inverter']))

A.append(art(
'lithium battery for normal inverter', 'lithium-battery-with-normal-inverter',
'Can I use a lithium battery with my normal (old) inverter?',
'Lithium Battery with a Normal or Old Inverter? | Litpax',
'Can you use a lithium battery with an old or normal inverter? What to check: voltage, charge settings, low-voltage cut-off and when an inverter upgrade is needed.',
'Many homes want to keep their inverter and switch only the battery to lithium. Here is when that works and what to check.',
f'''
<p>Often, yes. Many older inverters can run a LiFePO₄ battery if the voltage matches and the charger settings are suitable. Some cannot, and a few need a technician to adjust them.</p>
<h2>Check 1: voltage</h2>
<p>A 12V inverter needs a <a href="/products/inverter-battery-12-8v">12.8V</a> battery; a 24V inverter needs <a href="/products/inverter-battery-25-6v">25.6V</a>. Never mix.</p>
<h2>Check 2: charge voltage</h2>
{table(['System','Lithium needs about','Many old inverters give'],[
['12V','14.2 – 14.6V absorption, 13.4 – 13.6V float','14.4V boost, 13.5–13.8V float'],
['24V','28.4 – 29.2V absorption, 26.8 – 27.2V float','about double the 12V values'],
])}
<p>If the inverter has a "lithium", "Li-ion" or adjustable battery setting, use it. If it only has flooded/tubular settings, a technician can check whether the numbers suit LiFePO₄.</p>
<h2>Check 3: equalisation and cut-off</h2>
<ul>
<li>Equalisation (a high-voltage boost for lead-acid) must be off.</li>
<li>Low-voltage cut-off should not be far below about 11V (12V system).</li>
</ul>
<h2>When to change the inverter</h2>
<ul><li>No way to stop equalisation.</li><li>Charge voltage much higher than lithium needs.</li><li>Very old square-wave units with poor charging.</li></ul>
<h2>What the BMS does</h2>
<p>A LiFePO₄ battery's BMS protects the cells from over-charge and deep discharge even if settings are slightly off. It is a safety net, not a substitute for correct settings.</p>
{faq(('Can I use a lithium battery in a normal inverter?','Often yes, if the voltage matches and the charge settings suit LiFePO₄. A technician can check.'),
('Do I need a lithium inverter?','Not always. Many standard inverters work; inverters with a lithium mode make it easier.'),
('What happens if the settings are wrong?','The BMS may cut off often, the battery may not fully charge, or its life may shorten.'))}
{CTA['inv']}
''', cover='inv12', also=['lithium battery for old inverter','lithium battery for normal inverter','lithium battery for any inverter','lifepo4 battery compatible inverter','lithium battery for luminous inverter']))

A.append(art(
'lithium battery for ups', 'lithium-battery-for-ups-computer',
'Lithium battery for UPS: computers, routers, CCTV and small offices',
'Lithium Battery for UPS, Computer & CCTV | Litpax',
'Using a lithium battery for a UPS: which voltage, how long it runs a computer, router or CCTV, and the benefits over sealed lead-acid UPS batteries.',
'Small UPS systems for computers, routers and CCTV can use lithium too. Here is what to check and how long it runs.',
f'''
<p>Offices, shops and home workers use UPS systems to keep computers, Wi-Fi and CCTV running. Lithium batteries can replace sealed lead-acid (SMF) batteries in many UPS setups.</p>
<h2>Typical UPS loads</h2>
{table(['Device','Typical draw'],[['Wi-Fi router + ONT','10 – 25 W'],['Desktop PC + monitor','100 – 250 W'],['Laptop','45 – 90 W'],['4-camera CCTV with DVR','30 – 60 W'],['Billing PC + printer (idle)','80 – 150 W']])}
<h2>How long a 12.8V lithium battery runs them</h2>
{table(['Load','12.8V 50Ah','12.8V 100Ah'],[
['25 W (router)','about 20 h','about 40 h'],['60 W (CCTV)','about 8.5 h','about 17 h'],['200 W (PC)','about 2.5 h','about 5 h'],
])}
<h2>Benefits over SMF batteries</h2>
<ul><li>Many more cycles, so fewer replacements.</li><li>Lighter and smaller.</li><li>Holds charge well in storage (about 1% per month self-discharge on Litpax LiFePO₄).</li></ul>
<h2>What to check</h2>
<ul>
<li>Your UPS's battery voltage (12V, 24V or more).</li>
<li>Whether the UPS charger suits LiFePO₄.</li>
<li>Small UPS units with built-in batteries usually need a matched replacement; larger external-battery UPS units are easier.</li>
</ul>
<p>For bigger office backup, see the <a href="/catalogue#cat-inv">Litpax inverter batteries</a> or ask about a <a href="/products/custom">custom pack</a>.</p>
{faq(('Can I use a lithium battery in a UPS?','Often yes, for UPS systems with external batteries and suitable charging. Small built-in UPS batteries need a matched replacement.'),
('How long will a 100Ah lithium battery run a router?','A 12.8V 100Ah battery can run a 25 W router and ONT for around 40 hours.'),
('Is lithium better than SMF for UPS?','It lasts more cycles and weighs less, but costs more upfront.'))}
{CTA['inv']}
''', cover='inv12', also=['lithium battery for ups','lithium battery for ups price','lithium battery for computer ups','lithium battery for pc ups','lithium battery for cctv camera','lithium battery for wifi router','12v lithium battery for ups','lithium battery for home ups']))

A.append(art(
'inverter battery for 2bhk', 'inverter-battery-size-1bhk-2bhk-3bhk',
'Inverter battery size for 1 BHK, 2 BHK and 3 BHK homes',
'Inverter Battery Size for 1BHK, 2BHK, 3BHK | Litpax',
'What size inverter battery do you need for a 1 BHK, 2 BHK or 3 BHK home? Typical loads, backup hours and the lithium battery size for each, with a simple formula.',
'A quick way to size a home inverter battery by home size and backup hours, with lithium options for each.',
f'''
<p>Battery size depends on what you run and for how long, not just the number of rooms. These examples use typical Indian homes during a power cut (no AC, no geyser).</p>
<h2>Typical sizes</h2>
{table(['Home','Typical backup load','Backup wanted','Lithium suggestion'],[
['1 BHK','150 – 250 W','4 hours','12.8V 100Ah'],
['2 BHK','250 – 450 W','4 hours','25.6V 100Ah or 12.8V 150–200Ah'],
['3 BHK','400 – 700 W','4 hours','25.6V 150–200Ah'],
['Home with a fridge running','add 100 – 200 W','4+ hours','one size up'],
['Solar home','varies','night use','51.2V 100Ah or more'],
])}
<h2>Work it out yourself</h2>
<ol>
<li>List what runs during a cut: fans (50–75 W), lights (9–12 W), TV (60–100 W), Wi-Fi (10 W), fridge (100–200 W).</li>
<li>Add the watts: that is your load.</li>
<li>Battery Wh needed ≈ load × hours ÷ 0.8.</li>
<li>Ah = Wh ÷ battery voltage.</li>
</ol>
<p>Example: 2 BHK, 350 W for 4 hours → 350 × 4 ÷ 0.8 = 1,750 Wh → on 25.6V that is about 68Ah → choose 25.6V 100Ah.</p>
<h2>Inverter size</h2>
<p>The inverter's VA rating should cover the load you switch on together, with margin. A common 2 BHK setup is about 1,100–1,500 VA on 12V or 24V.</p>
<p>See backup tables in <a href="/blog/lithium-inverter-battery-backup-time-and-size">inverter backup time and size</a> and choose from the <a href="/catalogue#cat-inv">Litpax inverter batteries</a>.</p>
{faq(('Which battery is best for a 2 BHK flat?','For about 4 hours of backup on fans, lights, TV and Wi-Fi, a 25.6V 100Ah lithium battery suits many 2 BHK homes.'),
('How many Ah do I need for a 1 BHK?','A 12.8V 100Ah lithium battery covers a typical 1 BHK load for about 4 hours.'),
('Can an inverter battery run an AC?','Only large systems, usually 51.2V with a matching inverter, and for limited hours.'))}
{CTA['inv']}
''', cover='inv25', category='Buying guides', also=['inverter battery for 2bhk','300ah battery backup time','1280 wh lithium battery backup time','100ah 24v lithium battery backup time','lithium battery backup time','lithium battery for inverter backup time','inverter for home with battery 72 hours backup']))

A.append(art(
'lithium inverter battery life', 'lithium-inverter-battery-life-years',
'How long does a lithium inverter battery last? Years, cycles and care',
'Lithium Inverter Battery Life: How Many Years? | Litpax',
'How many years does a lithium inverter battery last? Cycle life explained, what it means for daily power cuts and solar, plus simple care tips.',
'A LiFePO₄ inverter battery is rated in cycles. Here is what that means in years for homes with occasional and daily power cuts.',
f'''
<p>Battery life is counted in <strong>cycles</strong>. The Litpax 12.8V inverter battery is rated for <strong>3,000 cycles</strong>. How many years that lasts depends on how often you use it.</p>
<h2>Cycles to years</h2>
{table(['Use','Full cycles per year (approx.)','Years to 3,000 cycles'],[
['Occasional cuts (a few a week)','100 – 150','well over 10 years'],
['Daily cuts of a few hours','250 – 365','8 – 12 years'],
['Solar, cycled every day','about 365','about 8 years'],
])}
<p>In practice, calendar ageing and heat also matter, so plan on many years rather than an exact number. A battery is usually considered at end of life when it falls to about 70–80% of its original capacity, not when it stops working.</p>
<h2>Compared with tubular</h2>
<p>Tubular lead-acid batteries usually need replacing after a few years, sooner with daily deep cycling. That is the main reason lithium costs less per year over time. See <a href="/blog/tubular-vs-lithium-inverter-battery">tubular vs lithium</a>.</p>
<h2>Care that helps</h2>
<ul>
<li>Keep it in a cool, dry, ventilated place.</li>
<li>Use correct lithium charge settings; turn off equalisation.</li>
<li>Avoid running it to the BMS cut-off every day if a bigger size is affordable.</li>
<li>If storing, keep it around 50–70% and recharge every few months.</li>
</ul>
{faq(('How many years does a lithium inverter battery last?','Many years: a 3,000-cycle LiFePO₄ battery can last about 8–12 years with daily use, longer with occasional use.'),
('Does lithium battery life depend on depth of discharge?','Yes. Shallower daily cycles generally extend life.'),
('Do lithium inverter batteries need maintenance?','No water top-ups; just correct settings and a cool, dry place.'))}
{CTA['inv']}
''', cover='inv12', also=['lithium inverter battery ki life kitni hoti hai','lithium battery life for inverter','lithium battery lifespan','lithium battery life kitni hoti hai','लिथियम बैटरी की लाइफ कितनी होती है','lithium ion battery ki life kitni hoti hai']))

A.append(art(
'lithium battery and inverter combo', 'lithium-battery-and-inverter-combo-price',
'Lithium battery and inverter combo: separate units or all-in-one?',
'Lithium Battery & Inverter Combo: What to Choose | Litpax',
'Buying a lithium battery with an inverter: typical combined cost, separate units vs all-in-one, sizing the pair correctly and mistakes to avoid.',
'Should you buy a lithium battery and inverter as a combo, separately, or as an all-in-one unit? Here is how to decide and what it typically costs.',
f'''
<p>A home backup system has two parts: the <strong>inverter</strong> (turns battery power into 230V AC) and the <strong>battery</strong>. You can buy them together, separately, or as one unit with a built-in battery.</p>
<h2>Typical costs</h2>
{table(['Setup','Typical range (Dec 2026)'],[
['1,100 VA sine-wave inverter + 12.8V 100Ah lithium','about ₹25,000 – ₹52,000 together'],
['Inverter with built-in lithium battery','about ₹30,000 – ₹65,000'],
['Battery only, 12.8V 100Ah lithium','about ₹15,000 – ₹28,000'],
])}
{PRICE_NOTE}
<h2>Separate units: pros and cons</h2>
<ul><li>Pick each part's size freely.</li><li>Replace one without the other.</li><li>Keep your existing inverter if it suits lithium.</li></ul>
<h2>All-in-one: pros and cons</h2>
<ul><li>Compact, neat, simple to install.</li><li>Fixed battery size; upgrading may mean replacing the whole unit.</li></ul>
<h2>Sizing the pair</h2>
<ul>
<li>Battery voltage must match the inverter: 12V → 12.8V, 24V → 25.6V, 48V → 51.2V.</li>
<li>Inverter VA covers the load you switch on together.</li>
<li>Battery Ah covers load × hours ÷ (V × 0.8).</li>
</ul>
<p>Need portable rather than fixed backup? See the <a href="/products/portable-inverter-1000w">Litpax Portable Inverter 1000W</a> with a 2 kWh built-in battery.</p>
{faq(('What is the price of an inverter with lithium battery?','A basic 1,100 VA inverter with a 12.8V 100Ah lithium battery typically costs about ₹25,000–₹52,000 together (December 2026).'),
('Is an all-in-one lithium inverter better?','It is neater and simpler, but separate units are easier to upgrade and repair.'),
('Can I add a lithium battery to my existing inverter?','Often yes. See our guide on using lithium with a normal inverter.'))}
{CTA['inv']}
''', cover='inv', category='Buying guides', also=['lithium battery and inverter','lithium battery and inverter combo','lithium battery and inverter price','lithium battery inverter price','inverter lithium battery','lithium battery inverter for home price','lithium battery with inverter price']))

A.append(art(
'लिथियम बैटरी 12 वोल्ट', 'lithium-battery-12-volt-price-hindi',
'लिथियम बैटरी 12 वोल्ट: कीमत, बैकअप और इन्वर्टर में इस्तेमाल',
'लिथियम बैटरी 12 वोल्ट की कीमत और बैकअप | Litpax',
'12 वोल्ट लिथियम बैटरी (12.8V) की कीमत, 100Ah और 200Ah का बैकअप, इन्वर्टर में कैसे लगाएं और ट्यूबलर बैटरी से फर्क, आसान भाषा में।',
'12 वोल्ट (12.8V) लिथियम बैटरी के आम दाम, बैकअप समय और इन्वर्टर में इस्तेमाल की आसान जानकारी।',
f'''
<p>घर के इन्वर्टर के लिए 12 वोल्ट लिथियम बैटरी असल में <strong>12.8V LiFePO₄</strong> होती है। यह ट्यूबलर बैटरी की जगह लगती है, पानी नहीं डालना पड़ता और बहुत हल्की होती है।</p>
<h2>आम दाम (दिसंबर 2026)</h2>
{table(['बैटरी','ऊर्जा','आम दाम'],[
['12.8V 100Ah','1.28 kWh','₹15,000 – ₹28,000'],['12.8V 150Ah','1.92 kWh','₹25,000 – ₹45,000'],['12.8V 200Ah','2.56 kWh','₹35,000 – ₹85,000'],
])}
<p><em>ये बाज़ार के आम दाम हैं, Litpax का रेट नहीं। आज का दाम जानने के लिए <a href="/contact">पूछताछ भेजें</a>।</em></p>
<h2>कितना बैकअप देगी?</h2>
{table(['लोड','100Ah','200Ah'],[['200 W (3 पंखे, लाइट, वाई-फाई)','लगभग 5 घंटे','लगभग 10 घंटे'],['400 W','लगभग 2.5 घंटे','लगभग 5 घंटे']])}
<h2>ट्यूबलर से फर्क</h2>
<ul>
<li><strong>वज़न:</strong> Litpax 12.8V 100Ah सिर्फ 12 किलो।</li>
<li><strong>लाइफ:</strong> 3,000 साइकिल।</li>
<li><strong>रखरखाव:</strong> पानी डालने की ज़रूरत नहीं।</li>
<li><strong>चार्जिंग:</strong> जल्दी चार्ज होती है।</li>
</ul>
<h2>पुराने इन्वर्टर में लग सकती है?</h2>
<p>अक्सर हां, अगर इन्वर्टर 12V का है और उसकी चार्जिंग सेटिंग लिथियम के लिए ठीक है। टेक्नीशियन से जांच करवाएं।</p>
{faq(('12 वोल्ट लिथियम बैटरी कितने की आती है?','12.8V 100Ah लिथियम बैटरी आमतौर पर ₹15,000 से ₹28,000 के बीच मिलती है (दिसंबर 2026)।'),
('12V 100Ah लिथियम बैटरी कितना बैकअप देती है?','200 वॉट लोड पर लगभग 5 घंटे।'),
('क्या लिथियम बैटरी में पानी डालना पड़ता है?','नहीं, यह सील्ड होती है और रखरखाव नहीं चाहिए।'))}
<p>Litpax की <a href="/products/inverter-battery-12-8v">12.8V इन्वर्टर बैटरी</a> देखें।</p>
''', cover='inv12', category='हिंदी गाइड', language='hi', also=['लिथियम बैटरी 12 वोल्ट','लिथियम बैटरी 12 वोल्ट प्राइस 100ah','लिथियम बैटरी 12 वोल्ट प्राइस 200ah','लिथियम बैटरी 12 वोल्ट प्राइस','लिथियम बैटरी इन्वर्टर प्राइस','लिथियम बैटरी 200ah']))

A.append(art(
'इन्वर्टर के लिए लिथियम बैटरी', 'inverter-ke-liye-lithium-battery-kaun-si-achhi',
'इन्वर्टर के लिए कौन सी लिथियम बैटरी अच्छी है?',
'इन्वर्टर के लिए कौन सी लिथियम बैटरी अच्छी है? | Litpax',
'घर के इन्वर्टर के लिए सही लिथियम बैटरी कैसे चुनें: 12.8V या 25.6V, कितने Ah, इन्वर्टर से मेल, बैकअप समय और खरीदने से पहले की ज़रूरी बातें।',
'घर के इन्वर्टर के लिए सही लिथियम बैटरी चुनने के पांच आसान कदम।',
f'''
<p>इन्वर्टर के लिए सबसे अच्छी लिथियम बैटरी वह है जो आपके इन्वर्टर के वोल्टेज से मेल खाए, आपके लोड के हिसाब से सही साइज की हो और अच्छे सेल व BMS के साथ आए।</p>
<h2>1. इन्वर्टर का वोल्टेज देखें</h2>
{table(['इन्वर्टर','बैटरी'],[['12V (एक बैटरी)','12.8V लिथियम'],['24V (दो बैटरी)','25.6V लिथियम'],['48V सोलर/हाइब्रिड','51.2V लिथियम']])}
<h2>2. लोड और घंटे से Ah निकालें</h2>
<p>Ah ≈ लोड (वॉट) × घंटे ÷ (बैटरी वोल्ट × 0.8)। उदाहरण: 300 W, 4 घंटे, 24V सिस्टम → 300 × 4 ÷ 20.5 ≈ 59Ah → 25.6V 100Ah लें।</p>
<h2>3. केमिस्ट्री</h2>
<p>घर के लिए LiFePO₄ सबसे अच्छा है: लंबी लाइफ, गर्मी में स्थिर और सुरक्षित।</p>
<h2>4. BMS और सुरक्षा</h2>
<p>ओवर-चार्ज, ज़्यादा डिस्चार्ज और तापमान से सुरक्षा वाला BMS ज़रूरी है।</p>
<h2>5. वारंटी और सर्विस</h2>
<p>लिखित वारंटी और ऐसा नंबर जिस पर ज़रूरत पड़ने पर बात हो सके। Litpax की 24×7 <a href="/service">सर्विस हेल्पलाइन</a> है।</p>
<h2>सामान्य घरों के लिए</h2>
<ul><li><strong>1 BHK:</strong> 12.8V 100Ah</li><li><strong>2 BHK:</strong> 25.6V 100Ah</li><li><strong>3 BHK:</strong> 25.6V 150–200Ah</li></ul>
{faq(('इन्वर्टर के लिए कौन सी बैटरी सबसे अच्छी है?','इन्वर्टर के वोल्टेज से मेल खाने वाली LiFePO₄ लिथियम बैटरी, सही Ah और अच्छे BMS के साथ।'),
('लिथियम बैटरी या ट्यूबलर, कौन बेहतर?','बार-बार बिजली जाती हो या सोलर हो तो लिथियम; कभी-कभार कटौती हो तो ट्यूबलर सस्ता पड़ता है।'),
('2 BHK के लिए कितनी बैटरी चाहिए?','लगभग 4 घंटे बैकअप के लिए 25.6V 100Ah लिथियम बैटरी।'))}
<p>Litpax की <a href="/catalogue#cat-inv">इन्वर्टर और सोलर बैटरी</a> देखें।</p>
''', cover='inv', category='हिंदी गाइड', language='hi', also=['इन्वर्टर के लिए लिथियम बैटरी','lithium battery for inverter in hindi','lithium inverter battery hindi','लिथियम बैटरी इन्वर्टर प्राइस']))

A.append(art(
'lithium battery for 3kw inverter', 'lithium-battery-for-3kw-5kw-inverter',
'Lithium battery for a 3 kW or 5 kW inverter: voltage and size',
'Lithium Battery for 3kW and 5kW Inverter | Litpax',
'Which lithium battery for a 3kW or 5kW inverter? Voltage (24V or 48V), how many kWh you need, backup hours and how to size it for homes and shops.',
'Larger 3 kW and 5 kW inverters need bigger batteries, usually at 24V or 48V. Here is how to size them.',
f'''
<p>A 3 kW or 5 kW inverter can run much more than a basic home inverter: several rooms, a fridge, pumps and sometimes an AC. It needs a battery with enough voltage and energy.</p>
<h2>Which voltage</h2>
{table(['Inverter','Common battery voltage','Litpax option'],[
['3 kW','24V or 48V','<a href="/products/inverter-battery-25-6v">25.6V</a> or <a href="/products/inverter-battery-51-2v">51.2V</a>'],
['5 kW','48V','<a href="/products/inverter-battery-51-2v">51.2V</a>'],
])}
<p>Higher voltage means lower current for the same power, so thinner cables and less heat.</p>
<h2>How much energy</h2>
{table(['Battery','Energy','Hours at 1.5 kW','Hours at 3 kW'],[
['25.6V 200Ah','5.12 kWh','about 2.7 h','about 1.4 h'],
['51.2V 100Ah','5.12 kWh','about 2.7 h','about 1.4 h'],
['51.2V 200Ah','10.24 kWh','about 5.5 h','about 2.7 h'],
['51.2V 300Ah','15.36 kWh','about 8.2 h','about 4.1 h'],
])}
<p>An inverter's kW rating is the maximum it can deliver, not what you use all the time. Size the battery for your real average load.</p>
<h2>Discharge current</h2>
<p>The battery and its BMS must supply the inverter's peak current. A 5 kW inverter on 48V can draw over 100A. Check the battery's continuous discharge rating.</p>
<p>For solar systems, see <a href="/blog/lithium-battery-for-5kw-solar-system">lithium battery for a 5kW solar system</a>.</p>
{faq(('Which battery is best for a 5kW inverter?','A 51.2V LiFePO₄ battery, typically 100–200Ah or more depending on backup hours.'),
('How many batteries for a 3kW inverter?','One 25.6V 200Ah or one 51.2V 100Ah lithium battery gives about 5 kWh; add more for longer backup.'),
('Can a 5kW inverter run on a 24V battery?','Most 5 kW inverters are 48V. Use the voltage your inverter specifies.'))}
{CTA['inv']}
''', cover='inv51', also=['lithium battery for inverter 3kw','lithium battery for inverter 5kw','lithium battery price 5kw','3kw lithium ion battery','lithium battery 3 kw','5kwh lithium battery','25 kva lithium battery price']))
