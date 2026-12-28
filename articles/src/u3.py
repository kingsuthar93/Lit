from cluster_common import *

B = {}

B['electric-scooter-battery-life-km-years'] = f'''
<p>A good electric scooter lithium battery usually lasts <strong>3 to 6 years</strong>, or roughly <strong>800 to 1,200 full charge cycles</strong>, before it falls to about 70–80% of its original range. On one charge, most scooters go somewhere between 50 and 120 km, depending on battery size, speed, rider weight and roads. How you charge, ride and park the scooter makes a big difference to both numbers.</p>
<p>This guide explains how to estimate your scooter's range and battery life, what wears a battery out early, and the signs that it is time for a replacement.</p>

<h2>Battery life in cycles and years</h2>
<p>Battery life is measured in <strong>cycles</strong>: one cycle is using and recharging the full capacity, in one go or across several partial charges. Litpax scooter packs use NMC 18650 cells and are rated for 800–1,200 cycles.</p>
{table(['How you ride','Full cycles per year (approx.)','Years to rated life (approx.)'],[
['Short city commute, 15–20 km a day','80 – 120','6+ years (calendar ageing limits it)'],
['Daily commute, 30–40 km','150 – 200','4 – 6 years'],
['Delivery work, 70–100 km a day','300 – 350','3 – 4 years'],
])}
<p>These are estimates. Heat, charging habits and the quality of the cells and BMS can move the result up or down.</p>

<h2>How many km per charge</h2>
<p>Range depends on the energy stored in the battery (volts × Ah gives Wh) and how much energy the scooter uses per km. Most city scooters use roughly <strong>20–35 Wh per km</strong>.</p>
{table(['Battery energy','At 25 Wh/km (gentle city riding)','At 35 Wh/km (faster, heavier riding)'],[
['about 1.2 kWh','about 48 km','about 34 km'],
['about 1.8 kWh','about 72 km','about 51 km'],
['about 2.4 kWh','about 96 km','about 69 km'],
['about 3.0 kWh','about 120 km','about 86 km'],
])}
<p>To work out your battery's energy, multiply its voltage by its Ah. A 60V 30Ah pack, for example, holds about 1.8 kWh. For voltage details, see <a href="/blog/60v-lithium-battery-voltage-chart">60V lithium battery voltage chart</a>.</p>

<h2>What changes your range day to day</h2>
<ul>
<li><strong>Speed:</strong> riding at 50 km/h uses much more energy than 30 km/h.</li>
<li><strong>Load:</strong> a pillion rider or heavy luggage cuts range.</li>
<li><strong>Tyre pressure:</strong> soft tyres add rolling resistance.</li>
<li><strong>Stop-start traffic:</strong> hard acceleration from every signal drains the battery faster.</li>
<li><strong>Hills and headwinds.</strong></li>
<li><strong>Temperature:</strong> cold mornings reduce available energy slightly; extreme heat ages the battery.</li>
<li><strong>Riding mode:</strong> eco modes limit power and extend range.</li>
</ul>

<h2>What shortens battery life</h2>
<ul>
<li><strong>Heat:</strong> parking in direct sun for hours, or charging right after a hot ride.</li>
<li><strong>Running to 0% often:</strong> deep discharges add stress.</li>
<li><strong>Leaving it at 100% in heat for long periods:</strong> NMC cells age faster when full and hot.</li>
<li><strong>Wrong or cheap chargers:</strong> unstable voltage or a lead-acid charger.</li>
<li><strong>Water entry:</strong> riding through deep water or washing with a pressure jet near the battery.</li>
<li><strong>Weak cells or BMS:</strong> unmatched cells drift apart and lose capacity early.</li>
</ul>

<h2>Habits that make the battery last longer</h2>
<ol>
<li>Charge with the charger made for your pack, and let the battery cool for 20–30 minutes after a ride first.</li>
<li>Recharge at 20–30% instead of waiting for empty.</li>
<li>Park in shade, and charge indoors in a ventilated spot.</li>
<li>If the scooter will stand unused for weeks, leave the battery at about 50–70% and top it up monthly.</li>
<li>Keep tyres at the right pressure and ride smoothly.</li>
<li>Get the scooter serviced so brakes and bearings do not drag.</li>
</ol>
<p>Charging advice in more detail: <a href="/blog/electric-scooter-battery-charging-time-charger">scooter battery charging time and charger</a>.</p>

<h2>Signs your scooter battery is wearing out</h2>
{table(['Sign','What it usually means'],[
['Range is down by a third or more on your usual route','capacity loss from age or a weak cell group'],
['Scooter slows or cuts out on climbs with charge showing','voltage sag from aged or unbalanced cells'],
['Battery charges unusually fast but runs out fast','reduced capacity'],
['Battery gets hot on normal rides','possible cell or connection fault'],
['Swelling, smell, hissing','stop using it immediately and call service'],
])}
<p>Before buying a new battery, have the old one checked. Sometimes a connector, fuse or BMS issue is the real cause. See <a href="/blog/scooter-lithium-battery-problems-not-charging">scooter lithium battery problems</a>.</p>

<h2>Lithium vs lead-acid scooter batteries</h2>
<p>Some budget scooters still use lead-acid batteries. They are cheaper but much heavier, give fewer km for the same space, and usually need replacing within one to two years of regular use. A lithium pack lasts several times longer and charges faster. Read <a href="/blog/lithium-vs-lead-acid-scooty-battery">lithium vs lead-acid scooty battery</a>.</p>

<h2>Replacement cost</h2>
<p>When the time comes, replacement cost depends on voltage, capacity, cells and warranty. Typical market prices in India (December 2026) are about ₹18,000–₹27,000 for a 48V 24–30Ah pack and ₹15,000–₹35,000 for a 60V 30Ah pack. These are market listings, not Litpax prices. More in <a href="/blog/electric-scooter-battery-replacement-cost">scooter battery replacement cost</a>.</p>

<h2>Litpax scooter batteries</h2>
<p>Litpax builds <a href="/products/electric-bike-battery-48v">48V</a>, <a href="/products/electric-bike-battery-60v">60V</a> and <a href="/products/electric-bike-battery-74v">74V</a> scooter packs from NMC 18650 cells in multiple Ah options, rated for 800–1,200 cycles, with 12–36 month warranties depending on the model.</p>

{faq(('How long does an electric scooter battery last?','Usually 3–6 years, or about 800–1,200 full cycles, depending on how much you ride and how you charge.'),
('How many km does an electric scooter battery give per charge?','Most give about 50–120 km, depending on battery size, speed, load and roads.'),
('How do I make my scooter battery last longer?','Use the right charger, avoid heat, recharge at 20–30% and do not leave it full in the sun.'),
('Is it bad to charge my scooter every day?','No. Daily partial charging is fine for lithium batteries.'),
('When should I replace my scooter battery?','When range drops by a third or more, or it cuts out on climbs with charge showing.'),
('Does fast riding reduce battery life?','It mainly reduces range per charge; heat from very hard riding can also add wear over time.'))}
{CTA['scoot']}
'''

B['e-cycle-battery-price-36v-guide'] = f'''
<p>Electric cycles in India mostly use <strong>24V or 36V lithium batteries</strong>, and some faster models use 48V. The price of an e-cycle battery depends mainly on its <strong>capacity (Ah)</strong>, the <strong>quality of the cells</strong>, the <strong>case type</strong> and whether a <strong>charger</strong> is included. A 36V 10Ah battery is a common size and gives roughly 30–50 km with pedal assist.</p>
<p>This guide explains how to choose voltage and capacity, what drives the price, how far each size goes, and how to fit and charge the battery safely.</p>

<h2>Common e-cycle battery voltages</h2>
{table(['Voltage','Typical motor','Who it suits'],[
['24V / 25.6V','up to about 250 W','light city cycles, short trips, students'],
['36V','250 – 350 W','most e-cycles and conversion kits'],
['48V','350 – 500 W+','faster or heavier cycles; check local rules'],
])}
<p>Your battery must match the voltage on the motor controller label. Never fit a higher-voltage battery to a controller that is not rated for it.</p>

<h2>Capacity and range</h2>
<p>Range depends on how much energy the battery holds (volts × Ah = Wh) and how much you pedal. With pedal assist, most e-cycles use roughly <strong>8–15 Wh per km</strong>.</p>
{table(['Battery','Energy','Rough range with pedal assist'],[
['24V / 25.6V 10Ah','about 0.25 kWh','20 – 35 km'],
['36V 10Ah','0.36 kWh','30 – 50 km'],
['36V 14Ah','about 0.5 kWh','40 – 65 km'],
['48V 13Ah','about 0.62 kWh','45 – 75 km'],
])}
<p>Range falls with throttle-only riding, a heavy rider, hills, headwind and low tyre pressure.</p>

<h2>What decides the price</h2>
<ul>
<li><strong>Capacity:</strong> a 14Ah battery costs more than a 10Ah one at the same voltage.</li>
<li><strong>Cells:</strong> new, graded cells from known makers cost more and last longer than mixed or reused cells.</li>
<li><strong>BMS:</strong> proper protection against over-charge, deep discharge, short circuit and heat.</li>
<li><strong>Case:</strong> a frame-mounted "down-tube" case, rear-rack case or custom box each has a different cost.</li>
<li><strong>Charger:</strong> included or separate.</li>
<li><strong>Warranty and service support.</strong></li>
</ul>
<p>Because e-cycle batteries vary so much in size and case style, compare quotes on the same voltage, Ah, cell type and warranty. Litpax quotes e-cycle batteries after matching them to your motor and frame; <a href="/contact">send your details</a> for a price.</p>

<h2>Choosing the right size for your daily ride</h2>
{table(['Daily distance','Suggested battery (36V system)'],[
['up to 20 km','36V 7.5 – 10Ah'],
['20 – 35 km','36V 10 – 12Ah'],
['35 – 50 km','36V 14Ah or more'],
['over 50 km, or hilly routes','consider 48V with a matching controller, or a larger 36V pack'],
])}
<p>Buying a little more capacity than you need means the battery works less hard each day, which helps it last longer.</p>

<h2>Fitting the battery</h2>
<ul>
<li><strong>Down-tube mount:</strong> keeps weight low and central; the most stable option.</li>
<li><strong>Rear rack:</strong> easy to fit, but makes the cycle tail-heavy.</li>
<li><strong>Custom box:</strong> useful for unusual frames, cargo cycles or tricycles.</li>
</ul>
<p>Use a proper fuse and switch, route cables away from wheels and brakes, and secure the battery so it cannot rattle. For conversion kits, read <a href="/blog/electric-cycle-conversion-lithium-battery">converting a bicycle to electric</a>.</p>

<h2>Charging an e-cycle battery</h2>
<ul>
<li>Use the lithium charger made for the pack; a 36V lithium pack usually charges to about 42V.</li>
<li>Charge indoors on a hard surface, away from curtains and bedding.</li>
<li>Do not charge a battery that is hot from a long ride or from sitting in the sun.</li>
<li>Recharge at 20–30% rather than running it flat.</li>
<li>If you will not ride for weeks, store the battery at about 50–70% and top up monthly.</li>
</ul>

<h2>Monsoon care</h2>
<p>E-cycles are often ridden in rain. Most batteries resist splashes, but water should never sit in the connector. Wipe the battery and connector dry after wet rides, avoid deep puddles, and never use a pressure washer near the battery. If water gets inside the case, stop using it and have it checked.</p>

<h2>Lithium vs lead-acid for e-cycles</h2>
<p>A few budget e-cycles use sealed lead-acid batteries. They are cheap but very heavy for the energy they hold, make the cycle hard to pedal without power, and wear out quickly. Lithium is the clear choice for an e-cycle.</p>

<h2>Litpax e-cycle batteries</h2>
<p>Litpax builds <a href="/products/e-cycle">25.6V and 36V electric cycle batteries</a> in multiple Ah options, matched to your motor and frame. Share your motor voltage, controller details and the space available for the battery, and we will suggest the right pack.</p>

{faq(('What is the price of an e-cycle battery?','It depends on voltage, Ah, cells, case and charger; compare quotes for the same specification, or send your motor details to Litpax for a price.'),
('How many km does a 36V e-cycle battery give?','A 36V 10Ah battery gives roughly 30–50 km with pedal assist.'),
('Which battery is best for an electric cycle?','A lithium battery at your controller’s voltage, sized for your daily distance, with a proper BMS and charger.'),
('Can I use a 48V battery on a 36V e-cycle?','No, not without a controller rated for 48V; it can damage the electronics.'),
('How long does an e-cycle battery last?','A quality lithium pack usually lasts several years with sensible charging and storage.'),
('How long does an e-cycle battery take to charge?','Usually 4–6 hours on a standard 2A charger for a 36V 10Ah pack.'))}
<p>See <a href="/products/e-cycle">Litpax e-cycle batteries</a> or <a href="/contact">ask for a quote</a>.</p>
'''

B['solar-battery-200ah-price-lithium-vs-tubular'] = f'''
<p>A <strong>200Ah tubular solar battery</strong> typically costs <strong>₹16,000–₹26,000</strong> in India, while a <strong>12.8V 200Ah lithium (LiFePO₄) battery</strong> typically costs <strong>₹35,000–₹85,000</strong> (December 2026 listings). Lithium costs more to buy, but it gives about twice the usable energy each day and lasts many more years of daily solar cycling, so its cost per unit of energy is usually lower.</p>
<p>This guide compares the two properly: usable energy, life, cost per year, charging from solar, and which one suits your home.</p>

<h2>Prices and usable energy</h2>
{table(['Battery','Nominal energy','Usable each day','Typical price (Dec 2026)'],[
['12V 200Ah tubular','2.4 kWh','about 1.2 kWh','₹16,000 – ₹26,000'],
['12.8V 200Ah LiFePO₄','2.56 kWh','about 2.3 kWh','₹35,000 – ₹85,000'],
['25.6V 200Ah LiFePO₄','5.12 kWh','about 4.6 kWh','₹45,000 – ₹62,000 and up'],
])}
{PRICE_NOTE}
<p>"Usable" is the energy you can draw each day without harming the battery. Tubular batteries should not be drained much below half; LiFePO₄ can use most of its capacity.</p>

<h2>Why solar is hard on batteries</h2>
<p>An inverter battery for power cuts may sit full for days. A solar battery is charged during the day and emptied every evening, all year. That is hundreds of deep cycles a year. Tubular lead-acid batteries wear out quickly under this kind of use, while LiFePO₄ is designed for it. Litpax 12.8V LiFePO₄ batteries are rated for 3,000 cycles.</p>

<h2>Cost per year: a simple comparison</h2>
{table(['','12V 200Ah tubular','12.8V 200Ah LiFePO₄'],[
['Usable energy per day','about 1.2 kWh','about 2.3 kWh'],
['Typical life with daily solar cycling','a few years','many years (rated 3,000 cycles)'],
['Batteries needed over 10 years','often 3 or more','usually 1'],
['Maintenance','distilled water, terminal cleaning','none'],
['Charging from solar','slow; needs long sunny hours','fast; fills even on short sunny spells'],
['Weight','about 55–65 kg','much lighter'],
])}
<p>To compare honestly, divide price by (usable kWh per day × days it lasts). Because lithium gives about twice the usable energy each day and lasts much longer, its cost per kWh delivered is usually well below tubular.</p>

<h2>Which one suits your home</h2>
<ul>
<li><strong>Choose tubular</strong> if your budget is tight, the battery is mainly for occasional power cuts, and you are fine with maintenance.</li>
<li><strong>Choose lithium</strong> if solar charges and empties the battery every day, you want little maintenance, or space and weight matter.</li>
<li><strong>Choose 25.6V or 51.2V lithium</strong> for bigger systems: higher voltage carries more energy with less current and thinner cables.</li>
</ul>

<h2>Charging a lithium battery from solar</h2>
<p>A lithium battery needs a charge controller or hybrid inverter with a LiFePO₄ setting. Typical settings for a 12.8V LiFePO₄ battery are about 14.2–14.6V absorption and 13.4–13.6V float, with equalisation off. See <a href="/blog/charging-lithium-battery-from-solar-panel">charging lithium from solar panels</a> for panel sizing and controller choice.</p>
{table(['Battery','Panel power to refill from low in a sunny day (rough guide)'],[
['12.8V 200Ah (2.56 kWh)','about 600 – 800 W'],
['25.6V 200Ah (5.12 kWh)','about 1.3 – 1.6 kW'],
])}

<h2>Switching from tubular to lithium</h2>
<ol>
<li>Check your inverter or controller has a lithium setting, or can be set to the right voltages.</li>
<li>Keep the same system voltage: 12V system → 12.8V lithium; 24V → 25.6V.</li>
<li>Do not mix lithium and lead-acid batteries in the same bank.</li>
<li>Have an installer set the charge voltages and turn equalisation off.</li>
<li>Recycle the old tubular batteries through a dealer or authorised recycler.</li>
</ol>

<h2>Sizing: is 200Ah right for you?</h2>
<p>Add up what you run after sunset (watts × hours), divide by 0.8 and convert to kWh. If you need about 2 kWh a night, a 12.8V 200Ah or 25.6V 100Ah lithium battery fits. If you need 4 kWh or more, look at 25.6V 200Ah or 51.2V batteries. A worked method is in <a href="/blog/how-many-kwh-battery-for-home-solar">how many kWh of battery your home needs</a>.</p>

<h2>Common mistakes with solar batteries</h2>
<ul>
<li>Comparing batteries by Ah alone, without looking at usable energy.</li>
<li>Leaving a lead-acid charging profile on a lithium battery.</li>
<li>Undersizing panels, so the battery never fills in winter.</li>
<li>Placing the battery in a hot, closed space on the roof.</li>
<li>Mixing old and new batteries in one bank.</li>
</ul>

<h2>Litpax solar batteries</h2>
<p>Litpax makes <a href="/products/inverter-battery-12-8v">12.8V</a>, <a href="/products/inverter-battery-25-6v">25.6V</a> and <a href="/products/inverter-battery-51-2v">51.2V</a> LiFePO₄ batteries for solar homes and offices. The 25.6V battery offers 95% usable depth and comes in 100–300Ah; the 51.2V battery works with popular 48V hybrid inverters.</p>

{faq(('What is the price of a 200Ah solar battery?','A 12V 200Ah tubular is typically ₹16,000–₹26,000; a 12.8V 200Ah lithium battery about ₹35,000–₹85,000 (December 2026).'),
('Which is better for solar, lithium or tubular?','For daily solar cycling, lithium usually costs less per year because it gives more usable energy and lasts much longer.'),
('How much energy does a 200Ah solar battery give per day?','A 12V tubular gives about 1.2 kWh usable; a 12.8V LiFePO₄ about 2.3 kWh.'),
('How long does a 200Ah lithium solar battery last?','Many years; Litpax 12.8V LiFePO₄ batteries are rated for 3,000 cycles.'),
('Can I replace my tubular solar battery with lithium?','Yes, at the same system voltage, with lithium charge settings on your controller or inverter.'),
('How many solar panels do I need for a 200Ah lithium battery?','Roughly 600–800 W of panels for a 12.8V 200Ah battery to refill from low on a sunny day.'))}
{CTA['inv']}
'''

B['electric-scooter-battery-charging-time-charger'] = f'''
<p>Most electric scooter lithium batteries take <strong>3 to 7 hours</strong> to charge fully, depending on battery size and charger current. A simple rule is <strong>charging hours ≈ battery Ah ÷ charger amps</strong>, plus about 30–60 minutes at the end. Always use a lithium charger with the right voltage for your pack: about 54.6V for a 48V pack, 67.2V for a 60V pack and 84V for a 72V-class pack.</p>
<p>Below are charging-time tables, how to choose a charger, what the lights mean, and the habits that protect your battery.</p>

<h2>How long charging takes</h2>
{table(['Battery','Charger','From 20% (approx.)','From empty (approx.)'],[
['48V 24Ah','4A','about 5 hours','about 6.5 hours'],
['48V 30Ah','5A','about 5 hours','about 6.5 hours'],
['60V 30Ah','5A','about 5 hours','about 6.5 hours'],
['60V 30Ah','8A','about 3 hours','about 4.5 hours'],
['72V 40Ah','8A','about 4 hours','about 5.5 hours'],
])}
<p>The last 10–15% charges more slowly, because the charger switches to constant voltage and the BMS balances the cells. That is normal.</p>

<h2>The right charger voltage</h2>
{table(['Scooter pack','Cells in series (NMC)','Charger full voltage'],[
['48V','13S','54.6V'],
['60V','16S','67.2V'],
['72V-class (Litpax 74V)','20S','84V'],
])}
<p>Check that the charger label matches your battery's voltage and says lithium. A lead-acid scooter charger must not be used on a lithium pack. More detail in <a href="/blog/48v-lithium-battery-voltage-chart">48V lithium battery voltage chart</a>.</p>

<h2>Choosing a charger</h2>
<ul>
<li><strong>Voltage and chemistry:</strong> must match the pack exactly.</li>
<li><strong>Current:</strong> about 10–25% of the battery's Ah is a sensible range (for example 4–8A for a 30Ah pack).</li>
<li><strong>Connector:</strong> must fit your scooter's charging port, with the right polarity.</li>
<li><strong>Protection:</strong> short-circuit, over-temperature and reverse-polarity protection.</li>
<li><strong>Fan and build:</strong> a solid case and a working fan keep the charger cool.</li>
</ul>
<p>The safest choice is the charger supplied or approved by the battery maker, because it is set up for that pack's BMS.</p>

<h2>Fast charging: is it safe?</h2>
<p>A higher-current charger shortens charging time, but it also makes the battery and charger warmer. Occasional faster charging within the battery's rating is fine. Using a very fast charger every day adds heat and wear, especially in summer. For daily use, a moderate charger overnight is kindest to the battery.</p>

<h2>What the charger lights mean</h2>
<ul>
<li><strong>Red or orange:</strong> charging.</li>
<li><strong>Green:</strong> full, charger stopped or in standby.</li>
<li><strong>Green immediately after plugging in:</strong> the charger cannot see the battery; check the plug, fuse and battery switch.</li>
<li><strong>Blinking or no light:</strong> fault or no mains power.</li>
</ul>

<h2>Charging habits that protect the battery</h2>
<ol>
<li>Let the battery cool for 20–30 minutes after a ride before charging.</li>
<li>Charge indoors or under cover, on a hard surface, away from curtains and fuel.</li>
<li>Recharge at 20–30% rather than running to zero.</li>
<li>Unplug when full; do not leave the charger connected for days.</li>
<li>Avoid charging in rain or in very hot, closed rooms.</li>
<li>If you park the scooter for weeks, leave the battery at 50–70%.</li>
</ol>

<h2>Common charging problems</h2>
{table(['Problem','Likely cause','What to try'],[
['Battery does not charge at all','charger fault, loose plug, blown fuse, BMS protection','try another socket; check plug and fuse; call service'],
['Charging stops early','battery too hot, wrong charger voltage','let it cool; check the label'],
['Takes much longer than before','charger current lower than rated, or ageing cells','test with another matching charger'],
['Charger very hot or smells','failing charger','stop using it and replace it'],
['Charges fast, empties fast','battery capacity has dropped','have the battery checked'],
])}
<p>For more fixes, read <a href="/blog/scooter-lithium-battery-problems-not-charging">scooter lithium battery problems and not charging</a>.</p>

<h2>Electricity cost per charge</h2>
<p>A 60V 30Ah pack holds about 1.8 kWh. With charger losses, a charge from 20% uses roughly 1.6–1.8 units. At an assumed ₹8 per unit, that is about <strong>₹13–₹15 per charge</strong>. Multiply by your own tariff for the exact figure.</p>

<h2>Charging at home safely</h2>
<p>Most scooter owners charge at home. Use a proper three-pin earthed socket, not a loose extension cord or a multi-plug shared with other heavy appliances. Keep the charging spot clear of anything that can burn. Do not charge in a bedroom overnight if you can avoid it, and never charge a battery that is damaged, swollen or has been in water. A smoke alarm near the charging spot is a sensible extra precaution.</p>

<h2>Litpax scooter batteries</h2>
<p>Litpax <a href="/products/electric-bike-battery-48v">48V</a>, <a href="/products/electric-bike-battery-60v">60V</a> and <a href="/products/electric-bike-battery-74v">74V</a> packs use NMC 18650 cells with a BMS, come in multiple Ah options and are rated for 800–1,200 cycles. Use the matching Litpax charger for each pack.</p>

{faq(('How long does an electric scooter battery take to charge?','Usually 3–7 hours, depending on the battery Ah and the charger current.'),
('What charger voltage does a 60V scooter battery need?','A 60V NMC pack (16S) needs a lithium charger with a 67.2V full voltage.'),
('Can I charge my scooter battery overnight?','Yes, with the correct lithium charger, which stops when full; unplug it in the morning.'),
('Is fast charging bad for a scooter battery?','Occasional fast charging is fine; daily very fast charging adds heat and wear.'),
('Can I use a lead-acid charger for a lithium scooter battery?','No. Always use a lithium charger matched to your pack’s voltage.'),
('Why does charging slow down near 100%?','The charger switches to constant voltage and the BMS balances the cells, which is normal.'))}
{CTA['scoot']}
'''

B['lithium-battery-customer-care-warranty-claim'] = f'''
<p>For any problem with a Litpax battery, call the <strong>Litpax service helpline on 080 6985 9776 (24×7)</strong> or send a message, photo or short video on <strong>WhatsApp to +91 79889 82922</strong>. Keep your battery's model, serial number and invoice ready. Most problems are diagnosed on the phone, and if the battery needs repair or replacement under warranty, the team arranges it through your dealer or the Sirsa service centre.</p>
<p>This page explains how to reach us, what to keep ready, how a claim works step by step, and what is and is not usually covered.</p>

<h2>How to reach Litpax service</h2>
{table(['Channel','Details','Best for'],[
['Service helpline','080 6985 9776, 24×7','any problem; quickest help'],
['WhatsApp service','+91 79889 82922','sending photos, videos and invoices'],
['Online request','the form on the <a href="/service">service page</a>','when you cannot call'],
['Your dealer','the shop you bought from','fitting checks and local support'],
])}

<h2>Keep these details ready</h2>
{table(['Item','Where to find it'],[
['Battery model or voltage','label on the battery'],
['Serial number','label on the battery'],
['Invoice or purchase date','your bill from the dealer'],
['Dealer name and city','on the invoice'],
['What is happening','for example no charge, low backup, cuts off, swelling, error light'],
['Photos or a short video','taken on your phone'],
])}
<p>Having these ready makes the first call much faster.</p>

<h2>How a warranty claim works</h2>
<ol>
<li><strong>Contact us</strong> by phone or WhatsApp with the details above.</li>
<li><strong>Quick diagnosis:</strong> a technician asks a few questions and may guide you through simple checks. On compatible packs, Litpax Connect app readings help.</li>
<li><strong>Next step decided:</strong> many issues, such as a loose connection, a charger problem or wrong inverter settings, are solved on the call.</li>
<li><strong>Inspection if needed:</strong> if the battery itself may be faulty, it is checked through your dealer or at our Sirsa service centre.</li>
<li><strong>Repair or replacement</strong> under the warranty terms, and the battery is returned or replaced.</li>
</ol>

<h2>Warranty periods</h2>
<p>Warranty depends on the product. Your warranty card and invoice show the exact terms for your battery. Examples:</p>
{table(['Product','Warranty'],[
['51.2V e-rickshaw batteries','36 months'],
['Electric scooter packs (48V, 60V, 74V)','12 – 36 months, depending on the model'],
['311Wh portable power bank','60 months'],
])}

<h2>What warranty usually covers</h2>
<ul>
<li>Manufacturing defects in cells, BMS or assembly.</li>
<li>Capacity loss well beyond normal ageing within the warranty period, as defined in your warranty terms.</li>
<li>Faults that appear in normal use with the correct charger.</li>
</ul>

<h2>What warranty usually does not cover</h2>
<ul>
<li>Physical damage: dropped, crushed or punctured batteries.</li>
<li>Water damage from submersion or flooding.</li>
<li>Use of the wrong charger, or wrong inverter settings left unchanged after advice.</li>
<li>Batteries opened, modified or repaired by others.</li>
<li>Normal wear at the end of the rated life.</li>
</ul>
<p>Always check your own warranty card; terms vary by product. For e-rickshaw batteries in particular, see <a href="/blog/e-rickshaw-battery-warranty-what-is-covered">e-rickshaw battery warranty explained</a>.</p>

<h2>Simple checks before you call</h2>
{table(['Problem','Quick check'],[
['Battery not charging','Is the charger light on? Try another socket. Is the battery switch or breaker on?'],
['Low inverter backup','Is the inverter set to lithium mode? Has the load increased (fridge, AC)?'],
['E-rickshaw range dropped','Tyre pressure, load, brakes dragging, charger reaching full?'],
['Scooter cuts out','Does it happen only on climbs? What does the meter show?'],
])}
<p>These checks help, but do not delay calling. Our team would rather hear from you early. For more, see <a href="/blog/lithium-battery-not-charging-causes-fixes">lithium battery not charging: causes and fixes</a>.</p>

<h2>Safety first</h2>
<p>If a battery is <strong>swollen, very hot, smells of burning, hisses or leaks</strong>, stop using it straight away. Disconnect it only if it is safe to do so, keep people away, and call us immediately. If there is smoke or fire, call emergency services first. Do not try to open or repair the battery yourself. Read <a href="/blog/lithium-battery-safety-fire-swelling">lithium battery safety</a>.</p>

<h2>Bought from a dealer?</h2>
<p>You can call Litpax directly or go to your dealer. We work with the dealer on every claim, so you do not need to choose one or the other. If your dealer has closed or moved, call us and we will arrange service near you.</p>

<h2>Tips to avoid problems</h2>
<ul>
<li>Use only the charger supplied or approved for your battery.</li>
<li>Keep batteries out of direct sun and away from water.</li>
<li>Register your purchase details safely: a photo of the invoice and serial label on your phone is enough.</li>
<li>Have inverter settings checked when you install a lithium battery.</li>
</ul>

{faq(('What is the Litpax customer care number?','The service helpline is 080 6985 9776, available 24×7; WhatsApp service is +91 79889 82922.'),
('How do I claim warranty on a Litpax battery?','Call or WhatsApp us with the model, serial number, invoice and a description of the problem; we guide you from there.'),
('Can I claim warranty if I bought from a dealer?','Yes. Call Litpax directly or visit your dealer; we work together on every claim.'),
('How long is the Litpax battery warranty?','It depends on the model, for example 36 months on 51.2V e-rickshaw batteries; check your warranty card.'),
('What is not covered by warranty?','Physical or water damage, wrong chargers, opened or modified batteries, and normal end-of-life wear.'),
('What should I do if my battery is swollen?','Stop using it, keep people away, disconnect only if safe, and call service immediately.'))}
{CTA['svc']}
'''

X = {}
X['electric-scooter-battery-life-km-years'] = '''
<h2>A worked example: daily commute</h2>
<p>Say you ride 35 km a day, six days a week, on a scooter with a 1.8 kWh battery that uses about 28 Wh per km. Each day uses about 1 kWh, a little over half the battery. That is roughly one full cycle every two days, or about 160 cycles a year. With a pack rated for 800–1,200 cycles, the simple sum points to five to seven years. In practice heat and calendar ageing trim that, so plan on around four to six years before range drops noticeably.</p>
<p>If you rode the same scooter for delivery work at 90 km a day, you would use nearly a full cycle every day. The same battery would then reach its rated life in about three to four years. That is why delivery riders often choose a larger battery: it is cycled less deeply each day and lasts longer.</p>

<h2>Monsoon and winter care</h2>
<ul>
<li><strong>Monsoon:</strong> avoid riding through water deep enough to reach the battery. Dry the charging port before plugging in. Do not wash the scooter with a pressure jet near the battery box.</li>
<li><strong>Winter:</strong> range dips a little on cold mornings. Charge indoors where it is warmer, and do not worry; the range returns as temperatures rise.</li>
<li><strong>Summer:</strong> park in shade, and avoid charging straight after a long ride in the afternoon heat.</li>
</ul>

<h2>Storing a scooter for weeks</h2>
<p>If you are travelling or will not ride for a while, charge the battery to about 50–70%, switch the scooter off fully, and check the charge once a month. A lithium battery left completely empty for months can fall so low that the BMS locks it out, and it may then need a technician to recover it.</p>
'''
X['e-cycle-battery-price-36v-guide'] = '''
<h2>Signs an e-cycle battery needs attention</h2>
<ul>
<li>Range has dropped by a third or more on your usual route.</li>
<li>The motor cuts out on climbs while the battery indicator still shows charge.</li>
<li>The battery charges much faster than before but empties quickly.</li>
<li>The case is cracked, swollen or gets hot during normal riding.</li>
<li>The connector is loose, burnt or corroded.</li>
</ul>
<p>Stop riding and get the battery checked if it is swollen, very hot or smells unusual.</p>

<h2>Buying tips for an e-cycle battery</h2>
<p>Because e-cycle batteries come in so many shapes, it pays to be specific when you ask for a quote. Share these details with the seller:</p>
<ul>
<li>Motor power and controller voltage (from their labels).</li>
<li>The current battery's size and mounting type, with photos.</li>
<li>The connector type at the controller and charger.</li>
<li>Your daily distance and the weight you usually carry.</li>
</ul>
<p>With these, a battery maker can quote the right voltage, capacity and case, rather than a generic pack that may not fit. Also ask what cells are used, whether a charger is included, and what the warranty covers.</p>

<h2>Electricity cost of riding an e-cycle</h2>
<p>A 36V 10Ah battery holds 0.36 kWh. Charging it from low uses roughly 0.4 units of electricity. At an assumed ₹8 per unit, a full charge costs only about ₹3, enough for 30–50 km with pedal assist. That makes an e-cycle one of the cheapest ways to get around, as long as the battery is looked after.</p>
'''
X['solar-battery-200ah-price-lithium-vs-tubular'] = '''
<h2>A worked example for a small solar home</h2>
<p>Take a home that runs 4 fans, 6 LED lights, a TV and Wi-Fi for about five hours after sunset. That is roughly 400 W, or 2 kWh a night. A 12V 200Ah tubular battery gives only about 1.2 kWh of safe usable energy, so it would be drained too deep every night and wear out fast. A 12.8V 200Ah LiFePO₄ battery gives about 2.3 kWh, enough for the whole evening with a small reserve. A 25.6V 200Ah battery would give plenty of headroom and cover cloudy days better.</p>
<p>In this home, the lithium battery costs more on day one, but the tubular option would need replacing several times over the life of one lithium battery, and still would not cover the full evening load.</p>

<h2>Where to place a solar battery</h2>
<ul>
<li>Indoors or in a shaded, ventilated room; not on an open roof in direct sun.</li>
<li>Close to the inverter, so cables are short and thick.</li>
<li>Off the floor if there is any risk of water.</li>
<li>Away from the kitchen, gas cylinders and bathrooms.</li>
</ul>
<p>Lithium batteries do not release acid fumes, so they can sit indoors more easily than lead-acid batteries, and their lower weight makes wall or shelf mounting simple.</p>

<h2>Warranty and service</h2>
<p>Ask how long the battery warranty is, what it covers, and who you call if something goes wrong. For a solar battery that cycles every day, good after-sales support matters as much as the price. Keep the invoice and the battery serial number safe.</p>
'''
X['electric-scooter-battery-charging-time-charger'] = '''
<h2>Charging at work or outside home</h2>
<p>If you charge at the office, a shop or a public point, carry your own charger and use it every time. Do not borrow chargers from other scooter owners, even if the plug fits: the voltage may be different. Check that the socket is earthed, keep the charger off wet floors, and do not leave the scooter charging unattended for many hours in a public place.</p>

<h2>Partial charging is fine</h2>
<p>Lithium batteries have no "memory". You do not need to empty them before charging, and short top-ups do not harm them. In fact, keeping the battery between about 20% and 90% most of the time is kinder to NMC cells than running to empty and filling to 100% every day. Charge to full when you need maximum range, or about once a week so the BMS can balance the cells.</p>

<h2>A daily charging routine</h2>
<ol>
<li>Ride home and park in a cool, shaded spot.</li>
<li>Wait 20–30 minutes for the battery to cool.</li>
<li>Plug the charger into the wall first, then into the scooter (or follow your charger's instructions).</li>
<li>Check the light turns red or orange, showing it is charging.</li>
<li>When it turns green, unplug the scooter, then the wall socket.</li>
</ol>
<p>Following the same routine every day makes problems easy to spot: if the light behaves differently or charging takes much longer, you will notice at once.</p>
'''
X['lithium-battery-customer-care-warranty-claim'] = '''
<h2>What happens during the first call</h2>
<p>The technician will usually ask what the battery is used in, when the problem started, and what you see: lights, meter readings, sounds or smells. They may ask you to check the charger light, try another socket, check the inverter mode or read a voltage. On compatible packs, they may ask for a screenshot from the Litpax Connect app. Many problems are fixed during this call, so you do not lose time waiting for a visit.</p>
<p>If the battery needs to be inspected, the team will tell you whether to take it to your dealer or arrange its return to the Sirsa service centre, and what documents to send with it.</p>

<h2>How long a claim takes</h2>
<p>Simple problems are often solved the same day on the phone. If a battery has to be inspected, the time depends on location and transport. The service team will give you an expected timeline when the battery is booked in, and you can call or WhatsApp at any time for an update. Keeping your invoice, serial number and photos ready is the single best way to speed things up.</p>

<h2>Help for dealers and fleet owners</h2>
<p>Dealers and fleet owners with several batteries can send a list of serial numbers and problems in one WhatsApp message or email. This lets the team plan inspections together rather than one by one. If you run an e-rickshaw or delivery fleet, tell us how many batteries you have and how they are used, and we will suggest the simplest way to handle service for them.</p>
'''
for k, v in X.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)

Y = {
'e-cycle-battery-price-36v-guide': '<h2>Our advice in short</h2><p>Match the voltage to your controller, choose an Ah that covers your daily ride with some spare, and insist on new cells, a proper BMS and the right charger. A battery chosen this way is safe, gives the range you expect, and lasts for years. If you are not sure what fits, send photos of your cycle, motor and current battery, and we will help.</p>',
'solar-battery-200ah-price-lithium-vs-tubular': '<p>If you want a recommendation for your home, tell us your evening load and panel size through the <a href="/contact">contact page</a>.</p>',
'electric-scooter-battery-charging-time-charger': '<p>If your charger is lost or damaged, do not buy a random replacement online. Note the voltage and connector on your battery, or send us a photo, and get a charger matched to your pack. The wrong charger is one of the most common causes of early battery failure.</p>',
'lithium-battery-customer-care-warranty-claim': '<p>Whatever the problem, our advice is the same: stop using a battery that looks or smells wrong, keep your details ready, and call us early. Small problems are quicker and cheaper to fix before they grow.</p>',
}
for k, v in Y.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)
for k, v in {
'e-cycle-battery-price-36v-guide': '<p>A well-chosen battery is the heart of a good e-cycle. Spend a little time on the details above and it will repay you with years of cheap, easy riding.</p>',
'electric-scooter-battery-charging-time-charger': '<p>Good charging habits cost nothing and add years to a battery. Pick the right charger, let the battery cool, avoid charging in heat or rain, and unplug once full. Your scooter will reward you with steady range for longer.</p>',
'lithium-battery-customer-care-warranty-claim': '<p>We are here to help around the clock, so never hesitate to call.</p>',
}.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)
