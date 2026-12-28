from cluster_common import *

B = {}

B['inverter-battery-size-1bhk-2bhk-3bhk'] = f'''
<p>As a quick guide, a <strong>1BHK</strong> home usually needs about <strong>1–1.5 kWh</strong> of lithium battery (a 12.8V 100Ah battery), a <strong>2BHK</strong> about <strong>2–3 kWh</strong> (25.6V 100Ah), and a <strong>3BHK</strong> about <strong>4–5 kWh</strong> or more (25.6V 200Ah or 51.2V 100Ah) for 3–4 hours of backup without AC. Your real need depends on what you run during cuts and how long they last.</p>
<p>This guide shows typical loads for each home size, a step-by-step method to work out your own number, backup time tables and the mistakes that lead to the wrong size.</p>

<h2>Quick size guide by home</h2>
{table(['Home','Typical backup load','Backup wanted','Battery energy','Example lithium battery'],[
['1BHK','2 fans, 3–4 lights, Wi-Fi, phone charging: about 200 W','3 – 4 hours','about 1 – 1.5 kWh','12.8V 100Ah (1.28 kWh)'],
['2BHK','3–4 fans, 6 lights, TV, Wi-Fi: about 350 W','3 – 4 hours','about 2 – 3 kWh','25.6V 100Ah (2.56 kWh)'],
['2BHK with fridge','above + fridge: about 500 W','3 – 4 hours','about 3 – 4 kWh','25.6V 150Ah (3.84 kWh)'],
['3BHK','5–6 fans, 8–10 lights, TV, fridge, Wi-Fi: about 650 W','3 – 4 hours','about 4 – 5 kWh','25.6V 200Ah or 51.2V 100Ah (5.12 kWh)'],
['3BHK + AC for 2 hours','above + 1.5-ton inverter AC','varies','8 kWh or more','51.2V 150–200Ah with a suitable inverter'],
])}
<p>These are starting points. A home with BLDC fans and LED lights needs much less than one with old fans and tube lights.</p>

<h2>Typical appliance power</h2>
{table(['Appliance','Typical watts'],[
['LED bulb','9 – 12 W'],
['LED tube light','18 – 22 W'],
['Ceiling fan (standard)','50 – 75 W'],
['Ceiling fan (BLDC)','about 30 W'],
['Wi-Fi router','10 – 20 W'],
['LED TV 32–43"','60 – 100 W'],
['Refrigerator (average running)','100 – 200 W'],
['Laptop','45 – 90 W'],
['Desktop computer + monitor','150 – 250 W'],
['Water purifier','25 – 60 W'],
['Inverter AC 1.5 ton (average)','1,000 – 1,500 W'],
])}

<h2>Work out your own size in four steps</h2>
<ol>
<li><strong>List what must run during a cut</strong>, with watts from the label or the table above.</li>
<li><strong>Add up the watts</strong> of everything that runs at the same time. This also tells you the inverter size: choose an inverter rated at least 25–30% above this.</li>
<li><strong>Multiply by the backup hours</strong> you want. That gives watt-hours (Wh).</li>
<li><strong>Divide by 0.8</strong> to allow for inverter losses and the reserve the battery keeps. Choose a battery with at least that many Wh.</li>
</ol>
<p><strong>Example:</strong> 350 W × 3 hours = 1,050 Wh. 1,050 ÷ 0.8 ≈ 1,310 Wh. A 12.8V 100Ah battery (1,280 Wh) is just short; a 25.6V 100Ah (2,560 Wh) gives comfortable headroom.</p>

<h2>Backup time by battery size</h2>
{table(['Battery','Energy','At 200 W','At 350 W','At 500 W','At 650 W'],[
['12.8V 100Ah','1.28 kWh','about 5 h','about 3 h','about 2 h','about 1.5 h'],
['25.6V 100Ah','2.56 kWh','about 10 h','about 6 h','about 4 h','about 3 h'],
['25.6V 150Ah','3.84 kWh','about 15 h','about 9 h','about 6 h','about 4.5 h'],
['25.6V 200Ah','5.12 kWh','about 20 h','about 12 h','about 8 h','about 6 h'],
['51.2V 100Ah','5.12 kWh','about 20 h','about 12 h','about 8 h','about 6 h'],
])}
<p>Times are approximate, using about 80% of stored energy. Fridges and fans on low speed draw less than their rated watts much of the time, so real backup is often a little longer.</p>

<h2>12V, 24V or 48V inverter?</h2>
<ul>
<li><strong>12V inverters</strong> (up to about 1 kVA) suit 1BHK and small 2BHK homes. Use a <a href="/products/inverter-battery-12-8v">12.8V lithium battery</a>.</li>
<li><strong>24V inverters</strong> (about 1.5–2.5 kVA) suit most 2BHK and 3BHK homes. Use a <a href="/products/inverter-battery-25-6v">25.6V lithium battery</a>; one replaces two 12V batteries.</li>
<li><strong>48V hybrid or solar inverters</strong> (3–5 kW and above) suit large homes, ACs and solar. Use a <a href="/products/inverter-battery-51-2v">51.2V lithium battery</a>.</li>
</ul>
<p>Higher voltage carries the same power with less current, so cables stay cooler and the system works more efficiently.</p>

<h2>Common sizing mistakes</h2>
<ul>
<li><strong>Counting Ah instead of kWh.</strong> A 12V 150Ah and a 24V 150Ah battery hold very different energy.</li>
<li><strong>Adding heavy loads by habit.</strong> Geysers, irons, microwaves and heaters drain any home battery fast; keep them off during cuts.</li>
<li><strong>Forgetting starting power.</strong> Fridges, pumps and ACs draw a surge at start-up; the inverter must handle it.</li>
<li><strong>Sizing for today only.</strong> If you plan to add a fridge or solar, choose a size that leaves room.</li>
<li><strong>Treating tubular and lithium Ah as equal.</strong> You can safely use only about half of a tubular battery's energy, but most of a lithium battery's.</li>
</ul>

<h2>Lithium vs tubular for the same home</h2>
<p>For the same backup, a tubular battery must be about twice as large in Ah, because only about half of it is safely usable. A home that needs 2 kWh of usable energy would need about 4 kWh of tubular battery, but only about 2.5 kWh of lithium. The lithium battery is also much lighter, charges faster and lasts many more years. See <a href="/blog/tubular-vs-lithium-inverter-battery">tubular vs lithium</a>.</p>

<h2>Planning for longer cuts and solar</h2>
<p>If cuts often last 6–8 hours, size up one step from the quick guide, or add solar so the battery refills during the day. A 2BHK with a 25.6V 150Ah battery and a small solar system can ride through long daytime cuts comfortably. For solar sizing, read <a href="/blog/how-many-kwh-battery-for-home-solar">how many kWh of battery your home needs</a>.</p>

<h2>A worked example for a 3BHK</h2>
<p>A family in a 3BHK wants 5 fans, 8 LED lights, a TV, Wi-Fi and the fridge on backup for 4-hour evening cuts. That is roughly 650 W. Over 4 hours: 2,600 Wh. Divided by 0.8: about 3,250 Wh. A 25.6V 150Ah battery (3.84 kWh) covers it with a margin. If they want room to add solar later, or the cuts are getting longer, a 25.6V 200Ah or 51.2V 100Ah (5.12 kWh) gives headroom.</p>

<h2>Need help sizing?</h2>
<p>Send us a list of what you want to run and how long your cuts usually last, through the <a href="/contact">contact page</a>. We will suggest the battery size and inverter voltage that fit.</p>

{faq(('Which inverter battery is best for a 2BHK?','A 25.6V 100Ah lithium battery (2.56 kWh) suits most 2BHK homes for 3–4 hours of fans, lights, TV and Wi-Fi.'),
('What size battery do I need for a 1BHK?','About 1–1.5 kWh, such as a 12.8V 100Ah lithium battery, for 3–4 hours of basic backup.'),
('Can an inverter battery run an AC?','Only a large system, such as a 51.2V lithium battery with a suitable inverter, can run an inverter AC for a few hours.'),
('How many hours will a 150Ah battery last?','A 25.6V 150Ah lithium battery runs about 350 W for around 9 hours, or 650 W for about 4.5 hours.'),
('How do I calculate inverter battery size?','Add watts × hours for what you run, divide by 0.8, and choose a battery with at least that many Wh.'),
('Is a bigger battery always better?','Not always; size it for your load and cut length with a little spare, which also helps the battery last longer.'))}
{CTA['inv']}
'''

B['lithium-battery-150ah-for-inverter-price'] = f'''
<p>A <strong>12.8V 150Ah lithium (LiFePO₄) inverter battery</strong> typically costs <strong>₹25,000 to ₹45,000</strong> in India (December 2026 listings). For comparison, a 150Ah tubular battery typically costs ₹14,000–₹20,000. The lithium battery costs more to buy, but gives much more usable backup, charges faster, needs no water and lasts many more years.</p>
<p>This guide covers what a 150Ah lithium battery holds, how long it runs your home, how it compares with tubular, and what to check before you buy.</p>

<h2>Typical prices</h2>
{table(['Battery','Energy','Typical price (Dec 2026)'],[
['12.8V 150Ah LiFePO₄','1.92 kWh','₹25,000 – ₹45,000'],
['25.6V 150Ah LiFePO₄','3.84 kWh','higher; between the 100Ah and 200Ah 25.6V ranges'],
['12V 150Ah tubular','1.8 kWh (about half usable)','₹14,000 – ₹20,000'],
])}
{PRICE_NOTE}
<p>For reference, 25.6V 100Ah lithium batteries list at about ₹28,000–₹55,000 and 25.6V 200Ah at about ₹45,000–₹62,000 and up.</p>

<h2>How much backup a 150Ah lithium battery gives</h2>
<p>A 12.8V 150Ah battery stores 1.92 kWh. Allowing about 20% for inverter losses and reserve, you can use roughly 1.5 kWh.</p>
{table(['Load during the cut','Watts (approx.)','12.8V 150Ah lithium','12V 150Ah tubular'],[
['2 fans + 4 LED lights + Wi-Fi','about 180 W','about 8 hours','about 4.5 hours'],
['3 fans + 6 lights + Wi-Fi + TV','about 350 W','about 4.5 hours','about 2.5 hours'],
['Above + fridge','about 500 W','about 3 hours','about 1.5 hours'],
])}
<p>These are estimates. Tubular backup assumes you use only about half the battery, which is what keeps it alive.</p>

<h2>Lithium 150Ah vs tubular 150Ah</h2>
{table(['','Tubular 150Ah','Lithium 12.8V 150Ah'],[
['Usable energy','about 0.9 kWh','about 1.5 – 1.7 kWh'],
['Weight','about 45–55 kg','much lighter'],
['Charging time after a cut','long; often all day','a few hours'],
['Maintenance','distilled water, terminal cleaning','none'],
['Life in daily-cut homes','a few years','8–12 years (Litpax 12.8V: 3,000 cycles)'],
['Self-discharge when idle','faster','about 1% per month (Litpax)'],
])}
<p>Because lithium gives almost twice the usable backup and lasts several times longer, its cost per year is usually lower than tubular for homes with regular cuts. More in <a href="/blog/tubular-vs-lithium-inverter-battery">tubular vs lithium inverter battery</a>.</p>

<h2>Is 150Ah the right size?</h2>
<ul>
<li><strong>Yes</strong> for a 1BHK or small 2BHK on a 12V inverter, with 2–4 hour cuts.</li>
<li><strong>Go bigger</strong> (25.6V 100–200Ah) if you have a 24V inverter, want the fridge on backup for long, or have cuts of 5+ hours.</li>
<li><strong>Go smaller</strong> (12.8V 100Ah) if your load is light and cuts are short.</li>
</ul>
<p>For a step-by-step method, see <a href="/blog/inverter-battery-size-1bhk-2bhk-3bhk">inverter battery size for 1BHK, 2BHK and 3BHK</a>.</p>

<h2>Does it work with your inverter?</h2>
<p>A 12.8V lithium battery works with most 12V inverters, but the charging voltage must suit lithium. Check whether your inverter has a lithium mode. If not, ask whether its boost and float voltages can be set to about 14.2–14.6V and 13.4–13.6V, with equalisation turned off. Read <a href="/blog/lithium-battery-with-normal-inverter">using a lithium battery with a normal inverter</a>.</p>

<h2>What makes one 150Ah battery cost more than another</h2>
<ul>
<li><strong>Cells:</strong> new, graded LiFePO₄ cells versus mixed or reused cells.</li>
<li><strong>BMS:</strong> continuous current rating, cell balancing, temperature protection, display.</li>
<li><strong>Case:</strong> metal or plastic, terminals, handles and indicators.</li>
<li><strong>Cycle rating:</strong> 2,000 cycles versus 3,000 or more.</li>
<li><strong>Warranty and service:</strong> how long, and who handles claims.</li>
</ul>

<h2>Checklist before you buy</h2>
{table(['Ask','Good answer'],[
['Chemistry?','LiFePO₄'],
['Cycle rating?','a stated figure, e.g. 3,000 cycles'],
['BMS current rating?','enough for your inverter’s maximum draw'],
['Will my inverter be set for lithium?','yes, checked at installation'],
['Warranty and service contact?','clear terms and a phone number'],
])}

<h2>Installation tips</h2>
<ul>
<li>Use short, thick cables and a fuse near the battery.</li>
<li>Place it in a dry, ventilated spot away from the kitchen and direct sun.</li>
<li>Remove or recycle the old tubular battery; do not connect lithium and lead-acid together.</li>
<li>Run a backup test with your real load after installation.</li>
</ul>

<h2>Recycling your old tubular battery</h2>
<p>When you switch, hand the old lead-acid battery to an authorised dealer or recycler. It contains lead and acid that must be handled properly, and many dealers give some value for it. Never dump an old battery with household waste.</p>

<h2>Litpax 12.8V and 25.6V batteries</h2>
<p>The <a href="/products/inverter-battery-12-8v">Litpax 12.8V LiFePO₄ battery</a> is rated for 3,000 cycles, weighs about 12 kg for 100Ah and self-discharges only about 1% a month. The <a href="/products/inverter-battery-25-6v">25.6V battery</a> comes in 100, 150, 200 and 300Ah with 95% usable depth.</p>

{faq(('What is the price of a 150Ah lithium inverter battery?','A 12.8V 150Ah LiFePO₄ battery typically costs ₹25,000–₹45,000 in India (December 2026).'),
('How long will a 150Ah lithium battery last on an inverter?','About 4.5 hours at 350 W (fans, lights, Wi-Fi, TV), or about 8 hours at 180 W.'),
('Is a 150Ah lithium battery better than a 150Ah tubular?','Yes for regular cuts: it gives almost twice the usable backup, charges faster and lasts much longer.'),
('Can I use a 150Ah lithium battery with my old inverter?','Usually yes, if the inverter has a lithium mode or its charging voltages can be set for lithium.'),
('How many years does a 150Ah lithium battery last?','Typically 8–12 years in homes with daily cuts; Litpax 12.8V batteries are rated for 3,000 cycles.'),
('Does a lithium inverter battery need water?','No. Lithium batteries need no water or regular maintenance.'))}
{CTA['inv']}
'''

B['72v-lithium-battery-for-electric-scooter'] = f'''
<p>A <strong>72V lithium battery</strong> is used in higher-performance electric scooters and motorcycles with a <strong>72V motor controller</strong>. It gives stronger acceleration and better hill-climbing than 48V or 60V systems. Typical 72V 40–45Ah packs list at about <strong>₹55,000–₹60,000</strong> in India (December 2026). Litpax's 72V-class option is the <strong>74V pack</strong>, built from 20 NMC cells in series, which charges to 84V.</p>
<p>This guide explains when 72V makes sense, how it compares with 48V and 60V, range and charging, and what to check before buying.</p>

<h2>72V vs 60V vs 48V at a glance</h2>
{table(['','48V','60V','72V-class (Litpax 74V)'],[
['Cells in series (NMC)','13','16','20'],
['Full charge voltage','54.6V','67.2V','84V'],
['Typical scooters','city scooters, low-speed models','most mid-range scooters','high-speed scooters, e-motorcycles'],
['Acceleration and hills','adequate','good','strongest'],
['Current for the same power','highest','medium','lowest'],
])}
<p>At the same power, higher voltage means lower current. Less current means less heat in the battery, cables and controller, which helps performance on long climbs and in summer.</p>

<h2>When a 72V battery makes sense</h2>
<ul>
<li>Your scooter or motorcycle has a <strong>72V controller</strong> (check the label).</li>
<li>You ride on <strong>highways or at higher speeds</strong> regularly.</li>
<li>Your route has <strong>steep slopes</strong> or you often carry a pillion rider.</li>
<li>You want a <strong>larger battery</strong> for long daily distances.</li>
</ul>
<p>Never fit a 72V or 74V battery to a 48V or 60V controller. It can damage the controller and motor. Upgrading voltage means changing the controller too, and the motor must be rated for it.</p>

<h2>Range and energy</h2>
<p>Range depends on energy in kWh (volts × Ah). A 72V 40Ah pack holds about 2.9 kWh; at 30–40 Wh per km, that is roughly 70–95 km of real riding. Faster riding uses more energy per km, so high-speed scooters often give fewer km per kWh than city scooters.</p>
{table(['Battery energy','At 30 Wh/km','At 40 Wh/km'],[
['about 2.2 kWh','about 73 km','about 55 km'],
['about 2.9 kWh','about 97 km','about 72 km'],
['about 3.6 kWh','about 120 km','about 90 km'],
])}

<h2>Charging a 72V-class battery</h2>
<ul>
<li>Use a lithium charger with an <strong>84V</strong> full voltage for a 20S NMC pack such as the Litpax 74V.</li>
<li>Charging time ≈ Ah ÷ charger amps, plus about 30–60 minutes; a 40Ah pack on an 8A charger takes about 5–6 hours from low.</li>
<li>Let the battery cool after a hard ride before charging.</li>
<li>Charge in a dry, ventilated place, never in rain.</li>
</ul>
<p>More on chargers: <a href="/blog/electric-scooter-battery-charging-time-charger">scooter battery charging time and charger</a>.</p>

<h2>What affects the price of a 72V battery</h2>
<ul>
<li><strong>Capacity (Ah):</strong> more Ah means more cells and more cost.</li>
<li><strong>Cells:</strong> new, graded NMC cells cost more but age evenly.</li>
<li><strong>BMS current rating:</strong> high-power scooters need a BMS that handles high peak currents.</li>
<li><strong>Case and fit:</strong> a pack shaped for your scooter's battery box.</li>
<li><strong>Charger and warranty.</strong></li>
</ul>
{PRICE_NOTE}

<h2>Buying checklist</h2>
{table(['Check','Why'],[
['Controller voltage on the label','the battery must match it'],
['Battery box size','the pack must fit with room for cables'],
['Connector type','must match the scooter and charger'],
['BMS continuous and peak current','must cover the motor’s demand'],
['Cycle rating and warranty','tells you how long it should last'],
])}

<h2>Looking after a high-power pack</h2>
<p>High-power riding generates more heat, and heat is what ages lithium cells fastest.</p>
<ul>
<li>Ride smoothly; full-throttle starts from every signal add heat and wear.</li>
<li>Park in shade, and do not charge straight after a hard ride.</li>
<li>Keep tyre pressure correct so the motor is not working harder than needed.</li>
<li>If the scooter will stand unused, store the battery at about 50–70%.</li>
</ul>

<h2>Safety</h2>
<p>A 72V-class pack carries enough voltage to be dangerous if handled carelessly. Do not open the battery, cut wires or bypass the BMS. Use only the matched charger. If the battery swells, smells or gets very hot, stop riding and call service. Read <a href="/blog/lithium-battery-safety-fire-swelling">lithium battery safety</a>.</p>

<h2>Litpax 74V scooter battery</h2>
<p>The <a href="/products/electric-bike-battery-74v">Litpax 74V battery</a> is built from NMC 18650 cells in a 20S layout, in multiple Ah options, rated for 800–1,200 cycles, with a BMS and a warranty of 12–36 months depending on the model. Send us your scooter model and controller details for a matched quote.</p>

{faq(('What is the price of a 72V lithium battery for a scooter?','Typical 72V 40–45Ah packs list at about ₹55,000–₹60,000 in India (December 2026).'),
('Is a 72V battery better than 60V?','Only if your controller and motor are rated for 72V; it then gives stronger acceleration and hill-climbing.'),
('Can I put a 72V battery in a 60V scooter?','No, not without changing to a controller and motor rated for the higher voltage.'),
('How many km does a 72V scooter battery give?','A 72V 40Ah pack (about 2.9 kWh) gives roughly 70–95 km depending on speed and load.'),
('What charger does a 72V lithium battery need?','A 20S NMC pack such as the Litpax 74V needs a lithium charger with an 84V full voltage.'),
('How long does a 72V lithium battery last?','Typically 800–1,200 full cycles, which is several years of normal riding.'))}
{CTA['scoot']}
'''

B['charging-lithium-battery-from-solar-panel'] = f'''
<p>You can charge a lithium battery from solar panels through a <strong>charge controller</strong> (or a hybrid inverter with one built in) that has a <strong>LiFePO₄ setting</strong>. Never connect panels straight to the battery. For most home systems an <strong>MPPT controller</strong> is the better choice, and the panel size should be roughly <strong>battery Wh ÷ 4</strong> to refill the battery from low on a sunny day.</p>
<p>This guide covers PWM vs MPPT, the exact charge settings for 12.8V, 25.6V and 51.2V batteries, panel sizing, wiring and the common mistakes that shorten battery life.</p>

<h2>Why you need a charge controller</h2>
<p>Solar panel voltage changes all day with sunlight and temperature. A charge controller turns that into the steady voltage and current a battery needs, then stops when the battery is full. Without it, panels can overcharge the battery or drain it at night.</p>

<h2>PWM or MPPT?</h2>
{table(['','PWM','MPPT'],[
['Cost','lower','higher'],
['Efficiency','lower; panel voltage must be close to battery voltage','higher, especially in heat and with higher-voltage panels'],
['Panel choice','limited','flexible; panels can be wired in series'],
['Best for','very small 12V systems','most home systems, 24V and 48V'],
])}
<p>An MPPT controller can harvest noticeably more energy from the same panels, which often pays for its extra cost in a year or two.</p>

<h2>Charge settings for lithium (LiFePO₄)</h2>
{table(['Battery','Absorption / boost','Float','Equalisation','Low-voltage disconnect (approx.)'],[
['12.8V LiFePO₄','14.2 – 14.6V','13.4 – 13.6V','off','about 11.5 – 12.0V'],
['25.6V LiFePO₄','28.4 – 29.2V','26.8 – 27.2V','off','about 23 – 24V'],
['51.2V LiFePO₄','56.8 – 57.6V','53.6 – 54.4V','off','about 46 – 48V'],
])}
<p>Choose the controller's "LiFePO₄" or "Lithium" profile if it has one; otherwise use a "User" profile with these values. Turn off temperature compensation (used for lead-acid) unless the battery maker says otherwise. Always confirm settings against your battery's datasheet.</p>

<h2>How many panels you need</h2>
<p>A sunny day in much of India gives about 4–5 peak sun hours. So panel watts ≈ battery Wh ÷ 4 refills the battery from low in a good day.</p>
{table(['Battery','Energy','Panels to refill from low (rough guide)'],[
['12.8V 100Ah','1.28 kWh','about 300 – 400 W'],
['12.8V 200Ah','2.56 kWh','about 600 – 800 W'],
['25.6V 100Ah','2.56 kWh','about 600 – 800 W'],
['25.6V 200Ah','5.12 kWh','about 1.3 – 1.6 kW'],
['51.2V 100Ah','5.12 kWh','about 1.3 – 1.6 kW'],
])}
<p>If you also run loads during the day, add their energy to the panel size. In winter and monsoon, output falls, so a little extra panel capacity helps.</p>

<h2>Sizing the controller</h2>
<ul>
<li><strong>Current:</strong> controller amps ≈ panel watts ÷ battery voltage, plus about 25% margin. Example: 800 W ÷ 25.6V ≈ 31A → choose a 40A controller.</li>
<li><strong>Voltage (MPPT):</strong> the panels' open-circuit voltage in series must stay below the controller's maximum input voltage, with margin for cold mornings.</li>
<li><strong>Battery voltage:</strong> the controller must support your battery voltage (12V, 24V or 48V).</li>
</ul>

<h2>Wiring it safely</h2>
<ol>
<li>Connect the <strong>battery to the controller first</strong>, so it detects the system voltage.</li>
<li>Then connect the <strong>panels</strong>.</li>
<li>Fit a <strong>fuse or DC breaker</strong> between controller and battery, close to the battery.</li>
<li>Use cables thick enough for the current, and keep them short.</li>
<li>Use a DC isolator on the panel side so you can disconnect safely.</li>
</ol>
<p>When disconnecting, reverse the order: panels first, then the battery.</p>

<h2>Common mistakes</h2>
{table(['Mistake','Result'],[
['Lead-acid profile left on','overcharge or equalisation stress on lithium cells'],
['Panels connected directly to battery','uncontrolled charging; damage risk'],
['Undersized cables','heat, voltage drop, slow charging'],
['No fuse between controller and battery','fire risk if a short occurs'],
['Panels shaded part of the day','much lower output than expected'],
['Battery in a hot rooftop box','faster ageing'],
])}

<h2>Hybrid inverters</h2>
<p>Many homes use a hybrid inverter that combines the solar controller, inverter and battery charger in one unit. The same rules apply: choose its lithium setting, check the voltages and turn equalisation off. The Litpax <a href="/products/inverter-battery-51-2v">51.2V battery</a> works with popular 48V hybrid inverters.</p>

<h2>Monitoring your system</h2>
<p>Most controllers show panel watts, battery voltage and charge current. Glance at them for a few days after installation. On a clear day you should see charge current climb in the morning, peak around noon, and taper as the battery approaches full. If the battery never reaches full on sunny days, the panels may be too small, shaded or dirty.</p>
<ul>
<li>Clean panels every few weeks, more often in dusty areas.</li>
<li>Check cable connections for heat or corrosion every few months.</li>
<li>Note your battery's charge each evening for a week to learn your system's pattern.</li>
</ul>

<h2>Portable solar charging</h2>
<p>For small needs, a portable power station with a built-in solar input is the simplest option. The <a href="/products/portable-inverter-1000w">Litpax Portable Inverter 1000W</a> has a 2 kWh battery and charges from solar or the wall.</p>

{faq(('Can I charge a lithium battery directly from a solar panel?','No. Always use a charge controller or hybrid inverter with a lithium setting.'),
('Is MPPT necessary for a lithium battery?','Not strictly, but MPPT is more efficient and suits most home systems.'),
('What voltage should I set to charge a 12.8V LiFePO4 battery from solar?','About 14.2–14.6V absorption and 13.4–13.6V float, with equalisation off.'),
('How many solar panels do I need for a 100Ah lithium battery?','About 300–400 W of panels for a 12.8V 100Ah battery.'),
('Which controller size do I need?','Panel watts ÷ battery voltage, plus about 25%; for example, a 40A controller for 800 W on 24V.'),
('Can a lithium battery charge on cloudy days?','Yes, but more slowly; lithium charges efficiently even in short sunny spells.'))}
{CTA['inv']}
'''

B['lithium-battery-dealership-cost-how-to-apply'] = f'''
<p>Starting a lithium battery dealership mainly needs <strong>shop space</strong>, <strong>opening stock</strong>, <strong>basic testing tools</strong> and <strong>working capital</strong>. The exact investment depends on the brand, your city and the stock you start with. Litpax shares dealer pricing and a suggested starter stock when you apply on the <a href="/dealers">dealers page</a>.</p>
<p>This guide explains what a dealership involves, how dealers earn, which products sell in most towns, the space and skills you need, and how to apply.</p>

<h2>Why lithium batteries are a good line to add</h2>
<p>Lithium batteries are replacing lead-acid in e-rickshaws, electric scooters, home inverters and solar systems across India. Many customers who bought lead-acid batteries a few years ago are now switching. A dealership lets an existing battery, auto-parts, electrical or solar shop serve that demand, and earn from fitting and service as well as sales.</p>

<h2>What you need to start</h2>
{table(['Item','What it involves'],[
['Shop or counter space','enough to display batteries and store stock safely, away from heat and water'],
['Opening stock','a few fast-moving models for your area'],
['Basic tools','digital multimeter, clamp meter, insulated tools, crimping tool'],
['Skills','fitting, charger and inverter set-up, simple diagnosis (training helps)'],
['Working capital','for stock, transport and customer credit'],
['Registration','GST registration and proper invoicing'],
])}

<h2>How dealers earn</h2>
<ul>
<li><strong>Margin on battery sales.</strong></li>
<li><strong>Charger and accessory sales:</strong> chargers, cables, fuses, mounting kits.</li>
<li><strong>Fitting and set-up:</strong> installing batteries and setting inverters for lithium.</li>
<li><strong>Service and replacements:</strong> checks, warranty handling and upgrades.</li>
<li><strong>Repeat fleet customers:</strong> e-rickshaw owners and delivery operators who buy many batteries.</li>
</ul>
<p>The most successful dealers are those customers trust for advice and after-sales help, not just the lowest price.</p>

<h2>What sells in most towns</h2>
{table(['Product','Who buys it','Litpax range'],[
['51.2V and 60V e-rickshaw batteries','e-rickshaw drivers and fleet owners','105Ah and 150Ah LiFePO₄'],
['48V and 60V scooter batteries','scooter owners replacing old packs','NMC packs in multiple Ah options'],
['12.8V and 25.6V inverter batteries','homes and shops with power cuts','100–300Ah LiFePO₄'],
['51.2V solar batteries','solar installers and homes','100–300Ah LiFePO₄'],
['Lithium chargers','everyone switching from lead-acid','matched to each pack'],
])}
<p>Start with what your existing customers already ask for. An auto-parts shop near an e-rickshaw stand will sell different stock from an electrical shop in a residential area.</p>

<h2>Skills and training</h2>
<p>You do not need to be an engineer, but basic electrical knowledge helps. A good dealer can:</p>
<ul>
<li>Check a controller or inverter label and pick the right battery voltage.</li>
<li>Fit a battery safely with the right cables and a fuse.</li>
<li>Set an inverter's charging for lithium.</li>
<li>Read voltages with a multimeter and spot common problems.</li>
<li>Explain charging and care to customers in simple words.</li>
</ul>
<p>Product and fitting guidance is part of onboarding with Litpax.</p>

<h2>Storing lithium batteries safely in the shop</h2>
<ul>
<li>Keep stock in a cool, dry place, out of direct sun.</li>
<li>Store batteries at partial charge, as delivered; do not leave them fully drained.</li>
<li>Keep terminals covered so they cannot touch metal.</li>
<li>Do not stack heavy items on battery cases.</li>
<li>Keep a fire extinguisher suitable for electrical fires in the shop.</li>
<li>Set aside any damaged or swollen battery and contact the supplier.</li>
</ul>

<h2>What Litpax offers dealers</h2>
<ul>
<li>Dealer pricing with clear price lists.</li>
<li>Factory warranty support from the Sirsa plant, with a 24×7 service helpline for your customers.</li>
<li>Shop material and an online catalogue you can share on WhatsApp.</li>
<li>A range across <a href="/products/3-wheeler">e-rickshaw</a>, <a href="/products/e-mobility">scooter</a>, <a href="/catalogue#cat-inv">inverter and solar</a>, portable and e-cycle batteries.</li>
<li>Products made at an ISO 9001:2015 certified plant, supplied to customers in 28 states.</li>
</ul>

<h2>How to apply</h2>
<ol>
<li>Fill in the form on the <a href="/dealers">dealers page</a> with your firm name, city, state and the product categories you want.</li>
<li>Our sales team calls you to understand your area, customers and space.</li>
<li>We share dealer pricing and suggest a starter stock.</li>
<li>You place the first order and receive product and fitting guidance.</li>
</ol>

<h2>Common mistakes new dealers make</h2>
<ul>
<li>Buying too much of one model before knowing local demand.</li>
<li>Selling a battery without checking the customer's controller or inverter.</li>
<li>Giving long credit without clear terms.</li>
<li>Not explaining charger and care rules, which leads to avoidable warranty claims.</li>
<li>Competing only on price instead of advice and service.</li>
</ul>

<h2>Growing the business</h2>
<p>Once the dealership is running, the next steps are usually fleet supply (e-rickshaw and delivery operators), solar installation partnerships, and service for batteries you did not sell. Keep a simple record of every battery sold, with serial number and customer phone number; it makes warranty claims easy and brings customers back for their next battery. For a wider view, read <a href="/blog/lithium-battery-business-in-india">starting a lithium battery business in India</a>.</p>

{faq(('How much does a lithium battery dealership cost?','It depends on brand, city and opening stock; apply and Litpax will share dealer pricing and a suggested starter stock.'),
('How do I become a Litpax dealer?','Fill in the form on the dealers page; our sales team will call you to discuss your area and stock.'),
('Do I need technical knowledge to sell lithium batteries?','Basic electrical knowledge helps; product and fitting guidance is part of onboarding.'),
('Which lithium batteries sell the most?','In most towns, 51.2V e-rickshaw batteries, 48V and 60V scooter batteries, and 12.8V and 25.6V inverter batteries.'),
('Can an existing battery shop add lithium?','Yes. Many lead-acid and auto-parts shops add lithium as customers switch.'),
('Do dealers handle warranty claims?','Dealers help customers and work with Litpax, which provides factory warranty support and a 24×7 helpline.'))}
{CTA['dealer']}
'''

X = {}
X['lithium-battery-150ah-for-inverter-price'] = '''
<h2>A worked example: is the extra cost worth it?</h2>
<p>Take a 2BHK with a 12V inverter and a two-hour cut most evenings, running about 300 W. That is 600 Wh a day. A 150Ah tubular battery gives about 900 Wh of safe usable energy, so it copes, but it is cycled deeply and usually needs replacing within a few years. A 12.8V 150Ah lithium battery uses less than half its capacity on the same cut, recharges in a few hours, and is rated for thousands of cycles.</p>
<p>Over ten years, the tubular route often means buying two or three batteries, plus distilled water and the hassle of replacements. The lithium route usually means one battery. Spread over its life, the lithium battery normally works out cheaper per year, as well as giving longer backup on the days you need it.</p>

<h2>Signs your current tubular battery needs replacing</h2>
<ul>
<li>Backup is much shorter than it used to be.</li>
<li>The inverter shows "low battery" soon after a cut starts.</li>
<li>The battery needs water more often, or the case is bulging.</li>
<li>White or green deposits build up quickly on the terminals.</li>
<li>The battery is more than four or five years old with daily cuts.</li>
</ul>
<p>If you see these signs, it is a good moment to switch to lithium rather than buying another tubular battery.</p>

<h2>Where to place the battery</h2>
<p>A lithium battery gives off no acid fumes, so it can sit indoors near the inverter. Choose a dry spot with some air around it, away from the kitchen stove, bathroom and direct sunlight. At about a quarter of the weight of a tubular battery of similar backup, it can also go on a sturdy shelf or wall bracket, freeing floor space.</p>
'''
X['72v-lithium-battery-for-electric-scooter'] = '''
<h2>Upgrading from 60V to 72V: what it involves</h2>
<p>Some riders ask whether they can upgrade their 60V scooter to 72V for more speed. It is possible on some vehicles, but it is not just a battery swap.</p>
<ol>
<li><strong>Motor:</strong> the motor must be rated for the higher voltage, or it can overheat.</li>
<li><strong>Controller:</strong> it must be replaced with a 72V-rated controller.</li>
<li><strong>Battery:</strong> a 72V-class pack that fits the battery box.</li>
<li><strong>Charger:</strong> an 84V lithium charger for a 20S pack.</li>
<li><strong>Wiring and fuses:</strong> checked for the new current and voltage.</li>
<li><strong>Brakes and tyres:</strong> higher speed needs good brakes and tyres.</li>
</ol>
<p>Also check whether the change affects your vehicle's registration category or warranty. For most riders, buying a scooter designed for 72V is simpler and safer than converting one.</p>

<h2>Signs a 72V pack needs attention</h2>
<ul>
<li>Range has fallen sharply on your usual route.</li>
<li>Power cuts out under hard acceleration while the meter shows charge.</li>
<li>The pack feels much hotter than usual after normal rides.</li>
<li>The charger stops early or takes much longer than before.</li>
</ul>
<p>Any of these is worth a check by a technician before the problem grows. Litpax owners can call our 24×7 <a href="/service">service line</a>.</p>

<h2>Is 72V right for you?</h2>
<p>If you mostly ride in town at moderate speeds, a 60V scooter is usually enough and costs less to run and replace. If you ride long distances at higher speeds, carry a pillion every day, or climb steep roads, a 72V-class system's extra power and lower current make a real difference.</p>
'''
X['charging-lithium-battery-from-solar-panel'] = '''
<h2>A worked example: a 24V home system</h2>
<p>Say you have a 25.6V 200Ah lithium battery (5.12 kWh) and use about 3 kWh each evening. To put that back on a sunny day with about 4.5 peak sun hours, you need roughly 3,000 ÷ 4.5 ≈ 670 W of panels, plus losses, so about 800–1,000 W. If you also run a fridge and fans during the day, add their energy too. Three or four modern 330–550 W panels usually do the job.</p>
<p>With 1,000 W of panels on a 24V battery, the charge current is about 1,000 ÷ 25.6 ≈ 39A, so a 50A MPPT controller gives a comfortable margin. The panels' combined open-circuit voltage must stay below the controller's limit, with extra room for cool mornings when panel voltage rises.</p>

<h2>Seasonal changes in solar charging</h2>
<ul>
<li><strong>Summer:</strong> long days, but heat lowers panel efficiency slightly. Keep the battery cool.</li>
<li><strong>Monsoon:</strong> cloudy days can halve output. A battery with spare capacity helps you through.</li>
<li><strong>Winter:</strong> shorter days and lower sun angle; tilt panels towards the south for better output.</li>
<li><strong>Dust:</strong> dusty panels can lose a noticeable share of output; clean them regularly.</li>
</ul>
<p>If the battery often fails to fill during monsoon or winter, consider adding a panel or two rather than a bigger battery.</p>
'''
X['lithium-battery-dealership-cost-how-to-apply'] = f'''
<h2>Working out your local demand</h2>
<p>Before deciding on stock, spend a week noting what customers ask for. Simple questions help:</p>
<ul>
<li>How many e-rickshaws and electric scooters run in your town, and where do they charge?</li>
<li>How often are power cuts, and do homes use 12V or 24V inverters?</li>
<li>Are solar installers active nearby, and who supplies their batteries?</li>
<li>Which battery problems do customers bring to you most often?</li>
</ul>
<p>Share these answers with our sales team when you apply. They help us suggest a starter stock that sells quickly, so your money is not stuck in slow-moving models.</p>

<h2>Running costs to plan for</h2>
{table(['Cost','What to plan'],[
['Rent and electricity','shop space and charging for display or testing'],
['Transport','bringing stock in and delivering to customers'],
['Staff','a helper trained in fitting and customer care'],
['Tools and spares','multimeter, cables, fuses, terminals, connectors'],
['Marketing','shop board, WhatsApp catalogue, local listings'],
])}
<p>Keeping these costs under control, and turning stock over quickly, matters as much as the margin on each battery.</p>
'''
for k, v in X.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)

Y = {
'72v-lithium-battery-for-electric-scooter': '<p>Send us your scooter model, controller label and battery box size, and we will tell you whether a Litpax 74V pack fits and which Ah option suits your daily distance.</p>',
'charging-lithium-battery-from-solar-panel': '<p>If you are not sure your controller settings are right, send a photo of its settings screen and your battery label to our <a href="/contact">team</a>, and we will check them for you.</p>',
'lithium-battery-dealership-cost-how-to-apply': '<p>Ready to start? Apply on the <a href="/dealers">dealers page</a>, or call the number at the top of this page and ask for the dealer team. We will take you through the next steps.</p>',
}
for k, v in Y.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)
for k, v in {
'72v-lithium-battery-for-electric-scooter': '<p>Whichever voltage you choose, the basics stay the same: match the controller, use the right charger, keep the pack cool and ride smoothly. That is what makes a scooter battery last.</p>',
'charging-lithium-battery-from-solar-panel': '<p>Set up correctly, solar charging is the kindest way to charge a lithium battery: gentle, daily and free.</p>',
'lithium-battery-dealership-cost-how-to-apply': '''<h2>What customers expect from a good dealer</h2>
<p>Customers buying a lithium battery for the first time often have the same questions: will it fit, how long will it last, how do I charge it, and who do I call if something goes wrong? A dealer who answers these clearly, fits the battery properly and picks up the phone when there is a problem quickly becomes the trusted name in the area. That trust brings repeat sales, referrals from drivers and neighbours, and fleet customers who buy many batteries at a time.</p>''',
}.items():
    B[k] = B[k].replace('<h2>FAQ</h2>', v + '<h2>FAQ</h2>', 1)
