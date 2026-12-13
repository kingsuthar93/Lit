from cluster_common import *

A = []

A.append(art(
'lithium battery for scooty', 'lithium-battery-for-scooty-guide',
'Lithium battery for scooty: how to choose the right replacement pack',
'Lithium Battery for Scooty: 48V, 60V or 72V? | Litpax',
'Buying a lithium battery for your electric scooty? Match the voltage, choose Ah for your daily km, check BMS, charger and warranty. A simple guide.',
'An electric scooty battery must match your scooter\'s voltage and fit its battery box. Here is how to choose voltage, Ah, cells and warranty.',
f'''
<p>When people say "scooty battery" they usually mean the <strong>main battery of an electric scooter</strong>, not the small 12V starter battery of a petrol scooter. This guide is for electric scooters.</p>
<h2>Step 1: match the voltage</h2>
<p>Your scooter's motor and controller are built for one voltage. Check the label on the old battery, the controller or the user manual.</p>
{table(['Scooter type','Battery voltage','Litpax pack'],[
['Most low- and mid-speed scooters','48V','<a href="/products/electric-bike-battery-48v">48V Electric Bike Battery</a>'],
['Many city scooters','60V','<a href="/products/electric-bike-battery-60v">60V Electric Bike Battery</a>'],
['High-speed scooters (72V class)','72V / 74V','<a href="/products/electric-bike-battery-74v">74V Electric Bike Battery</a>'],
])}
<p>Never fit a higher-voltage battery without a matching controller.</p>
<h2>Step 2: choose Ah for your daily ride</h2>
<p>More Ah means more range. A rough rule: a scooter uses about 25–35 Wh per km. Energy in Wh = volts × Ah.</p>
{table(['Battery','Energy','Rough range'],[
['48V 24Ah','about 1.15 kWh','35 – 45 km'],['48V 30Ah','about 1.44 kWh','40 – 55 km'],
['60V 30Ah','about 1.8 kWh','50 – 70 km'],['60V 40Ah','about 2.4 kWh','65 – 90 km'],
['72V 40Ah','about 2.9 kWh','80 – 110 km'],
])}
<p>Rider weight, speed, roads and tyre pressure change these numbers. Litpax packs come in multiple Ah options, built 9P to 20P, so we can match your daily distance and battery box.</p>
<h2>Step 3: check what is inside</h2>
<ul>
<li><strong>Cells:</strong> Litpax scooter packs use NMC lithium-ion 18650 cells, rated 800–1,200 cycles.</li>
<li><strong>BMS:</strong> protection against over-charge, deep discharge, short circuit and heat.</li>
<li><strong>Size and connector:</strong> must fit the box and plug into your scooter.</li>
<li><strong>Charger:</strong> a lithium charger at the right voltage.</li>
<li><strong>Warranty:</strong> Litpax scooter packs carry 12–36 months depending on the model.</li>
</ul>
<h2>Lithium vs lead-acid in a scooty</h2>
<p>A lithium pack is much lighter, charges faster and lasts more cycles. See <a href="/blog/lithium-vs-lead-acid-scooty-battery">lithium vs lead-acid scooty battery</a>.</p>
{faq(('Which lithium battery is best for scooty?','The one that matches your scooter voltage, fits its battery box, has a proper BMS and charger, and gives enough Ah for your daily km.'),
('Can I put a lithium battery in a lead-acid scooty?','Usually yes, at the same voltage, with a lithium charger and a pack sized for the box.'),
('How many km does a 60V scooty battery run?','A 60V 30Ah pack typically gives about 50–70 km per charge, depending on rider, speed and roads.'))}
{CTA['scoot']}
''', cover='scoot60', category='Buying guides', also=['lithium battery for electric scooter','lithium battery for ev scooter','lithium battery for electric scooty','lithium battery for ev scooty','which lithium battery is best for electric scooter','lithium battery scooty','lithium battery for two wheeler']))

A.append(art(
'lithium battery price for scooty', 'electric-scooter-lithium-battery-price-india',
'Electric scooter lithium battery price in India: 48V, 60V and 72V',
'Electric Scooter Battery Price: 48V, 60V, 72V | Litpax',
'What does an electric scooter lithium battery cost in India? Typical prices for 48V, 60V and 72V packs, what changes the price and how to compare quotes.',
'Typical market prices for 48V, 60V and 72V scooter batteries in India, and the cells, BMS and warranty differences behind them.',
f'''
<p>Replacing an electric scooter battery is often the biggest repair bill an owner faces. Prices vary a lot, because "60V 30Ah" can mean very different cells, BMS and warranty.</p>
<h2>Typical market prices</h2>
{table(['Pack','Typical price range (Dec 2026)'],[
['48V 24–30Ah lithium','about ₹18,000 – ₹27,000'],
['60V 30Ah lithium','about ₹15,000 – ₹35,000'],
['60V 40Ah lithium','higher than 30Ah, roughly in proportion to Ah'],
['72V 40–45Ah lithium','around ₹55,000 – ₹60,000'],
])}
{PRICE_NOTE}
<h2>Why two "60V 30Ah" packs cost differently</h2>
<ul>
<li><strong>Cells:</strong> new branded cells cost more than unbranded or reused ones.</li>
<li><strong>Chemistry:</strong> NMC is lighter; LiFePO₄ packs are heavier but rated for more cycles.</li>
<li><strong>BMS quality:</strong> current rating, balancing and temperature protection.</li>
<li><strong>Build:</strong> welding, case, insulation and connector.</li>
<li><strong>Warranty:</strong> 12 months versus 36 months is a big difference in risk.</li>
<li><strong>Charger:</strong> included or not.</li>
</ul>
<h2>How to compare quotes</h2>
<ol>
<li>Convert to energy: volts × Ah (60V 30Ah = 1.8 kWh).</li>
<li>Divide price by kWh to compare value.</li>
<li>Ask cell type, cycle rating and warranty in writing.</li>
<li>Check the pack fits your battery box and connector.</li>
</ol>
<p>For help choosing, read <a href="/blog/lithium-battery-for-scooty-guide">lithium battery for scooty</a>. For 60V specifically, see <a href="/blog/60v-30ah-lithium-battery-price-range-km">60V 30Ah battery price and range</a>.</p>
{faq(('What is the price of a 60V lithium battery for electric scooter?','A 60V 30Ah pack typically lists between about ₹15,000 and ₹35,000 in India (December 2026), depending on cells, BMS and warranty.'),
('Why are some scooter batteries very cheap?','Usually because of lower-grade or reused cells, a basic BMS or a short warranty.'),
('Does Litpax sell scooter batteries directly?','Yes, through dealers and directly. Send an enquiry with your scooter model and voltage.'))}
{CTA['scoot']}
''', cover='scoot60', category='Buying guides', also=['lithium battery price scooty ke liye','lithium battery scooty price','electric scooter battery price','electric scooter battery price india','lithium battery price for electric scooter','60v lithium battery price','lithium battery price ev scooty','scooty battery lithium price','lithium battery for scooty price']))

A.append(art(
'60v 30ah lithium battery price', '60v-30ah-lithium-battery-price-range-km',
'60V 30Ah lithium battery: price, range in km and charging time',
'60V 30Ah Lithium Battery: Price, Range & Charging | Litpax',
'60V 30Ah lithium battery for electric scooters: typical price in India, how many km it runs, energy in kWh, charging time and weight. Plus 40Ah and 45Ah.',
'The 60V 30Ah pack is the most common scooter battery in India. Here is what it costs, how far it goes and how long it takes to charge.',
f'''
<p>60V 30Ah is one of the most searched scooter batteries in India. Here are the numbers owners ask about most.</p>
<h2>Key numbers</h2>
{table(['Item','60V 30Ah','60V 40Ah','60V 45Ah'],[
['Energy','about 1.8 kWh','about 2.4 kWh','about 2.7 kWh'],
['Rough range','50 – 70 km','65 – 90 km','75 – 100 km'],
['Charge time, 5A charger','about 6 – 7 hours','about 8 – 9 hours','about 9 – 10 hours'],
['Charge time, 8A charger','about 4 hours','about 5 – 5.5 hours','about 6 hours'],
])}
<p>Range assumes about 25–35 Wh per km. Heavier riders, high speed and slopes reduce it.</p>
<h2>Price</h2>
<p>60V 30Ah lithium packs typically list between about <strong>₹15,000 and ₹35,000</strong> in India (December 2026). The spread comes from cell quality, BMS, build and warranty.</p>
{PRICE_NOTE}
<h2>NMC or LiFePO₄ at 60V?</h2>
<ul>
<li><strong>NMC (16S):</strong> compact and light; Litpax's 60V scooter pack is NMC 18650, 16S, rated 800–1,200 cycles.</li>
<li><strong>LiFePO₄ (about 19S–20S):</strong> heavier and bigger for the same energy, more cycles.</li>
</ul>
<p>Most scooter battery boxes are designed around compact NMC packs.</p>
<h2>Voltage chart</h2>
<p>A 16S NMC 60V pack reads about 67.2V full and about 48V at cut-off. See the <a href="/blog/60v-lithium-battery-voltage-chart">60V voltage chart</a>.</p>
{faq(('How many km does a 60V 30Ah battery run?','Typically about 50–70 km per charge on a city scooter.'),
('What is the price of a 60V 30Ah lithium battery?','About ₹15,000–₹35,000 in India as of December 2026, depending on quality and warranty.'),
('How long does a 60V 30Ah battery take to charge?','About 6–7 hours from empty with a 5A charger, or about 4 hours with an 8A charger.'))}
{CTA['scoot']}
''', cover='scoot60', category='Buying guides', also=['60v 30ah lithium battery kitna km chalta hai','60v 30ah lithium battery range','60v 30ah lithium battery mileage','60v 40ah lithium battery km range','60v 45ah lithium battery range','60v 30ah lithium battery charging time','60v 30ah lithium battery in kwh','60v 20ah lithium battery price']))

A.append(art(
'48v lithium battery full charge voltage', '48v-lithium-battery-voltage-chart',
'48V scooter lithium battery voltage chart: full charge, nominal and cut-off',
'48V Lithium Battery Voltage Chart (Scooter) | Litpax',
'48V electric scooter lithium battery voltage chart: full charge 54.6V, nominal, cut-off and approximate percentage. For 13S NMC packs, with charging tips.',
'Full charge, nominal and cut-off voltage for a 48V electric scooter lithium battery, with an approximate charge-percentage table.',
f'''
<p>A 48V electric scooter battery is not exactly 48V all the time. Its voltage rises when charged and falls as you ride. Knowing the numbers helps you read your meter and spot a problem.</p>
<h2>48V NMC scooter battery (13S)</h2>
<p>The Litpax <a href="/products/electric-bike-battery-48v">48V Electric Bike Battery</a> uses 13 NMC cells in series (13S). Each cell is about 4.2V full, 3.7V nominal and 3.0V empty.</p>
{table(['State','Per cell','48V pack (13S)'],[
['Full charge','4.20V','54.6V'],['Nominal','3.70V','about 48.1V'],['Low','3.40V','about 44.2V'],['BMS cut-off (typical)','3.00V','about 39V'],
])}
<h2>Approximate charge percentage (at rest)</h2>
{table(['Charge','48V pack voltage (approx.)'],[
['100%','54.6V'],['80%','about 52.0V'],['60%','about 50.0V'],['40%','about 48.4V'],['20%','about 46.8V'],['0%','about 42V and below'],
])}
<p>Read voltage after the scooter has rested for 30 minutes. While riding, voltage dips under load.</p>
<h2>Charging voltage and charger</h2>
<ul>
<li>Use a 48V lithium charger rated 54.6V for a 13S NMC pack.</li>
<li>A LiFePO₄ "48V" pack (15S or 16S) needs a different charger; check the label.</li>
<li>Never use a lead-acid charger on a lithium pack.</li>
</ul>
<h2>When the numbers look wrong</h2>
<ul>
<li>Full charge below about 53V may mean a weak cell group or a charger problem.</li>
<li>Voltage dropping fast under light load can mean ageing cells.</li>
<li>Call <a href="/service">Litpax service</a> with the readings for help.</li>
</ul>
{faq(('What is the full charge voltage of a 48V lithium battery?','For a 13S NMC scooter pack it is 54.6V.'),
('What is the cut-off voltage of a 48V lithium battery?','Typically around 39V for a 13S NMC pack, set by the BMS.'),
('Is 52V okay for a 48V battery?','At rest, about 52V is roughly 80% charged for a 13S NMC pack.'))}
{CTA['scoot']}
''', cover='scoot48', also=['48v lithium battery cut off voltage','48v lithium battery voltage chart','48v lithium battery charging voltage','48v lithium battery voltage range','48v lithium battery voltage to percentage','48v lithium ion battery voltage chart','48v lithium battery soc chart']))

A.append(art(
'60v lithium battery voltage chart', '60v-lithium-battery-voltage-chart',
'60V scooter lithium battery voltage chart: full charge, nominal and cut-off',
'60V Lithium Battery Voltage Chart & Cut-off | Litpax',
'60V lithium battery voltage chart for electric scooters: full charge 67.2V, nominal, cut-off and approximate percentage for 16S NMC packs, plus LiFePO4 notes.',
'Full charge, nominal and cut-off voltage for a 60V electric scooter lithium battery, with a percentage table and charger tips.',
f'''
<p>60V scooter batteries are usually 16 NMC cells in series (16S). Their voltage changes from about 67V when full to about 48V when empty.</p>
<h2>60V NMC scooter battery (16S)</h2>
{table(['State','Per cell','60V pack (16S)'],[
['Full charge','4.20V','67.2V'],['Nominal','3.70V','about 59.2V'],['Low','3.40V','about 54.4V'],['BMS cut-off (typical)','3.00V','about 48V'],
])}
<p>The Litpax <a href="/products/electric-bike-battery-60v">60V Electric Bike Battery</a> is a 16S NMC 18650 pack.</p>
<h2>Approximate charge percentage (at rest)</h2>
{table(['Charge','60V pack voltage (approx.)'],[
['100%','67.2V'],['80%','about 64.0V'],['60%','about 61.6V'],['40%','about 59.6V'],['20%','about 57.6V'],['0%','about 52V and below'],
])}
<h2>LiFePO₄ "60V" packs are different</h2>
<p>A 60V LiFePO₄ pack is usually 19 or 20 cells. For example, the Litpax 60V <em>e-rickshaw</em> battery (19S LiFePO₄) charges to 69.35V. Do not use a NMC scooter chart for it.</p>
<h2>Low voltage problems</h2>
<ul>
<li>If the scooter cuts out with plenty of "%" left, a cell group may be weak.</li>
<li>If a full charge reads below about 65V, check the charger.</li>
<li>Write down the readings and call <a href="/service">Litpax service</a>.</li>
</ul>
{faq(('What is the full charge voltage of a 60V lithium battery?','67.2V for a 16S NMC scooter pack.'),
('What is the minimum voltage of a 60V lithium battery?','The BMS usually cuts off around 48V for a 16S NMC pack.'),
('What charger does a 60V lithium battery need?','A 60V lithium charger with 67.2V output for a 16S NMC pack.'))}
{CTA['scoot']}
''', cover='scoot60', also=['60v lithium battery cut off voltage','60v lithium battery full charge voltage','60v lithium battery charging voltage','60v lithium battery low voltage','60v lithium battery max voltage','60v lithium battery minimum voltage','60v lithium battery percentage','60v lithium ion battery voltage chart']))

A.append(art(
'72v lithium battery', '72v-lithium-battery-for-electric-scooter',
'72V lithium battery for high-speed electric scooters: what to know',
'72V Lithium Battery for Electric Scooter | Litpax',
'72V class lithium battery for high-speed electric scooters: voltage, energy, range, price range and what your controller and charger need. Litpax 74V pack.',
'High-speed electric scooters use 72V-class batteries. Here is how they differ from 48V and 60V packs and what to check before buying.',
f'''
<p>Faster electric scooters and motorcycles often use a <strong>72V-class</strong> battery. Litpax builds this as the <a href="/products/electric-bike-battery-74v">74V Electric Bike Battery</a>: 20 NMC cells in series (20S), nominal 74V.</p>
<h2>Why "72V" and "74V" are the same class</h2>
<p>20 NMC cells × 3.7V = 74V nominal. Many sellers call this a 72V battery. Full charge is 84V (20 × 4.2V) and the BMS usually cuts off around 60V.</p>
{table(['Item','72V-class pack (20S NMC)'],[
['Full charge','84V'],['Nominal','74V'],['Typical cut-off','about 60V'],['Energy at 40Ah','about 3.0 kWh'],['Rough range at 40Ah','about 80 – 110 km'],
])}
<h2>Benefits of a higher voltage</h2>
<ul>
<li>Higher top speed and stronger acceleration with a matching motor.</li>
<li>Less current for the same power, so less heat in cables.</li>
<li>More energy per Ah, so more range.</li>
</ul>
<h2>Price</h2>
<p>72V 40–45Ah lithium packs typically list around ₹55,000–₹60,000 in India (December 2026), depending on cells and warranty.</p>
{PRICE_NOTE}
<h2>Before you buy</h2>
<ul>
<li>Your controller and motor must be rated for 72V-class.</li>
<li>Use a charger with 84V output for a 20S NMC pack.</li>
<li>Check battery box size: more cells need more space.</li>
<li>Litpax 74V packs carry 12–36 months warranty depending on the model.</li>
</ul>
{faq(('Is a 74V battery the same as 72V?','Yes, for 20-cell NMC packs. 74V is the nominal voltage; many sellers label it 72V.'),
('Can I put a 72V battery in a 60V scooter?','Only if the controller and motor are rated for it. Otherwise it can damage them.'),
('What is the full charge voltage of a 72V lithium battery?','84V for a 20S NMC pack.'))}
{CTA['scoot']}
''', cover='scoot74', also=['74 volt lithium battery','74v lithium battery scooter','lithium battery for scooter 72 volt','lithium battery for electric scooter 72v','74v battery','battery 74v','electric scooter battery price 72 volt','72v lithium battery']))

A.append(art(
'electric scooter battery life', 'electric-scooter-battery-life-km-years',
'Electric scooter battery life: how many years and km it really lasts',
'Electric Scooter Battery Life: Years & km | Litpax',
'How long does an electric scooter battery last? Cycle life, years of use, km over its life and simple habits that make a lithium scooter battery last longer.',
'An electric scooter battery is rated in cycles. Here is what that means in years and kilometres, and how to make it last longer.',
f'''
<p>Battery life is measured in <strong>charge cycles</strong>: one full charge and discharge. Litpax scooter packs (NMC 18650) are rated <strong>800–1,200 cycles</strong>.</p>
<h2>From cycles to years and km</h2>
{table(['Daily riding','Cycles per year (approx.)','Years to 800–1,200 cycles'],[
['20 km a day on a 50 km battery','about 150','5 – 8 years'],
['40 km a day on a 50 km battery','about 290','3 – 4 years'],
['60 km a day on a 70 km battery','about 315','2.5 – 4 years'],
])}
<p>A partial charge counts as part of a cycle. Over its life a 60V 30Ah pack can cover roughly 50,000–80,000 km at typical range, before it falls to around 70–80% of its original capacity.</p>
<h2>What shortens battery life</h2>
<ul>
<li>Running to 0% often.</li>
<li>Leaving it fully charged in heat for days.</li>
<li>Charging right after a hot ride.</li>
<li>Using a wrong or cheap charger.</li>
<li>Water entering the pack or connector.</li>
</ul>
<h2>Habits that help</h2>
<ul>
<li>Recharge at 20–30% rather than running flat.</li>
<li>Park in shade; let the pack cool before charging.</li>
<li>Store at around 50% if the scooter will stand for weeks.</li>
<li>Use only the matched lithium charger.</li>
</ul>
<h2>Signs it is time to check</h2>
<p>A sudden drop in range, the scooter cutting out under load, or a swollen case. Call <a href="/service">Litpax service</a>.</p>
{faq(('How many years does an electric scooter battery last?','Typically about 3–6 years depending on daily km and care, for a pack rated 800–1,200 cycles.'),
('How many km does a scooter battery last in its life?','Roughly 50,000–80,000 km for a 60V 30Ah pack, depending on use.'),
('Should I charge my scooter battery every day?','Charging when it reaches 20–30% is better than running it flat.'))}
{CTA['scoot']}
''', cover='scoot48', also=['electric scooter battery life in km','electric scooter battery life and price','lithium battery life','lithium battery life in years','lithium battery life cycle','battery life','scooty battery life']))

A.append(art(
'electric scooter battery replacement cost', 'electric-scooter-battery-replacement-cost',
'Electric scooter battery replacement cost: when to replace and what to pay',
'Electric Scooter Battery Replacement Cost | Litpax',
'Electric scooter battery replacement cost in India: typical prices by voltage, signs you need a new battery, repair vs replace, and how to avoid overpaying.',
'Thinking of replacing your scooter battery? Typical costs, the signs it is due, and when a repair is enough.',
f'''
<p>Most electric scooter owners replace the main battery once or twice in the scooter's life. Knowing the typical cost and the warning signs helps you plan.</p>
<h2>Typical replacement cost</h2>
{table(['Scooter battery','Typical pack price (Dec 2026)'],[
['48V 24–30Ah lithium','about ₹18,000 – ₹27,000'],
['60V 30Ah lithium','about ₹15,000 – ₹35,000'],
['72V 40–45Ah lithium','around ₹55,000 – ₹60,000'],
])}
{PRICE_NOTE}
<h2>Signs you need a new battery</h2>
<ul>
<li>Range has dropped below about 60–70% of what it was.</li>
<li>The scooter cuts out under load even with charge showing.</li>
<li>The pack takes much longer to charge, or stops charging.</li>
<li>Swelling, heat or a burning smell: stop using it and call service.</li>
</ul>
<h2>Repair or replace?</h2>
<p>A pack with one weak cell group or a failed BMS can sometimes be repaired. A pack where most cells have aged is better replaced. A technician can test cell groups and tell you which applies.</p>
<h2>Upgrade while you replace</h2>
<ul>
<li>Choose more Ah if your box has space, for more range.</li>
<li>Switch from lead-acid to lithium at the same voltage.</li>
<li>Ask for a longer warranty.</li>
</ul>
<p>Litpax builds <a href="/products/e-mobility">48V, 60V and 74V scooter packs</a> in multiple Ah options to fit common battery boxes.</p>
{faq(('How much does it cost to replace an electric scooter battery?','In India, a 60V 30Ah lithium pack typically costs about ₹15,000–₹35,000 (December 2026), and a 48V pack about ₹18,000–₹27,000.'),
('Can a scooter battery be repaired?','Sometimes, if only a cell group or the BMS has failed. A test shows whether repair makes sense.'),
('Can I get more range with the replacement?','Yes, if a higher-Ah pack fits your battery box at the same voltage.'))}
{CTA['scoot']}
''', cover='scoot60', category='Buying guides', also=['electric scooter battery repair near me','lithium battery replacement','scooty battery replacement']))

A.append(art(
'lithium battery vs lead acid battery in scooty', 'lithium-vs-lead-acid-scooty-battery',
'Lithium vs lead-acid battery in a scooty: which is better?',
'Lithium vs Lead-Acid Scooty Battery: Which Is Better? | Litpax',
'Lithium or lead-acid for your electric scooty? Compare weight, range, charging time, life and cost per km, and see when a lithium upgrade makes sense.',
'Electric scooters come with lead-acid or lithium batteries. Here is how they compare on weight, range, life and real cost.',
f'''
<p>Many budget electric scooters started with lead-acid batteries. Most owners who replace them now move to lithium. Here is why.</p>
<h2>Side by side (60V example)</h2>
{table(['','Lead-acid (5 × 12V)','Lithium NMC pack'],[
['Weight','about 50 – 70 kg','about 10 – 15 kg'],
['Usable energy','about half the label','80 – 90% of the label'],
['Charging time','8 – 10 hours','about 4 – 7 hours'],
['Cycle life','a few hundred','800 – 1,200 (Litpax NMC)'],
['Maintenance','check terminals, sulphation','none'],
])}
<h2>Where lithium wins</h2>
<ul>
<li><strong>Range:</strong> lighter scooter and more usable energy.</li>
<li><strong>Pickup:</strong> voltage stays higher under load.</li>
<li><strong>Life:</strong> more cycles before replacement.</li>
<li><strong>Charging:</strong> faster, and fine to top up any time.</li>
</ul>
<h2>Where lead-acid still makes sense</h2>
<p>If the scooter is used very little and the budget is tight, lead-acid costs less upfront. Over a few years of regular use, lithium usually costs less per km.</p>
<h2>Switching to lithium</h2>
<ol>
<li>Keep the same voltage (48V, 60V or 72V).</li>
<li>Choose a pack that fits the battery box.</li>
<li>Replace the charger with a lithium charger.</li>
<li>Ask the dealer to check the meter reading.</li>
</ol>
{faq(('Which is better for scooty, lithium or lead-acid?','For regular riding, lithium: it is lighter, charges faster and lasts more cycles.'),
('Can I replace lead-acid with lithium in my scooty?','Yes, at the same voltage, with a lithium charger and a pack that fits the box.'),
('Is a lithium scooter battery worth the price?','For daily riders, usually yes, because of longer life and lower cost per km.'))}
{CTA['scoot']}
''', cover='scoot48', category='Comparisons', also=['lead acid battery vs lithium ion battery for electric scooter','which battery is best for electric scooter lead acid or lithium','lead acid vs lithium battery ebike','lithium battery vs lead acid battery in scooty']))

A.append(art(
'60v lithium battery charging time', 'electric-scooter-battery-charging-time-charger',
'Electric scooter battery charging time and the right charger',
'Scooter Battery Charging Time & Charger Guide | Litpax',
'How long does an electric scooter lithium battery take to charge? Charging time by Ah and charger amps, charger voltages for 48V, 60V and 72V, and safe habits.',
'Work out how long your scooter battery takes to charge, which charger it needs, and how to charge safely at home.',
f'''
<p>Charging time depends on two things: battery capacity (Ah) and charger current (A). <strong>Hours ≈ Ah ÷ charger amps</strong>, plus up to an hour for the final balancing stage.</p>
<h2>Charging time table</h2>
{table(['Battery','3A charger','5A charger','8A charger'],[
['24Ah','about 8 h','about 5 h','about 3.5 h'],
['30Ah','about 10 h','about 6 – 7 h','about 4 h'],
['40Ah','about 13 h','about 8 – 9 h','about 5 – 5.5 h'],
])}
<h2>Charger voltage for NMC packs</h2>
{table(['Battery','Charger output'],[['48V (13S)','54.6V'],['60V (16S)','67.2V'],['72V class (20S)','84V']])}
<p>LiFePO₄ packs need different voltages. Always match the charger to the label on your battery.</p>
<h2>Faster charging: good or bad?</h2>
<p>A higher-current charger saves time, but every pack has a maximum charge current. Charging faster than the pack's rating heats the cells and shortens life. Ask before buying a faster charger.</p>
<h2>Safe charging at home</h2>
<ul>
<li>Charge on a hard surface, away from curtains and fuel.</li>
<li>Do not charge right after a hot ride; wait a little.</li>
<li>Use a proper socket, not a loose extension.</li>
<li>Unplug once full if your charger does not switch off.</li>
<li>Stop if the pack is hot, swollen or smells, and call <a href="/service">service</a>.</li>
</ul>
{faq(('How long does a 60V 30Ah battery take to charge?','About 6–7 hours from empty with a 5A charger, or about 4 hours with an 8A charger.'),
('Can I use any 60V charger?','No. It must be a lithium charger with the right output voltage for your pack (67.2V for 16S NMC).'),
('Is it okay to charge overnight?','With a proper lithium charger and BMS it is common, but charge in a safe place and unplug when full if possible.'))}
{CTA['scoot']}
''', cover='scoot60', also=['48v lithium battery charging time','60v 40ah lithium battery charging time','electric scooter battery charging at home','lithium battery charging time','60v lithium battery charger price','48v lithium battery charger']))

A.append(art(
'lifepo4 battery electric scooter', 'lifepo4-vs-nmc-electric-scooter-battery',
'LiFePO₄ vs NMC for electric scooters: which battery chemistry to choose',
'LiFePO4 vs NMC Battery for Electric Scooter | Litpax',
'LiFePO4 or NMC for an electric scooter? Compare weight, size, cycle life, safety and cost, and see which chemistry fits a scooter battery box best.',
'Scooter batteries come in NMC and LiFePO₄. Here is how they differ in weight, size, life and safety.',
f'''
<p>Two lithium chemistries are common in Indian scooter batteries: <strong>NMC</strong> (nickel manganese cobalt) and <strong>LiFePO₄</strong> (lithium iron phosphate, LFP).</p>
<h2>Comparison</h2>
{table(['','NMC','LiFePO₄'],[
['Cell voltage','3.7V nominal','3.2V nominal'],
['Energy per kg','higher','lower'],
['Size for same energy','smaller','larger'],
['Cycle life','about 800 – 1,200 (Litpax NMC packs)','typically higher'],
['Heat tolerance','good with a proper BMS','very good'],
['Cells for 60V','16 in series','19 – 20 in series'],
])}
<h2>Why most scooters use NMC</h2>
<p>A scooter battery box is small. NMC packs more energy into less space and weight, so the scooter keeps its range and handling. Litpax <a href="/products/e-mobility">48V, 60V and 74V scooter packs</a> use NMC 18650 cells.</p>
<h2>When LiFePO₄ makes sense</h2>
<ul>
<li>Delivery scooters doing very high daily km, where more cycles matter.</li>
<li>Vehicles with a larger battery space.</li>
<li>Three-wheelers and inverters, where weight matters less: Litpax uses LiFePO₄ for its <a href="/products/3-wheeler">e-rickshaw</a> and <a href="/catalogue#cat-inv">inverter</a> batteries.</li>
</ul>
<h2>Safety</h2>
<p>Both are safe in a well-built pack with a good BMS, correct charger and proper handling. LiFePO₄ is more tolerant of heat and abuse.</p>
{faq(('Which is better for electric scooter, LiFePO4 or NMC?','For most scooters, NMC, because it is lighter and smaller. LiFePO₄ suits high-km fleets and vehicles with more battery space.'),
('Can I replace an NMC scooter battery with LiFePO4?','Only with a pack built for your controller voltage and charger, and if it fits the box.'),
('Is NMC safe in Indian heat?','Yes, in a quality pack with a good BMS, the right charger and sensible parking in shade.'))}
{CTA['scoot']}
''', cover='scoot60', category='Comparisons', also=['lifepo4 battery ev scooter','lifepo4 battery electric scooter','60v lithium phosphate battery','lfp bike battery','electric bike lfp battery','lithium phosphate battery for bike']))

A.append(art(
'lithium battery not working scooter', 'scooter-lithium-battery-problems-not-charging',
'Scooter lithium battery problems: not charging, cutting out and draining fast',
'Scooter Lithium Battery Not Charging? Fixes | Litpax',
'Electric scooter lithium battery not charging, cutting out or draining fast? Common causes, simple checks you can do safely, and when to call service.',
'Common electric scooter battery problems, the safe checks you can do yourself, and when to stop and call a technician.',
f'''
<p>Most scooter battery problems come from the charger, connectors or the BMS protecting the cells. Here are the common symptoms and what to check. Never open a lithium pack yourself.</p>
<h2>Symptoms and likely causes</h2>
{table(['Symptom','Likely cause','What you can check'],[
['Not charging at all','Charger fault, fuse, BMS in protection','Charger light, socket, cable and plug pins'],
['Charges but range is low','Aged cells, one weak cell group','Compare with range when new'],
['Cuts out on climbs','BMS over-current or a weak cell group','Does it work on flat roads?'],
['Shows full, then drops fast','Cell imbalance or ageing','Fully charge once and recheck'],
['Battery gets hot','Over-current, damaged cell','Stop using it, call service'],
])}
<h2>Safe checks</h2>
<ol>
<li>Try the charger on another socket; check its indicator light.</li>
<li>Look for bent, burnt or loose pins in the charge port and main connector.</li>
<li>After a deep discharge, leave the charger connected for a while; some BMS units wake slowly.</li>
<li>Check that the battery is the right voltage for the charger.</li>
</ol>
<h2>Stop and call a technician if</h2>
<ul><li>the pack is swollen, very hot or smells of burning;</li><li>there is liquid, smoke or sparking;</li><li>the scooter was submerged in water.</li></ul>
<p>Litpax owners can call the 24×7 <a href="/service">service helpline</a>. Keep the serial number and invoice ready.</p>
{faq(('Why is my electric scooter battery not charging?','Most often a charger, fuse or connector fault, or the BMS has gone into protection after a deep discharge.'),
('Why does my scooter battery drain fast?','Usually ageing cells or a weak cell group. A technician can test it.'),
('Can I open the battery to repair it?','No. Opening a lithium pack is dangerous and voids the warranty.'))}
{CTA['svc']}
''', cover='scoot48', also=['lithium battery not working','lithium battery draining fast','lithium battery troubleshooting','48v lithium battery won\'t charge','lithium battery issues','lithium battery losing charge','60v lithium battery repair']))

A.append(art(
'स्कूटी की लिथियम बैटरी', 'scooty-lithium-battery-kitne-ki-aati-hai',
'स्कूटी की लिथियम बैटरी कितने की आती है? 48V, 60V और 72V के दाम',
'स्कूटी लिथियम बैटरी कीमत: 48V, 60V, 72V | Litpax',
'इलेक्ट्रिक स्कूटी की लिथियम बैटरी कितने की आती है? 48V, 60V और 72V के आम दाम, कितने किलोमीटर चलती है और खरीदने से पहले क्या देखें।',
'इलेक्ट्रिक स्कूटी की लिथियम बैटरी के आम दाम, रेंज और सही बैटरी चुनने के आसान तरीके।',
f'''
<p>इलेक्ट्रिक स्कूटी की बैटरी बदलनी हो तो सबसे पहला सवाल: <strong>कितने की आएगी?</strong> नीचे दिसंबर 2026 के आम बाज़ार दाम हैं।</p>
<h2>आम दाम</h2>
{table(['बैटरी','आम दाम (दिसंबर 2026)','अंदाज़न रेंज'],[
['48V 24–30Ah लिथियम','लगभग ₹18,000 – ₹27,000','35 – 55 किमी'],
['60V 30Ah लिथियम','लगभग ₹15,000 – ₹35,000','50 – 70 किमी'],
['72V 40–45Ah लिथियम','लगभग ₹55,000 – ₹60,000','80 – 110 किमी'],
])}
<p><em>ये बाज़ार के आम दाम हैं, Litpax का रेट नहीं। आज का दाम जानने के लिए <a href="/contact">पूछताछ भेजें</a>।</em></p>
<h2>सही बैटरी कैसे चुनें</h2>
<ul>
<li><strong>वोल्टेज मिलाएं:</strong> पुरानी बैटरी या कंट्रोलर पर लिखा वोल्टेज (48V, 60V या 72V) ही लें।</li>
<li><strong>Ah चुनें:</strong> ज़्यादा Ah = ज़्यादा किलोमीटर।</li>
<li><strong>साइज़:</strong> बैटरी बॉक्स में फिट होनी चाहिए।</li>
<li><strong>चार्जर:</strong> लिथियम चार्जर ही इस्तेमाल करें।</li>
<li><strong>वारंटी:</strong> Litpax स्कूटर बैटरी पर मॉडल के हिसाब से 12–36 महीने।</li>
</ul>
<h2>दाम अलग-अलग क्यों?</h2>
<p>सेल की क्वालिटी, BMS, बनावट और वारंटी से दाम बदलता है। बहुत सस्ती बैटरी में अक्सर पुराने या कमज़ोर सेल होते हैं।</p>
{faq(('60 वोल्ट लिथियम बैटरी कितने की आती है?','60V 30Ah स्कूटर बैटरी आमतौर पर ₹15,000 से ₹35,000 के बीच मिलती है (दिसंबर 2026)।'),
('48 वोल्ट लिथियम बैटरी की कीमत क्या है?','48V 24–30Ah बैटरी आमतौर पर ₹18,000 से ₹27,000 के बीच होती है।'),
('क्या लेड-एसिड स्कूटी में लिथियम लग सकती है?','हां, उसी वोल्टेज की लिथियम बैटरी और लिथियम चार्जर के साथ।'))}
<p>Litpax की <a href="/products/e-mobility">48V, 60V और 74V स्कूटर बैटरी</a> देखें।</p>
''', cover='scoot60', category='हिंदी गाइड', language='hi', also=['लिथियम बैटरी 72 वोल्ट की कीमत','लिथियम बैटरी 48 वोल्ट की कीमत','लिथियम बैटरी 60 वोल्ट की कीमत','60 v lithium battery ki kimat','60 v lithium battery ka price','60 volt lithium battery scooty price','इलेक्ट्रिक बाइक बैटरी प्राइस','इलेक्ट्रिक बाइक बैटरी की कीमत']))

A.append(art(
'60 वोल्ट लिथियम बैटरी कितने किलोमीटर चलती है', '60-volt-lithium-battery-kitne-km-chalti-hai',
'60 वोल्ट लिथियम बैटरी कितने किलोमीटर चलती है?',
'60V लिथियम बैटरी कितने किलोमीटर चलती है? | Litpax',
'60 वोल्ट लिथियम स्कूटर बैटरी एक चार्ज में कितने किलोमीटर चलती है? 30Ah, 40Ah, 45Ah का अंदाज़ा, चार्जिंग समय और रेंज बढ़ाने के तरीके।',
'60V 30Ah, 40Ah और 45Ah स्कूटर बैटरी की अंदाज़न रेंज, चार्जिंग समय और रेंज बढ़ाने के आसान तरीके।',
f'''
<p>60 वोल्ट की लिथियम बैटरी शहर की इलेक्ट्रिक स्कूटी में सबसे आम है। एक चार्ज में यह कितना चलेगी, यह Ah, सवार के वज़न, स्पीड और सड़क पर निर्भर करता है।</p>
<h2>अंदाज़न रेंज</h2>
{table(['बैटरी','ऊर्जा','एक चार्ज में','5A चार्जर से चार्जिंग'],[
['60V 30Ah','लगभग 1.8 kWh','50 – 70 किमी','लगभग 6–7 घंटे'],
['60V 40Ah','लगभग 2.4 kWh','65 – 90 किमी','लगभग 8–9 घंटे'],
['60V 45Ah','लगभग 2.7 kWh','75 – 100 किमी','लगभग 9–10 घंटे'],
])}
<p>यह अंदाज़ा 25–35 Wh प्रति किमी खर्च मानकर है।</p>
<h2>रेंज कम होने के कारण</h2>
<ul><li>तेज़ स्पीड पर लगातार चलाना</li><li>दो सवारी या भारी सामान</li><li>चढ़ाई</li><li>टायर में कम हवा</li><li>पुरानी बैटरी</li></ul>
<h2>रेंज बढ़ाने के तरीके</h2>
<ul><li>धीरे-धीरे स्पीड बढ़ाएं</li><li>टायर प्रेशर सही रखें</li><li>बैटरी 20–30% पर चार्ज करें, पूरी खाली न करें</li><li>छांव में खड़ी करें</li></ul>
<h2>फुल चार्ज वोल्टेज</h2>
<p>60V NMC बैटरी (16 सेल) फुल चार्ज पर लगभग 67.2V और खाली होने पर लगभग 48V दिखाती है। पूरी जानकारी: <a href="/blog/60v-lithium-battery-voltage-chart">60V वोल्टेज चार्ट</a>।</p>
{faq(('60V 30Ah बैटरी कितना चलती है?','आमतौर पर एक चार्ज में 50–70 किमी।'),
('60 वोल्ट बैटरी कितने घंटे में चार्ज होती है?','60V 30Ah बैटरी 5A चार्जर से लगभग 6–7 घंटे में खाली से फुल होती है।'),
('रेंज अचानक कम हो जाए तो?','चार्जर और कनेक्शन जांचें, फिर सर्विस हेल्पलाइन पर कॉल करें।'))}
<p>Litpax की <a href="/products/electric-bike-battery-60v">60V स्कूटर बैटरी</a> देखें।</p>
''', cover='scoot60', category='हिंदी गाइड', language='hi', also=['60v 30ah lithium battery kitna km chalta hai','lithium battery kitne kilometre chalti hai','60v battery','60v lithium battery range']))
