from cluster_common import *

B = {}

B['e-rickshaw-battery-meter-soc-and-check-app'] = f'''
<p>An e-rickshaw battery meter shows how much charge is left, called the <strong>state of charge (SoC)</strong>. With a lithium battery, the most reliable reading comes from the battery's own <strong>BMS</strong>, shown on a display or a phone app. A simple voltage meter only gives a rough idea, because a LiFePO₄ battery's voltage barely changes through most of its charge.</p>
<p>This guide explains the types of meters, how to read them, why they sometimes jump or drop suddenly, and how to check a battery yourself with an app or a multimeter.</p>

<h2>Three kinds of battery meter</h2>
{table(['Meter type','How it measures','Accuracy with lithium','Notes'],[
['Voltage meter (old dashboard type)','reads battery voltage','rough','made for lead-acid; often reads wrong after switching to lithium'],
['Coulomb counter / shunt meter','counts current in and out','good','needs to be set to the battery Ah and reset when full'],
['BMS display or app','reads the BMS directly','best','shows %, cell voltages, temperature and alarms'],
])}

<h2>Why voltage alone misleads with LiFePO₄</h2>
<p>A lead-acid battery's voltage falls steadily as it empties, so a voltage meter works reasonably well. A LiFePO₄ battery behaves differently. It stays almost flat from about 90% down to 20%, then falls quickly at the end.</p>
{table(['State of charge','51.2V LiFePO₄ resting voltage (approx.)'],[
['100%','about 54.4V and above'],
['80%','about 53.2V'],
['50%','about 52.4 – 52.8V'],
['20%','about 51.2 – 52.0V'],
['10%','about 50V'],
['0% (BMS cut-off near)','below about 46V'],
])}
<p>The difference between 80% and 20% is only about one volt. That is why an old voltage meter may show "full" for most of the day and then drop to empty within a few kilometres. Readings are approximate and change with temperature and load, so measure after the battery has rested.</p>

<h2>How a BMS app helps</h2>
<p>A smart BMS keeps track of energy going in and out, and of every cell. Through a display or a phone app over Bluetooth, it can show:</p>
<ul>
<li><strong>State of charge</strong> in percent.</li>
<li><strong>Pack voltage and current</strong>: how hard the motor is pulling right now.</li>
<li><strong>Each cell's voltage</strong>, so a weak cell shows up early.</li>
<li><strong>Temperature</strong> of the pack.</li>
<li><strong>Alarms</strong> such as over-temperature or low voltage.</li>
<li><strong>Cycle count</strong> on many BMS models.</li>
</ul>
<p>On compatible Litpax packs, the <strong>Litpax Connect</strong> app shows the battery's state, and our service team can use those readings to help you on the phone. Litpax 60V e-rickshaw batteries have a smart BMS.</p>

<h2>Why the meter sometimes jumps</h2>
{table(['What you see','Usual reason','What to do'],[
['% drops quickly on a climb, then recovers','voltage dips under heavy load','normal; judge charge when cruising or at rest'],
['Shows 100% for hours, then falls fast','voltage-based meter on a LiFePO₄ battery','fit a meter that reads from the BMS or counts current'],
['% never reaches 100','charger stops early, or meter not reset','check charger voltage; let the meter reset at full charge'],
['Reading is blank or frozen','loose meter wire or Bluetooth not paired','check connections; re-pair the app'],
['Cells show big differences in the app','cells out of balance','charge fully and leave on the charger to balance; call service if it stays'],
])}

<h2>Checking the battery yourself with a multimeter</h2>
<ol>
<li>Switch the rickshaw off and let the battery rest for 30 minutes or more.</li>
<li>Set a digital multimeter to DC volts (200V range).</li>
<li>Touch red to battery positive and black to negative.</li>
<li>Compare with the table above for a rough charge level.</li>
</ol>
<p>For a better picture of battery health, compare your range today with when the battery was new. See <a href="/blog/how-to-check-lithium-battery-health">how to check lithium battery health</a>.</p>

<h2>After switching from lead-acid to lithium</h2>
<p>Many e-rickshaws still carry the dashboard meter made for lead-acid. After fitting a lithium battery, the meter may show the wrong level. Options:</p>
<ul>
<li>Ask your dealer to recalibrate or replace the meter.</li>
<li>Fit a small shunt meter set to your battery's Ah.</li>
<li>Use the battery's own display or app if it has one.</li>
</ul>
<p>Read more about the switch in <a href="/blog/e-rickshaw-battery-voltage-48v-51v-60v-64v">e-rickshaw battery voltage explained</a>.</p>

<h2>Good habits that keep the meter accurate</h2>
<ul>
<li><strong>Charge to full regularly.</strong> Many meters and BMS units reset their count at 100%.</li>
<li><strong>Do not judge charge on a climb.</strong> Look at the reading on flat road or at rest.</li>
<li><strong>Keep connections tight.</strong> A loose wire gives jumpy readings.</li>
<li><strong>Note your daily km.</strong> Your own record is the best check on what the meter says.</li>
</ul>

<h2>When a reading means a real problem</h2>
<p>Most odd readings are harmless. A few are warnings. Call service if the app shows high temperature during normal driving, if one cell is much lower than the rest after a full charge, or if the rickshaw stops while the meter still shows plenty of charge. These point to a cell, BMS or wiring fault that is best checked early, before it gets worse.</p>

{faq(('How do I check my e-rickshaw battery percentage?','Use the battery display or app if it has a BMS; otherwise a shunt meter set to the battery Ah gives a good reading.'),
('Why does my battery meter show full and then drop suddenly?','A voltage-based meter misreads LiFePO₄ batteries, whose voltage stays flat until nearly empty.'),
('What voltage is a full 51.2V lithium battery?','About 54.4V or more at rest, and about 58.4V while finishing a charge.'),
('Is there an app to check an e-rickshaw battery?','Batteries with a smart Bluetooth BMS have one; compatible Litpax packs work with the Litpax Connect app.'),
('Can I use my old lead-acid meter with a lithium battery?','It will work but read wrongly; recalibrate it or fit a meter made for lithium.'),
('What does SoC mean?','State of charge: how much energy is left in the battery, shown in percent.'))}
{CTA['erick']}
'''

B['lithium-battery-cells-18650-32140-prismatic'] = f'''
<p>A lithium battery pack is built from many small <strong>cells</strong>. The most common are <strong>18650</strong> and <strong>21700</strong> cylindrical cells, larger <strong>32140 or 32650</strong> cylindrical LiFePO₄ cells, and flat rectangular <strong>prismatic</strong> cells. The cell type affects the pack's size, weight, cost and lifespan, and cell quality decides how evenly the pack ages.</p>
<p>Below we explain what the numbers mean, where each cell is used, how cells are joined into packs, and what to ask a battery seller about cells.</p>

<h2>Common cell types at a glance</h2>
{table(['Cell','Shape and size','Typical chemistry','Typical use'],[
['18650','cylinder, 18 mm × 65 mm','NMC','electric scooters, power tools, laptops'],
['21700','cylinder, 21 mm × 70 mm','NMC','EVs, newer scooter packs'],
['26650','cylinder, 26 mm × 65 mm','LiFePO₄ or NMC','torches, small storage'],
['32140 / 32650','cylinder, 32 mm wide','LiFePO₄','scooter and small storage packs'],
['Prismatic','flat rectangle, large','LiFePO₄','inverters, solar, e-rickshaws'],
['Pouch','flat, soft foil case','NMC / polymer','phones, drones, some EVs'],
])}
<p>The number usually gives the size. In 18650, the first two digits are the diameter (18 mm) and the next two the length (65 mm).</p>

<h2>Cylindrical cells</h2>
<p>Cylindrical cells are made in huge numbers, so they are consistent and well understood. Their steel can is strong, and the gaps between round cells help heat escape. The downside is that you need many of them: a scooter pack can hold dozens or hundreds of cells, all welded together and watched by the BMS.</p>
<ul>
<li><strong>18650:</strong> the most common cell in the world. Litpax electric scooter packs use NMC 18650 cells.</li>
<li><strong>21700:</strong> slightly bigger, holds more energy per cell, so fewer cells and welds are needed.</li>
<li><strong>32140 / 32650:</strong> large LiFePO₄ cylinders, used where long life matters more than compact size.</li>
</ul>

<h2>Prismatic cells</h2>
<p>Prismatic cells are big flat blocks in aluminium cases. One prismatic LiFePO₄ cell can hold as much energy as dozens of small cylinders. Packs need fewer connections, which simplifies the build and can improve reliability. They suit stationary and heavy-duty batteries where weight is less critical.</p>
<p>Litpax 25.6V inverter batteries use LiFePO₄ prismatic cells. Litpax e-rickshaw batteries are LiFePO₄ packs of 16 cells in series (51.2V) or 19 in series (60V).</p>

<h2>How cells become a battery pack</h2>
<p>Cells are joined in two ways:</p>
<ul>
<li><strong>Series (S)</strong> adds voltage. 16 LiFePO₄ cells of 3.2V in series give 51.2V.</li>
<li><strong>Parallel (P)</strong> adds capacity. Ten cells in parallel give ten times one cell's Ah.</li>
</ul>
{table(['Pack','Layout','Result'],[
['Litpax 48V scooter pack','13S, NMC 18650','about 48V nominal'],
['Litpax 60V scooter pack','16S, NMC 18650','about 60V nominal'],
['Litpax 74V scooter pack','20S, NMC 18650','about 74V nominal'],
['51.2V LiFePO₄ e-rickshaw or inverter','16S','51.2V nominal'],
['25.6V LiFePO₄ inverter','8S','25.6V nominal'],
])}
<p>Litpax scooter packs use parallel groups from 9P to 20P, which is how the same voltage is offered in multiple Ah options. See the <a href="/products/e-mobility">e-mobility range</a>.</p>

<h2>Why cell quality matters more than cell type</h2>
<p>In a pack, the weakest cell group decides the whole pack's capacity. If one group holds less charge, the BMS stops the pack when that group is empty, even if the others still have energy.</p>
<ul>
<li><strong>New, graded cells</strong> are tested and matched for capacity and resistance, so they age together.</li>
<li><strong>Reused or ungraded cells</strong> may look fine at first but drift apart, causing early range loss and cut-offs.</li>
<li><strong>Good welding and insulation</strong> keep resistance low and prevent hot spots.</li>
<li><strong>A balancing BMS</strong> keeps cells level over time.</li>
</ul>

<h2>Questions to ask about cells</h2>
{table(['Ask','Good answer'],[
['What cell type and chemistry is used?','a clear answer, e.g. LiFePO₄ prismatic or NMC 18650'],
['Are the cells new and graded?','yes, new and matched'],
['How are cells joined?','spot-welded nickel strips or busbars, not loose contacts'],
['Does the BMS balance cells?','yes'],
['What cycle life is the pack rated for?','a stated figure, e.g. 800–1,200 for NMC scooter packs, 3,000+ for LiFePO₄'],
])}

<h2>Should you build your own pack?</h2>
<p>Building packs from loose cells needs spot-welding equipment, a matched BMS, insulation materials and testing. Mistakes can cause fires. For one-off or unusual needs, it is safer to have a manufacturer build a <a href="/products/custom">custom pack</a> to your voltage, capacity and size.</p>

<h2>Cell chemistry and safety</h2>
<p>LiFePO₄ cells are known for strong thermal stability, which is why they are widely used in homes and commercial vehicles. NMC cells pack more energy into less space, which suits scooters, but they rely more on a good BMS and cooling. Either way, a pack is only as safe as its cells, build and protection together. See <a href="/blog/lithium-battery-safety-fire-swelling">lithium battery safety</a>.</p>

{faq(('What is an 18650 cell?','A cylindrical lithium cell 18 mm across and 65 mm long, widely used in scooter and laptop packs.'),
('Which is better, cylindrical or prismatic cells?','Prismatic suits large inverter and e-rickshaw packs; cylindrical suits compact packs like scooters.'),
('What does 13S or 16S mean?','It is the number of cells joined in series; more cells in series means higher voltage.'),
('Does the cell brand matter?','Yes. New, graded, matched cells decide how long and how safely a pack performs.'),
('What is a 32140 battery?','A large cylindrical LiFePO₄ cell, 32 mm wide, used in some scooter and storage packs.'),
('Can a weak cell be replaced?','Sometimes, by a technician with the right tools, but often the whole cell group is replaced.'))}
{CTA['gen']}
'''

B['types-of-lithium-batteries'] = f'''
<p>Lithium batteries are grouped in two ways: by <strong>chemistry</strong> (what is inside the cell) and by <strong>cell shape</strong>. The main chemistries are <strong>LiFePO₄ (LFP)</strong>, <strong>NMC</strong>, <strong>LCO</strong>, <strong>LTO</strong> and <strong>lithium polymer</strong>. The main shapes are cylindrical, prismatic and pouch. For homes and e-rickshaws, LiFePO₄ is the usual choice; for electric scooters, NMC.</p>
<p>This guide walks through each type in plain words, where it is used, and how to pick the right one for your need.</p>

<h2>Lithium battery chemistries</h2>
{table(['Type','Cell voltage','Known for','Common uses'],[
['LiFePO₄ (LFP)','3.2V','long life, thermal stability','inverters, solar, e-rickshaws, buses'],
['NMC','3.6 – 3.7V','high energy per kg','scooters, EVs, power tools'],
['LCO','3.7V','compact','phones, small electronics'],
['LMO','3.7V','high power','some power tools, older EVs'],
['LTO','2.4V','very fast charging, very long life, low energy','special industrial uses'],
['Lithium polymer (Li-Po)','3.7V','thin, flexible shapes','phones, drones, gadgets'],
])}

<h2>LiFePO₄ (lithium iron phosphate)</h2>
<p>LiFePO₄ uses iron phosphate in the positive electrode. It holds less energy per kilogram than NMC, but it is very stable and lasts thousands of cycles. That makes it ideal for batteries that work every day and sit in homes or under passenger seats.</p>
<ul>
<li>Litpax 12.8V inverter batteries: rated for 3,000 cycles.</li>
<li>Litpax 51.2V and 60V e-rickshaw batteries: over 4,000 cycles at 80% depth of discharge.</li>
</ul>

<h2>NMC (nickel manganese cobalt)</h2>
<p>NMC packs more energy into a smaller, lighter battery. That matters in an electric scooter, where space under the floor is small and every kilogram affects range. NMC needs a good BMS and sensible charging, and typically offers fewer cycles than LiFePO₄. Litpax scooter packs are NMC 18650 and rated for 800–1,200 cycles.</p>

<h2>Other chemistries you may hear about</h2>
<ul>
<li><strong>LCO</strong> powers many phones and small gadgets. Not used for vehicles or home backup.</li>
<li><strong>LMO</strong> gives high power bursts; often blended with NMC.</li>
<li><strong>LTO</strong> charges extremely fast and lasts very long, but stores little energy and costs more.</li>
<li><strong>Lithium polymer</strong> is a construction style (soft pouch, gel electrolyte) rather than a separate chemistry. It allows thin shapes.</li>
<li><strong>Primary lithium</strong> (coin cells, some AA cells) is not rechargeable. Never try to charge it.</li>
</ul>

<h2>Cell shapes</h2>
{table(['Shape','What it looks like','Strengths','Where you see it'],[
['Cylindrical','round cans like 18650, 21700, 32140','consistent, robust, good cooling','scooter packs, laptops'],
['Prismatic','large flat rectangles in metal cases','fewer connections, compact large packs','inverter, solar and e-rickshaw batteries'],
['Pouch','flat soft packets','light, flexible shapes','phones, some EVs'],
])}
<p>More on sizes and codes: <a href="/blog/lithium-battery-cells-18650-32140-prismatic">lithium battery cells explained</a>.</p>

<h2>Which type for which job</h2>
{table(['Need','Best type','Litpax option'],[
['Home inverter backup','LiFePO₄','12.8V, 25.6V, 51.2V inverter batteries'],
['Solar storage','LiFePO₄','25.6V and 51.2V batteries'],
['E-rickshaw or loader','LiFePO₄','51.2V and 60V e-rickshaw batteries'],
['Electric scooter','NMC','48V, 60V and 74V scooter packs'],
['Electric cycle','NMC or LiFePO₄','25.6V and 36V e-cycle batteries'],
['Medical and portable devices','depends on size and weight','3.2V to 14.8V packs'],
])}

<h2>How to tell which type you have</h2>
<ul>
<li>Check the <strong>label</strong>: it often says LiFePO₄, LFP, Li-ion or NMC.</li>
<li>Look at the <strong>nominal voltage</strong>: multiples of 3.2V (12.8, 25.6, 51.2) point to LiFePO₄; multiples of about 3.6–3.7V (for example 48V from 13 cells) point to NMC.</li>
<li>Check the <strong>charger label</strong>: it names the chemistry and cell count.</li>
</ul>

<h2>Lithium vs lead-acid</h2>
<p>All the lithium types above are lighter, use more of their stored energy and last longer than lead-acid batteries. Lead-acid is still cheaper to buy, which is why it is common in budget vehicles and older inverters. For the full comparison, read <a href="/blog/difference-between-lithium-ion-and-lead-acid-battery">lithium-ion vs lead-acid</a>.</p>

<h2>Safety across all types</h2>
<p>Every lithium battery needs a BMS, the correct charger and protection from heat, water and physical damage. LiFePO₄ is the most forgiving common chemistry, which is why it is preferred where people live and sit. Never use a battery that is swollen, very hot or damaged. Read more in <a href="/blog/lithium-battery-safety-fire-swelling">lithium battery safety</a>.</p>

{faq(('How many types of lithium batteries are there?','The main chemistries are LiFePO₄, NMC, LCO, LMO, LTO and lithium polymer, built as cylindrical, prismatic or pouch cells.'),
('Which lithium battery is best for an inverter?','LiFePO₄, because it lasts thousands of cycles and is very stable.'),
('Which lithium battery is used in electric scooters?','Mostly NMC, because it stores more energy in a small, light pack.'),
('Which lithium battery type is safest?','LiFePO₄ is generally considered the most thermally stable common chemistry.'),
('Is lithium polymer the same as lithium-ion?','Lithium polymer is a type of lithium-ion battery built as a soft pouch with a gel electrolyte.'),
('Are all lithium batteries rechargeable?','No. Lithium-ion types are rechargeable; primary lithium cells such as coin cells are not.'))}
{CTA['gen']}
'''

B['lithium-ion-vs-lifepo4-which-is-better'] = f'''
<p><strong>LiFePO₄ is better for home inverters, solar and e-rickshaws</strong>, because it lasts far more cycles and is more thermally stable. <strong>NMC lithium-ion is better where light weight and small size matter</strong>, such as electric scooters. Both are lithium-ion batteries; in everyday Indian usage, "lithium-ion" usually means NMC, while LiFePO₄ (LFP, lithium ferro phosphate) is named separately.</p>
<p>Below is a clear side-by-side comparison, what the differences mean in daily use, and how to choose.</p>

<h2>Side-by-side comparison</h2>
{table(['','NMC lithium-ion','LiFePO₄ (LFP)'],[
['Cell voltage','3.6 – 3.7V','3.2V'],
['Energy per kg','higher','lower'],
['Size for the same energy','smaller','larger'],
['Cycle life','typically 800 – 1,200 in many packs','typically 3,000 – 4,000+'],
['Heat tolerance','good with a proper BMS','very good'],
['Behaviour if abused','needs strong protection','more forgiving'],
['Cost per kWh to buy','similar or lower','similar or higher'],
['Cost per cycle','higher','lower'],
['Typical use','phones, laptops, scooters','inverters, solar, e-rickshaws, buses'],
])}

<h2>What the differences mean in real life</h2>
<h3>Life and cost per year</h3>
<p>A battery that lasts three times as many cycles costs much less per year, even if its price is similar. That is the main reason LiFePO₄ wins for batteries used every day. Litpax 12.8V inverter batteries are rated for 3,000 cycles, and Litpax e-rickshaw batteries for over 4,000 cycles at 80% depth of discharge.</p>
<h3>Weight and space</h3>
<p>In a home, a few extra kilograms do not matter. In an electric scooter, they do. NMC lets a scooter carry more kilometres of energy in the space under the floor, which is why Litpax scooter packs use NMC 18650 cells.</p>
<h3>Safety</h3>
<p>Both chemistries are safe in a well-built pack with a good BMS and the right charger. LiFePO₄ handles heat and abuse better, which matters inside homes and under passenger seats.</p>
<h3>Voltage</h3>
<p>Because the cell voltages differ, packs are built with different cell counts. A 51.2V LiFePO₄ pack has 16 cells; a 48V NMC scooter pack has 13. They need different chargers and must not be swapped without checking the controller.</p>

<h2>Which to choose for your use</h2>
{table(['Use','Choose','Why'],[
['Home inverter','LiFePO₄','long life, stable, weight not critical'],
['Solar storage','LiFePO₄','cycles every day'],
['E-rickshaw','LiFePO₄','daily commercial cycling, heat on roads'],
['Electric scooter','NMC','space and weight are tight'],
['Portable power station','either; LiFePO₄ lasts longer','depends on weight vs life'],
['Medical device','depends on size and weight','often small NMC or LiFePO₄ packs'],
])}

<h2>Myths and facts</h2>
<ul>
<li><strong>"LiFePO₄ is not lithium-ion."</strong> It is. It is a lithium-ion battery with an iron phosphate cathode.</li>
<li><strong>"NMC is unsafe."</strong> Not true. With good cells, BMS, cooling and charger, NMC is used safely in millions of vehicles.</li>
<li><strong>"More voltage means more range."</strong> Range depends on energy (volts × Ah), not voltage alone.</li>
<li><strong>"Lithium must be fully drained before charging."</strong> No. Lithium has no memory; partial charging is fine.</li>
</ul>

<h2>Charging differences</h2>
{table(['Battery','Full charge voltage'],[
['12.8V LiFePO₄','14.2 – 14.6V'],
['51.2V LiFePO₄','about 58.4V'],
['48V NMC scooter (13S)','54.6V'],
['60V NMC scooter (16S)','67.2V'],
])}
<p>Always use the charger made for your battery's chemistry and cell count. See <a href="/blog/how-to-charge-lithium-battery-correctly">how to charge a lithium battery correctly</a>.</p>

<h2>How to tell which one you have</h2>
<p>Check the battery label for "LiFePO₄", "LFP" or "NMC". The nominal voltage also gives it away: 12.8V, 25.6V and 51.2V are LiFePO₄ values, while 48V scooter packs built from 13 cells are NMC. If you are unsure, the charger label usually names the chemistry too.</p>

<h2>Looking after each type</h2>
<ul>
<li><strong>Both:</strong> avoid heat, use the right charger, do not run to zero.</li>
<li><strong>NMC:</strong> avoid leaving fully charged in hot places for long; store at about 50–70% if unused.</li>
<li><strong>LiFePO₄:</strong> charge fully now and then so the BMS can balance cells.</li>
</ul>

<h2>The bottom line</h2>
<p>If the battery stays in one place and works every day, choose LiFePO₄. If it has to be light and compact, as in a scooter, NMC is the practical choice. In both cases, cell quality, the BMS and the charger matter as much as the chemistry itself.</p>

{faq(('Which is better, lithium-ion or LiFePO4?','LiFePO₄ is better for inverters, solar and e-rickshaws; NMC lithium-ion is better where light weight matters, like scooters.'),
('Is LiFePO4 a lithium-ion battery?','Yes. It is a lithium-ion battery that uses iron phosphate in the cathode.'),
('Does LiFePO4 last longer than lithium-ion?','Generally yes; LiFePO₄ is often rated 3,000–4,000+ cycles against about 800–1,200 for many NMC packs.'),
('Is LiFePO4 safer?','It is more thermally stable and more forgiving of heat and abuse than NMC.'),
('Why do scooters use NMC instead of LiFePO4?','NMC stores more energy in less space and weight, which scooters need.'),
('Can I charge LiFePO4 with a lithium-ion charger?','No. The voltages differ; use a charger made for your battery’s chemistry and cell count.'))}
{CTA['gen']}
'''

B['lithium-inverter-battery-life-years'] = f'''
<p>A good LiFePO₄ inverter battery usually lasts <strong>8 to 12 years</strong> in a home with daily power cuts, and often longer where cuts are rare. Life is rated in cycles: a Litpax 12.8V inverter battery is rated for <strong>3,000 cycles</strong>. A tubular lead-acid battery in similar use usually lasts only a few years.</p>
<p>This guide shows how to turn cycles into years for your home, what shortens battery life, and simple steps that keep a lithium inverter battery healthy for as long as possible.</p>

<h2>Cycles, depth of discharge and years</h2>
<p>One <strong>cycle</strong> is using and refilling the battery's full capacity, in one go or in parts. Two half-empty days add up to one cycle. <strong>Depth of discharge (DOD)</strong> is how much of the capacity you use before recharging.</p>
<p>Years ≈ rated cycles ÷ cycles you use per year. Calendar ageing and heat also play a part, so real life is usually a little less than the simple sum.</p>
{table(['How you use it','Cycles per year (approx.)','Years from 3,000 cycles (simple sum)','Realistic expectation'],[
['Long daily cuts, battery nearly emptied every day','about 330','about 9 years','8 – 10 years'],
['Daily short cuts, about half used','about 165','18 years','10 – 12+ years (calendar ageing limits it)'],
['Cuts a few times a week','under 100','30 years','10 – 15 years'],
['Daily solar cycling','about 350','about 8.5 years','7 – 10 years'],
])}
<p>These are estimates for guidance. Temperature, charging settings and battery quality change the result.</p>

<h2>Lithium vs tubular: life compared</h2>
{table(['','Tubular lead-acid','LiFePO₄ lithium'],[
['Typical life in daily-cut homes','a few years','8 – 12 years'],
['Usable energy','about half of rated','most of rated (Litpax 25.6V: 95% DOD)'],
['Self-discharge when idle','faster','about 1% per month (Litpax)'],
['Maintenance','distilled water, cleaning','none'],
['Effect of deep daily use','wears out quickly','designed for it'],
])}
<p>Over ten years, a home may replace a tubular battery two or three times, while one lithium battery keeps working. Compare costs in <a href="/blog/tubular-vs-lithium-inverter-battery">tubular vs lithium inverter battery</a>.</p>

<h2>What shortens a lithium battery's life</h2>
<ul>
<li><strong>Heat:</strong> the biggest enemy. A battery next to a stove, in direct sun or in a closed hot cupboard ages faster.</li>
<li><strong>Wrong charging settings:</strong> a lead-acid profile, high float voltage or equalisation stresses lithium cells.</li>
<li><strong>Running to empty every day:</strong> regular 100% DOD wears cells faster than stopping at 10–20%.</li>
<li><strong>Undersized battery:</strong> a battery too small for the load is pushed hard every time.</li>
<li><strong>Poor cells or BMS:</strong> unmatched cells drift apart and lose capacity early.</li>
</ul>

<h2>How to make it last longer</h2>
<ol>
<li><strong>Set the inverter for lithium.</strong> Use lithium mode, or set the correct charge voltage and turn equalisation off. See <a href="/blog/lithium-battery-with-normal-inverter">using a lithium battery with a normal inverter</a>.</li>
<li><strong>Keep it cool.</strong> Choose a shaded, ventilated spot, away from the kitchen and bathroom.</li>
<li><strong>Size it right.</strong> A battery with some spare capacity works less hard. See <a href="/blog/inverter-battery-size-1bhk-2bhk-3bhk">inverter battery size by home</a>.</li>
<li><strong>Avoid heavy loads you do not need.</strong> Switch off the geyser, iron and heaters during cuts.</li>
<li><strong>Let it charge fully now and then.</strong> This lets the BMS balance the cells.</li>
<li><strong>Check connections yearly.</strong> Loose terminals cause heat and voltage drops.</li>
</ol>

<h2>Signs the battery is ageing</h2>
{table(['Sign','What it means'],[
['Backup time is clearly shorter than when new','capacity has dropped; about 70–80% is normal end of rated life'],
['Inverter shows low battery soon after a cut starts','capacity loss, or a weak cell group'],
['Battery feels hot during normal use','possible cell or connection issue; get it checked'],
['Swelling, smell or noise','stop using it and call service'],
])}
<p>At the end of its rated cycles, a lithium battery does not suddenly stop. It still works, but holds less energy. Many homes keep using it until backup is too short for their needs.</p>

<h2>Warranty vs life</h2>
<p>Warranty and life are different things. Warranty is the period in which the maker will repair or replace a faulty battery. Life is how long the battery keeps doing a useful job, which is usually longer than the warranty. Keep your invoice and the battery's serial number for any claim.</p>

<h2>Litpax inverter batteries</h2>
<p>Litpax makes <a href="/products/inverter-battery-12-8v">12.8V</a>, <a href="/products/inverter-battery-25-6v">25.6V</a> and <a href="/products/inverter-battery-51-2v">51.2V</a> LiFePO₄ batteries for home inverters and solar. The 12.8V battery is rated for 3,000 cycles and weighs about 12 kg for 100Ah. The 25.6V battery offers 95% usable depth and replaces two 12V batteries.</p>

{faq(('How long does a lithium inverter battery last?','Usually 8–12 years with daily power cuts, and often longer where cuts are rare.'),
('How many years does a 3,000-cycle battery last?','About 9 years if used fully every day, and longer with lighter use, though heat and age also matter.'),
('Does a lithium inverter battery last longer than tubular?','Yes, typically several times longer in homes with daily power cuts.'),
('What reduces lithium battery life the most?','Heat and wrong charging settings, followed by running it to empty every day.'),
('Does a lithium battery need maintenance?','No water or cleaning is needed; keep it cool, dry and set the inverter for lithium.'),
('What happens at the end of a lithium battery’s life?','It keeps working but holds less energy, usually about 70–80% of its original capacity.'))}
{CTA['inv']}
'''

X = {}
X['e-rickshaw-battery-meter-soc-and-check-app'] = '''
<h2>Planning your day with the meter</h2>
<p>Once you trust your meter, it becomes a planning tool. Note the percentage at the start of the day and after each round trip for a week. You will soon know how many percent a typical trip uses, and when you need to head back to charge. Drivers who do this rarely get stranded, and they avoid running the battery to zero, which also helps it last longer.</p>
<ul>
<li>Start the day at 100% whenever you can.</li>
<li>Plan to finish with 15–20% left, not 0%.</li>
<li>If you need a lunchtime top-up, plug in for an hour around 40–50% rather than waiting until it is nearly empty.</li>
<li>In winter, expect slightly less range; in peak summer, park in shade between trips.</li>
</ul>

<h2>Reading the app: a quick guide</h2>
<p>If your battery has a Bluetooth BMS, the app usually opens on a summary screen. Here is what to look at.</p>
<ul>
<li><strong>SoC %:</strong> the main number. Trust this over the old dashboard meter.</li>
<li><strong>Current (A):</strong> positive while charging, negative while driving. Very high numbers on flat road can mean dragging brakes or a heavy load.</li>
<li><strong>Cell voltages:</strong> after a full charge, all cells should be within a few hundredths of a volt. A cell that stays much lower is worth reporting.</li>
<li><strong>Temperature:</strong> normal pack temperature is close to the air temperature plus a few degrees. A pack much hotter than that after normal driving needs a check.</li>
<li><strong>Cycles:</strong> helpful for tracking age and for warranty questions.</li>
</ul>
<p>Take a screenshot of the app if something looks wrong. It helps a service technician diagnose the problem quickly over the phone.</p>
'''
X['lithium-battery-cells-18650-32140-prismatic'] = '''
<h2>Cells and range: a simple example</h2>
<p>An 18650 cell holds a small amount of energy, roughly 9–13 Wh depending on the model. A scooter pack of around 1.5 kWh therefore needs well over a hundred cells. A prismatic LiFePO₄ cell of 100Ah at 3.2V holds 320 Wh on its own, so a 51.2V 100Ah pack needs just 16 cells. Fewer cells means fewer welds and connections to fail, while more small cells means the pack can be shaped to fit tight spaces like a scooter floor.</p>
<p>Neither approach is "better" in every case. The right design depends on the space available, weight limits, the current the motor needs, and how many years the pack must last.</p>

<h2>How heat affects different cells</h2>
<p>All lithium cells age faster when hot. Cylindrical cells have gaps between them that help heat escape, which suits high-current uses like scooter acceleration. Large prismatic cells hold heat in their centre, so pack designers keep currents moderate and place cells with care. In both cases, the BMS watches temperature and cuts power if cells get too hot.</p>
<ul>
<li>Keep any battery out of direct sun and closed hot spaces.</li>
<li>Give packs air around them where possible.</li>
<li>Let a hot battery cool before charging.</li>
</ul>

<h2>Recycling and end of life</h2>
<p>When a pack reaches the end of its useful life, the cells still contain valuable materials. Hand used batteries to an authorised recycler or back to the dealer, rather than throwing them away. Never burn, crush or open lithium cells at home.</p>
'''
X['types-of-lithium-batteries'] = '''
<h2>Reading a battery label</h2>
<p>A lithium battery label usually carries a few key numbers. Once you know what they mean, you can compare any two batteries.</p>
<ul>
<li><strong>Chemistry:</strong> LiFePO₄, LFP, NMC or "Li-ion".</li>
<li><strong>Nominal voltage:</strong> for example 12.8V, 25.6V, 51.2V, 48V or 60V.</li>
<li><strong>Capacity (Ah):</strong> how much charge it holds.</li>
<li><strong>Energy (Wh or kWh):</strong> volts × Ah ÷ 1000 gives kWh; the best figure for comparing batteries.</li>
<li><strong>Cycle rating:</strong> how many full cycles it is designed for, often with a DOD figure.</li>
<li><strong>IP rating:</strong> protection against dust and water, such as IP65.</li>
</ul>
<p>For help converting units, see <a href="/blog/ah-wh-kwh-battery-calculator-explained">Ah, Wh and kWh explained</a>.</p>

<h2>Price differences between types</h2>
<p>Price depends more on capacity, cell quality and the BMS than on chemistry alone. Per kWh, LiFePO₄ and NMC are now in a similar range in India. What changes the real cost is life: a LiFePO₄ battery that lasts three times as many cycles costs far less per year in daily use. For current market ranges by product, see <a href="/blog/lithium-battery-price-in-india">lithium battery price in India</a>.</p>

<h2>Common mistakes when choosing a type</h2>
<ul>
<li>Buying an NMC pack for a home inverter just because it is lighter: weight rarely matters at home, but cycle life does.</li>
<li>Comparing batteries by Ah alone, when the voltages differ.</li>
<li>Fitting a battery with the right voltage but the wrong charger.</li>
<li>Ignoring the BMS: two batteries with the same cells can perform very differently.</li>
<li>Choosing the cheapest option without asking whether the cells are new.</li>
</ul>
'''
X['lithium-ion-vs-lifepo4-which-is-better'] = '''
<h2>A cost-per-year example</h2>
<p>Imagine two home batteries with the same energy and a similar price. One is NMC rated for 1,000 cycles; the other is LiFePO₄ rated for 3,000 cycles. With one full cycle a day, the NMC battery reaches its rated life in under three years, while the LiFePO₄ battery reaches it in about eight to nine years. Even if the LiFePO₄ battery cost a little more, its cost per year would be far lower.</p>
<p>The picture flips for a scooter. There, the lighter NMC pack gives more kilometres in the space available, and a scooter usually does fewer full cycles per year than a home solar battery, so its shorter cycle life matters less.</p>

<h2>Temperature in Indian conditions</h2>
<p>Summer temperatures in much of India push batteries hard. Both chemistries age faster in heat, but LiFePO₄ tolerates it better and has a wider safety margin. That is one more reason it is the preferred choice for batteries kept indoors, in shops and under e-rickshaw seats in direct sun.</p>
<ul>
<li>Shade and ventilation help any battery last longer.</li>
<li>Never charge a battery that is too hot to touch comfortably.</li>
<li>A good BMS stops charging and discharging if cells get too hot.</li>
</ul>

<h2>Switching from one to the other</h2>
<p>You cannot swap an NMC pack for a LiFePO₄ pack (or the other way round) just by matching the label voltage. The full-charge and cut-off voltages differ, so the charger, and sometimes the controller or inverter settings, must change too. Ask the battery maker to confirm compatibility before you switch.</p>
'''
X['lithium-inverter-battery-life-years'] = '''
<h2>A real-life example</h2>
<p>Take a 2BHK home in a town with a two-hour power cut most evenings. Fans, lights, Wi-Fi and a TV draw about 350 W, so each cut uses about 700 Wh. A 25.6V 100Ah battery stores 2.56 kWh, so each cut uses only about a quarter of it. That is roughly one full cycle every four days, or about 90 cycles a year. At that rate, cycle wear is very slow, and the battery's life will be set mostly by calendar ageing and temperature: comfortably more than ten years if it is kept cool and charged correctly.</p>
<p>The same home with a smaller 12.8V 100Ah battery would use more than half the battery every evening, adding cycles about twice as fast. That is still far better than tubular, but it shows how a little extra capacity stretches battery life.</p>

<h2>Storage, travel and long breaks</h2>
<p>If you are away for weeks, a lithium battery loses very little charge on its own. Litpax inverter batteries self-discharge about 1% a month. Leave the inverter on so it can keep the battery topped up, or, if you switch everything off, leave the battery at around 50–70% and charge it fully when you return.</p>

<h2>Disposal at the end of life</h2>
<p>When the battery finally no longer meets your needs, hand it to an authorised recycler or back to your dealer. Lithium batteries contain valuable materials that can be recovered. Never throw a lithium battery in household waste, and never open, crush or burn it.</p>
'''
for k, v in X.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)

Y = {
'lithium-battery-cells-18650-32140-prismatic': '<p>In short: ask what cells are inside, whether they are new and matched, and how the pack is protected. Those three answers tell you more about a battery than its brand name or the shape of its cells.</p>',
'types-of-lithium-batteries': '''<h2>Quick decision guide</h2>
<p>If you are still unsure which type to buy, answer three questions. Will the battery stay in one place, like a home or shop? Choose LiFePO₄. Does it have to fit a small space and be light, like a scooter? NMC is usually the practical choice. Will it be used every single day for years, like an e-rickshaw or solar system? Choose LiFePO₄ for its long cycle life. After that, compare batteries of the chosen type by energy in kWh, cycle rating, BMS features, warranty and the service support you will get after you buy.</p>''',
'lithium-ion-vs-lifepo4-which-is-better': '''<h2>What to ask the seller</h2>
<p>Whichever chemistry you choose, ask the same few questions: which cells are inside and are they new, how many cycles is the pack rated for and at what depth of discharge, what protection the BMS gives, which charger comes with it, and how warranty claims are handled. A seller who answers these clearly is usually selling a battery worth buying.</p>''',
'lithium-inverter-battery-life-years': '<p>In short: a lithium inverter battery that is sized sensibly, kept cool and charged with lithium settings should give many years of trouble-free backup, far longer than the tubular battery it replaces.</p>',
}
for k, v in Y.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)

Z = {
'lithium-battery-cells-18650-32140-prismatic': '<p>If you are replacing a battery, give the maker the old pack’s label details and measurements. That makes it easy to match the right cells and layout.</p>',
'types-of-lithium-batteries': '<p>Not sure what you have or need? Send a photo of your current battery label, or tell us what you want to power, through our <a href="/contact">contact page</a>. We will suggest the right type and size, and explain why, in plain words.</p>',
'lithium-ion-vs-lifepo4-which-is-better': '<p>Still unsure? Tell us what the battery is for, how often you use it and how much space you have, through our <a href="/contact">contact page</a>. We will recommend the right chemistry and size for your use.</p>',
'lithium-inverter-battery-life-years': '<p>Want a battery sized for your home? Tell us your load and typical cut length through the <a href="/contact">contact page</a>, and we will suggest a size that keeps cycling light and life long.</p>',
}
for k, v in Z.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)
for k, v in {
'types-of-lithium-batteries': '<p>Whatever type you choose, buy from a maker that tells you the chemistry, the cell type, the cycle rating and the warranty in writing. Those details are the clearest sign of a battery that will last.</p>',
'lithium-ion-vs-lifepo4-which-is-better': '<p>Remember that a battery is a long-term purchase. Spending a little more on the right chemistry, good cells and a proper BMS usually saves money, time and trouble over the years you will use it.</p>',
}.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)
B['lithium-ion-vs-lifepo4-which-is-better'] = B['lithium-ion-vs-lifepo4-which-is-better'].replace('<h2>FAQ</h2>', '<p>Litpax builds both types, so we can recommend whichever genuinely suits your use.</p><h2>FAQ</h2>', 1)
