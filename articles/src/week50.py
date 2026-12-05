"""Week 50 (2026) article pack. Facts come only from Litpax product pages and seed_products.json (December 2026)."""
import json, os

A = []

# 1 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="e rickshaw battery life", language="en", category="Guides",
cover="/uploads/products/51-2v-e-rickshaw-battery.webp",
slug="e-rickshaw-lithium-battery-life",
title="How long does an e-rickshaw lithium battery last? Cycles, years and what shortens life",
seo_title="E-Rickshaw Battery Life: Cycles, Years and Care | Litpax",
seo_desc="How long an e-rickshaw lithium battery lasts: what the cycle rating means, how to turn cycles into years, and the habits that shorten or extend life.",
excerpt="An e-rickshaw battery's life is counted in charge cycles, not months. Here is how to read the cycle rating, estimate years of use and avoid the habits that wear a battery out early.",
body_html="""
<p>An e-rickshaw lithium battery's life is measured in charge cycles, not months. Litpax LiFePO₄ e-rickshaw batteries are rated for more than 4,000 cycles at 80% depth of discharge, and Litpax rates their life at 3–4 times that of an old lead-acid set. How many years that gives you depends on how many cycles you use and how well the battery is treated.</p>
<p>In short: work out how many cycles you use in a year, compare that with the rating, and protect the battery from the things that shorten life most: charging while hot, the wrong charger, running it completely flat, heavy overloading and loose or wet connections. This guide explains each one.</p>

<h2>What a cycle rating actually means</h2>
<p>One cycle is one full charge and discharge. If you use half the battery in the morning, charge it, and use half again in the evening, that adds up to about one cycle, not two.</p>
<p>The rating also tells you how deep each cycle was. "More than 4,000 cycles at 80% DOD" means the battery was rated while using about 80% of its capacity each time. Regularly driving until the battery cuts out is harder on the cells than stopping with some charge left.</p>
<p>A battery does not stop working on its last rated cycle. It slowly holds less charge, so your range per charge drops over time. When the range no longer covers your working day, it is time to plan a replacement.</p>

<h2>Turning cycles into years</h2>
<p>First count how many cycles you use in a year. A rough guide:</p>
<table>
<thead><tr><th>How you work</th><th>Cycles per day</th><th>Cycles per year (300 working days)</th></tr></thead>
<tbody>
<tr><td>One shift, charge once at night</td><td>About 1</td><td>About 300</td></tr>
<tr><td>Night charge plus a midday top-up</td><td>About 1.5</td><td>About 450</td></tr>
<tr><td>Two shifts, two full charges</td><td>About 2</td><td>About 600</td></tr>
</tbody>
</table>
<p>Divide the rated cycle life by your yearly figure to see how many years of cycling the rating covers. Treat the answer as an upper guide, not a promise: heat, charging habits, load and the age of the battery all play a part. What is guaranteed is the warranty, which is 36 months on the Litpax 51.2V e-rickshaw battery.</p>

<h2>What shortens e-rickshaw battery life</h2>
<ul>
<li><strong>Charging when the battery is hot.</strong> The Litpax 51.2V pack is rated for charging between 0 and 45°C. After a long run in summer, let the pack cool before charging, and charge in the shade, not in direct sun.</li>
<li><strong>The wrong charger.</strong> LiFePO₄ needs a lithium CC/CV charger set to the right voltage: 58.4V for the 51.2V pack and 69.35V for the 60V pack. An old lead-acid charger is not suitable.</li>
<li><strong>Running it completely flat.</strong> The BMS cuts power to protect the cells, but driving to cut-off every day adds stress. Charge before the battery is nearly empty when you can.</li>
<li><strong>Heavy overloading.</strong> Heavy loads draw more current and warm the cells. If you regularly carry heavy goods, a 60V pack made for loaders may suit you better than a standard pack.</li>
<li><strong>Loose or dirty connections.</strong> A loose terminal heats up and can cause cut-outs. Check that cables and connectors are tight and clean.</li>
<li><strong>Leaving it empty for weeks.</strong> If the vehicle will stand unused, store the battery partly charged rather than empty, and check it from time to time.</li>
</ul>

<h2>Habits that help a battery last</h2>
<ul>
<li>Use the matching lithium charger and a stable power supply.</li>
<li>Keep the battery box closed and cables tidy. Litpax e-rickshaw packs have an IP65 sealed metal enclosure, but damaged cables or an open box still let problems in.</li>
<li>Never bypass the smart BMS. It balances the cells and protects against over- and under-voltage, short circuit, over-current and heat.</li>
<li>On compatible packs, check charge, voltage and health in the Litpax Connect app over Bluetooth.</li>
<li>Get a sudden drop in range checked early instead of running on.</li>
</ul>

<h2>Signs your battery is ageing</h2>
<p>A healthy battery gives about the same range day after day in similar conditions. Watch for range that falls well short of what you used to get, the vehicle cutting out under load, or the pack getting unusually warm. Note your daily distance when the battery is new. It makes changes easier to spot and helps the service team if you raise a warranty claim.</p>
<p>For a full comparison with older batteries, read <a href="/blog/lead-acid-vs-lithium-battery-for-e-rickshaw">lead-acid vs lithium for e-rickshaws</a>.</p>

<h2>FAQ</h2>
<h3>Is it bad to top up the battery during the day?</h3>
<p>No. Short top-ups with the correct lithium charger are fine for LiFePO₄. Just remember that partial charges add up to cycles in the same way as full ones.</p>
<h3>Will a bigger battery last longer?</h3>
<p>Often, yes. The 150 Ah version of the 51.2V battery stores 7.68 kWh against 5.37 kWh for the 105 Ah, so the same daily distance uses a smaller share of each charge and fewer cycles per year.</p>
<h3>How can I check my battery's health?</h3>
<p>Compatible Litpax packs show charge, voltage and health in the Litpax Connect app on Android and iOS. For other packs, contact our service team.</p>

<p>See both voltages on the <a href="/products/3-wheeler">Litpax e-rickshaw battery page</a>, or read <a href="/blog/51-2v-or-60v-which-e-rickshaw-battery">51.2V or 60V: which do I need?</a></p>
"""))

# 2 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="lithium inverter battery for home", language="en", category="Buying guides",
cover="/uploads/products/12-8v-12v-inverter-battery.webp",
slug="lithium-inverter-battery-for-home",
title="Lithium inverter battery for home: is it worth switching from tubular?",
seo_title="Lithium Inverter Battery for Home: Worth It? | Litpax",
seo_desc="Is a lithium inverter battery worth it for your home? Compare it with tubular on life, weight, backup and upkeep, and see which voltage you need.",
excerpt="A lithium inverter battery costs more on day one but lasts far longer than tubular. Here is how they compare, when switching makes sense and which battery suits your inverter.",
body_html="""
<p>For most homes with regular power cuts, a lithium (LiFePO₄) inverter battery is worth it if you plan to keep it for years. It is rated for far more charge cycles than a tubular lead-acid battery, lets you use more of its capacity, charges faster, weighs much less and needs no water topping. It costs more on day one, so the case is weakest where power cuts are rare and short.</p>
<p>The first step is matching the battery to your inverter: 12.8V for a 12V inverter, 25.6V for a 24V inverter, and 51.2V for larger solar and hybrid systems. Below is how to decide.</p>

<h2>Lithium vs tubular: the main differences</h2>
<table>
<thead><tr><th></th><th>Litpax 12.8V LiFePO₄ (100 Ah)</th><th>Tubular lead-acid</th></tr></thead>
<tbody>
<tr><td>Life</td><td>3,000 cycles</td><td>300–400 cycles</td></tr>
<tr><td>Weight</td><td>12 kg</td><td>About 50 kg</td></tr>
<tr><td>Usable capacity</td><td>95–99%</td><td>Lower: deep discharge shortens its life</td></tr>
<tr><td>Charging time</td><td>1–5 hours, depending on charger</td><td>Slower</td></tr>
<tr><td>Maintenance</td><td>None: no water, no acid</td><td>Water topping and terminal cleaning</td></tr>
</tbody>
</table>
<p>The lithium figures are from the Litpax 12.8V battery page. The weight difference matters if the battery sits in a cabinet, on an upper floor or anywhere you may need to move it.</p>

<h2>When switching makes sense</h2>
<ul>
<li>You get power cuts most days, so the battery is cycled often.</li>
<li>Your tubular battery is due for replacement anyway.</li>
<li>You want no water topping and no acid in the house.</li>
<li>Space or weight is a problem where the battery is kept.</li>
<li>You have solar panels, or plan to add them, and want to store daytime energy for the evening.</li>
</ul>
<p>If power cuts are rare and short, a tubular battery may still be the economical choice. Be honest about how often you really use backup.</p>

<h2>Which lithium battery fits your inverter</h2>
<table>
<thead><tr><th>Your inverter</th><th>Litpax battery</th><th>Capacity</th><th>Good for</th></tr></thead>
<tbody>
<tr><td>12V, single battery</td><td><a href="/products/inverter-battery-12-8v">12.8V LiFePO₄</a></td><td>100 Ah (1.28 kWh); other sizes on request</td><td>Lights, fans and a TV in a smaller home</td></tr>
<tr><td>24V, two batteries today</td><td><a href="/products/inverter-battery-25-6v">25.6V LiFePO₄</a></td><td>100, 150, 200 or 300 Ah</td><td>Larger homes; one battery replaces two 12V lead-acid batteries</td></tr>
<tr><td>Solar or hybrid inverter</td><td><a href="/products/inverter-battery-51-2v">51.2V LiFePO₄</a></td><td>100, 150, 200 or 300 Ah (5.12–15.36 kWh)</td><td>Home solar, shops, clinics and offices</td></tr>
</tbody>
</table>

<h2>How much backup will you get?</h2>
<p>A quick estimate: <strong>backup hours ≈ battery Wh × 0.95 ÷ load in watts</strong>. The 0.95 reflects the share of stored energy you can use. At a steady 400 W load:</p>
<ul>
<li>12.8V 100 Ah (1.28 kWh): about 3 hours</li>
<li>25.6V 100 Ah (2.56 kWh): about 6 hours</li>
<li>25.6V 150 Ah (3.84 kWh): about 9 hours</li>
<li>25.6V 200 Ah (5.12 kWh): about 12 hours</li>
<li>25.6V 300 Ah (7.68 kWh): about 18 hours</li>
</ul>
<p>These are estimates at a constant load. Real backup depends on your inverter and appliances. For worked examples, see <a href="/blog/lithium-inverter-battery-backup-time-and-size">how to work out backup time and the right size</a>.</p>

<h2>Before you switch: check your inverter</h2>
<ul>
<li><strong>Battery type setting.</strong> The inverter should offer a lithium (LiFePO₄) or user-defined battery setting. The Litpax product pages include setup tables for installers.</li>
<li><strong>Charge voltage.</strong> It must suit LiFePO₄. For the 25.6V battery, the recommended charge voltage is 28.4–29.2V.</li>
<li><strong>No mixing.</strong> Do not connect a lithium battery alongside old lead-acid batteries in the same system.</li>
<li><strong>Placement.</strong> Keep the battery upright in a dry place with some air around it.</li>
</ul>

<h2>FAQ</h2>
<h3>Can I use a lithium battery with my existing home inverter?</h3>
<p>Often, yes, if the inverter has a lithium or user-defined battery setting. Send us your inverter model and typical load and we will confirm the right battery and backup time.</p>
<h3>How long will a lithium inverter battery last?</h3>
<p>Litpax inverter batteries are rated for 3,000 cycles at 80% depth of discharge. How many years that means depends on how often your power goes.</p>
<h3>What protects the battery?</h3>
<p>A built-in BMS protects against over- and under-voltage, short circuit and over-temperature.</p>

<p>Compare all three in the <a href="/catalogue#cat-inv">inverter and solar battery catalogue</a>, or read <a href="/blog/12v-100ah-lithium-battery-price-guide">what decides the price of a 12V 100Ah lithium battery</a>.</p>
"""))

# 3 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="51.2v 105ah lithium battery", language="en", category="Buying guides",
cover="/uploads/products/51-2v-e-rickshaw-battery.webp",
slug="51-2v-105ah-lithium-battery",
title="51.2V 105Ah lithium battery for e-rickshaws: specs, energy and fit",
seo_title="51.2V 105Ah Lithium Battery for E-Rickshaw | Litpax",
seo_desc="The 51.2V 105Ah LiFePO₄ e-rickshaw battery explained: 5.37 kWh energy, charging, size, cycle life, which vehicles it fits and when to choose 150Ah.",
excerpt="The 51.2V 105Ah LiFePO₄ pack is the standard-size lithium battery for e-rickshaws. Here are its specifications, what the numbers mean and how to check it fits your vehicle.",
body_html="""
<p>A 51.2V 105Ah lithium battery is the standard-size LiFePO₄ pack for e-rickshaws. It stores 5.37 kWh of energy and charges to 58.4V with a lithium charger. The Litpax version is rated for more than 4,000 cycles at 80% depth of discharge and comes with a 36-month warranty. It is made for e-rickshaws with 1000–1500 W motors on regular city routes.</p>
<p>If you run long shifts or carry heavy loads, the 150Ah version of the same battery (7.68 kWh) is usually the better match. The details are below.</p>

<h2>51.2V 105Ah specifications at a glance</h2>
<table>
<thead><tr><th>Specification</th><th>Litpax 51.2V 105 Ah</th></tr></thead>
<tbody>
<tr><td>Cell chemistry</td><td>LiFePO₄ (lithium iron phosphate)</td></tr>
<tr><td>Configuration</td><td>16S (16 × 3.2V cells in series)</td></tr>
<tr><td>Energy</td><td>5.37 kWh</td></tr>
<tr><td>Charge voltage</td><td>58.4V</td></tr>
<tr><td>Discharge cut-off voltage</td><td>40V</td></tr>
<tr><td>Cycle life</td><td>More than 4,000 cycles at 80% DOD</td></tr>
<tr><td>BMS</td><td>Smart BMS with cell balancing</td></tr>
<tr><td>Protection</td><td>Over/under voltage, short circuit, over-current, thermal</td></tr>
<tr><td>Operating temperature</td><td>Charge 0–45°C, discharge −20 to 60°C</td></tr>
<tr><td>Enclosure</td><td>IP65 sealed metal</td></tr>
<tr><td>Dimensions</td><td>53.5 × 38.5 × 20 cm (L × W × H)</td></tr>
<tr><td>Warranty</td><td>36 months</td></tr>
</tbody>
</table>

<h2>What "51.2V" and "105Ah" mean</h2>
<p>51.2V is the nominal voltage of 16 LiFePO₄ cells in series, each 3.2V. 105Ah is the capacity. Multiply the two to get energy: 51.2 × 105 = 5,376 Wh, or 5.37 kWh.</p>
<p>That kWh figure is the fair way to compare batteries, because Ah alone can mislead when voltages differ. If you use about 80% of the battery each day, that is roughly 4.3 kWh of energy for driving.</p>

<h2>Will it fit my e-rickshaw?</h2>
<ul>
<li><strong>Motor:</strong> made for e-rickshaws with 1000–1500 W motors.</li>
<li><strong>Controller:</strong> your controller must suit a 51.2V lithium pack. Check the label on the controller or the vehicle manual. If you are unsure, send us your vehicle model.</li>
<li><strong>Charger:</strong> a lithium CC/CV charger set to 58.4V. An old lead-acid charger is not suitable.</li>
<li><strong>Space:</strong> measure your battery tray. The 105 Ah pack is 53.5 × 38.5 × 20 cm; the 150 Ah pack is a different shape at 39 × 38 × 28 cm.</li>
</ul>
<p>Do not fit a 60V battery to a vehicle whose controller is not rated for 60V. If your vehicle needs more power, read <a href="/blog/51-2v-or-60v-which-e-rickshaw-battery">51.2V or 60V: which e-rickshaw battery do I need?</a></p>

<h2>105Ah or 150Ah?</h2>
<table>
<thead><tr><th></th><th>105 Ah Standard</th><th>150 Ah Long range</th></tr></thead>
<tbody>
<tr><td>Energy</td><td>5.37 kWh</td><td>7.68 kWh</td></tr>
<tr><td>Dimensions</td><td>53.5 × 38.5 × 20 cm</td><td>39 × 38 × 28 cm</td></tr>
<tr><td>Choose if</td><td>You run regular city routes</td><td>You run long shifts or carry heavy loads</td></tr>
</tbody>
</table>
<p>A larger battery also uses a smaller share of its capacity for the same distance, so it goes through fewer cycles each year. For more on the bigger pack, see <a href="/blog/51-2v-150ah-battery-for-electric-rickshaw">the 51.2V 150Ah battery for e-rickshaws</a>.</p>

<h2>Looking after a 105Ah pack</h2>
<ul>
<li>Charge with the matching lithium charger, in the shade, after a hot pack has cooled.</li>
<li>Avoid driving to cut-off every day; charge before the battery is nearly empty.</li>
<li>Keep connections tight and the battery box closed.</li>
<li>On compatible packs, check charge, voltage and health in the Litpax Connect app.</li>
</ul>

<h2>FAQ</h2>
<h3>How far will a 51.2V 105Ah battery go on one charge?</h3>
<p>Range depends on your vehicle, load, roads and driving. Compare packs by energy (5.37 kWh here), and share your vehicle model and daily route with us for an estimate.</p>
<h3>Can I replace my lead-acid batteries with it?</h3>
<p>Yes, as long as your controller suits a 51.2V lithium pack and you switch to the matching lithium charger. Our team can confirm fit for your model.</p>
<h3>Is it waterproof?</h3>
<p>The enclosure is rated IP65: dust-tight and protected against water jets, which suits rain and road spray. It is not meant to be submerged.</p>

<p>Full specifications and a quote form are on the <a href="/products/electric-rikshaw-battery-51-2v">51.2V e-rickshaw battery page</a>.</p>
"""))

# 4 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="lithium battery manufacturer in haryana", language="en", category="Guides",
cover="/uploads/products/cat-emob.webp",
slug="lithium-battery-manufacturer-in-haryana",
title="Lithium battery manufacturing in Haryana: what to look for when buying locally",
seo_title="Lithium Battery Manufacturer in Haryana | Litpax",
seo_desc="Buying lithium batteries in Haryana? Why a local maker helps, what to check on chemistry, BMS, quality and warranty, and how to send a useful enquiry.",
excerpt="Buying from a battery maker close to you makes it easier to visit, ask technical questions and get service. Here is what to check, and what Litpax builds at its Sirsa plant.",
body_html="""
<p>If you are looking for a lithium battery manufacturer in Haryana, buying from a local plant lets you see where your batteries are made, speak directly to the people who build them and reach service support without a long chain of middlemen. Litpax Technology designs, assembles and tests lithium-ion and LiFePO₄ battery packs at its plant in the HSIIDC Industrial Area, Hisar Road, Sirsa.</p>
<p>Whoever you buy from, the same checks apply: the right chemistry for the job, a proper BMS, a certified quality system, in-house testing, a clear warranty and real after-sales support. This guide covers each one.</p>

<h2>Why buying from a local manufacturer helps</h2>
<ul>
<li><strong>You can visit.</strong> Seeing production and testing tells you more than a brochure. Contact us to arrange a visit to the Sirsa plant.</li>
<li><strong>Direct technical answers.</strong> Questions about controller fit, inverter settings or charger voltage go to people who know the product.</li>
<li><strong>Service you can reach.</strong> For warranty or technical issues, the service team is a phone call or WhatsApp message away.</li>
<li><strong>Custom work is easier.</strong> OEMs and fleets can discuss a custom voltage, size or connector in person, which saves rounds of emails.</li>
</ul>

<h2>What to check before you buy</h2>
<table>
<thead><tr><th>Check</th><th>What to ask</th><th>At Litpax</th></tr></thead>
<tbody>
<tr><td>Chemistry</td><td>LiFePO₄ or NMC, and why for this use?</td><td>LiFePO₄ for e-rickshaws, loaders, inverters and solar; NMC 18650 cells for electric scooters and bikes</td></tr>
<tr><td>BMS</td><td>What does it protect against? Does it balance cells?</td><td>Smart BMS on every pack</td></tr>
<tr><td>Quality system</td><td>Is manufacturing certified?</td><td>ISO 9001:2015 certified</td></tr>
<tr><td>Testing</td><td>Are packs tested where they are built?</td><td>In-house production and testing at the Sirsa plant</td></tr>
<tr><td>Warranty</td><td>How many months, and who handles claims?</td><td>Depends on the product, for example 36 months on the 51.2V e-rickshaw battery</td></tr>
<tr><td>Support</td><td>Who do I call when something goes wrong?</td><td>24×7 customer and technical support</td></tr>
<tr><td>Monitoring</td><td>Can I see the battery's health?</td><td>Litpax Connect app on compatible packs (Android and iOS)</td></tr>
</tbody>
</table>
<p>For a longer checklist, see <a href="/blog/how-to-choose-lithium-battery-manufacturer-india">how to choose a lithium battery manufacturer in India</a>.</p>

<h2>What Litpax makes in Sirsa</h2>
<ul>
<li><a href="/products/3-wheeler">E-rickshaw and loader batteries</a>: 51.2V and 60V LiFePO₄.</li>
<li><a href="/products/e-mobility">Electric scooter and bike batteries</a>: 48V, 60V and 74V NMC lithium-ion packs.</li>
<li><a href="/catalogue#cat-inv">Inverter and solar batteries</a>: 12.8V, 25.6V and 51.2V LiFePO₄.</li>
<li><a href="/products/portable-inverter-1000w">Portable inverter 1000W</a> with 2 kWh built in, and a <a href="/products/portable">311Wh power bank</a>.</li>
<li><a href="/products/e-cycle">Electric cycle batteries</a> in 25.6V and 36V.</li>
<li><a href="/products/medical">Medical batteries</a>: small cells and packs for medical equipment.</li>
<li><a href="/products/custom">Custom battery packs</a> built to an OEM's voltage, capacity, size and connector needs.</li>
</ul>

<h2>For dealers in Haryana</h2>
<p>Shops that want to sell and service lithium batteries can apply through the <a href="/dealers">dealer programme</a>. Dealers get factory warranty support from the Sirsa plant and marketing material such as shop boards and brochures.</p>

<h2>How to send an enquiry that gets a quick answer</h2>
<p>Include these details in your first message:</p>
<ul>
<li>Your vehicle model or application</li>
<li>The voltage and capacity you need</li>
<li>Quantity and your city</li>
<li>Your existing charger or inverter details</li>
</ul>
<p>The office is open Monday to Saturday, 9:00 AM to 7:00 PM, and closed on Sunday. The team usually replies within one working day.</p>

<h2>FAQ</h2>
<h3>Where is the Litpax factory?</h3>
<p>72B HSIIDC Industrial Area, Hisar Road, Sirsa – 125055, Haryana, India.</p>
<h3>Can I buy directly from Litpax?</h3>
<p>Yes. Litpax supplies through brand partners, dealers and directly. Send an enquiry and our team will suggest the best route for your quantity and city.</p>
<h3>Do you make batteries for vehicle brands?</h3>
<p>Yes. We build packs to an OEM's voltage, capacity, size and connector requirements. Start on the <a href="/products/custom">custom packs page</a>.</p>

<p>For phone numbers, directions and the enquiry form, visit the <a href="/contact">contact page</a>, or read more <a href="/about">about Litpax</a>.</p>
"""))

# 5 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="60v lithium battery for electric scooter", language="en", category="Buying guides",
cover="/uploads/products/60v-electric-bike-battery.webp",
slug="60v-lithium-battery-for-electric-scooter",
title="60V lithium battery for electric scooters: compatibility, range and charging",
seo_title="60V Lithium Battery for Electric Scooter: Guide | Litpax",
seo_desc="Is a 60V lithium battery right for your electric scooter? Check controller and motor fit, how capacity affects range, and how to charge it correctly.",
excerpt="Thinking of a 60V lithium battery for your electric scooter? Here is how to check it fits, how capacity affects range, how to charge it and how it compares with 48V and 74V packs.",
body_html="""
<p>A 60V lithium battery suits electric scooters with a 60V-rated controller and a 1000–1200 W hub motor. The Litpax 60V pack uses 16 NMC 18650 cells in series (59.2V nominal), charges to 67.2V and is rated for 800–1200 cycles to 80% capacity. It is built in multiple Ah options, so you can choose the capacity that suits your daily distance and battery box.</p>
<p>The key rule is simple: the battery voltage must match what your controller is rated for. Do not put a 60V battery on a scooter whose controller is rated for a lower voltage. Below is how to check fit, think about range and charge correctly.</p>

<h2>Will a 60V battery fit my scooter?</h2>
<table>
<thead><tr><th>Check</th><th>Litpax 60V pack suits</th></tr></thead>
<tbody>
<tr><td>Motor power</td><td>1000–1200 W BLDC hub motors</td></tr>
<tr><td>Controller</td><td>60V rated</td></tr>
<tr><td>Continuous current</td><td>Up to 30 A</td></tr>
<tr><td>Peak current</td><td>Up to 60 A (acceleration and hill climbs)</td></tr>
<tr><td>Typical load</td><td>120–150 kg (rider and luggage)</td></tr>
<tr><td>Charger</td><td>67.2V CC-CV, 5–10 A recommended</td></tr>
<tr><td>Fitment</td><td>Under-seat or chassis battery box; enclosure can be made to suit your scooter model</td></tr>
</tbody>
</table>
<p>The controller rating is usually printed on the controller itself or in the scooter manual. If you cannot find it, send us your scooter model.</p>

<h2>48V, 60V or 74V: what is the difference?</h2>
<table>
<thead><tr><th>Litpax pack</th><th>Cells in series</th><th>Full charge</th><th>Controller</th><th>Typical top speed*</th></tr></thead>
<tbody>
<tr><td><a href="/products/electric-bike-battery-48v">48V</a></td><td>13S</td><td>54.6V</td><td>48V rated</td><td>35–55 km/h</td></tr>
<tr><td>60V</td><td>16S</td><td>67.2V</td><td>60V rated</td><td>40–65 km/h</td></tr>
<tr><td><a href="/products/electric-bike-battery-74v">74V</a></td><td>20S</td><td>84.0V</td><td>72V rated</td><td>55–80 km/h</td></tr>
</tbody>
</table>
<p>*Top speed depends on the motor, gearing and load. All three use NMC 18650 cells, a smart BMS and a metal case, and all are rated for 800–1200 cycles. Choose the voltage your controller is rated for, not simply the biggest number.</p>

<h2>How capacity affects range</h2>
<p>The 60V pack is built from 9 to 20 cells in parallel (9P to 20P). More cells in parallel means more Ah, more stored energy and more range, but also a bigger and heavier pack. Energy in watt-hours is roughly the nominal voltage (59.2V) multiplied by the Ah.</p>
<p>Range also depends on motor power, rider weight, speed, roads and how often you stop and start. The <a href="/products/electric-bike-battery-60v">60V product page</a> shows estimated range for each capacity with 1000 W and 1200 W motors. Use those as a guide; actual range may differ.</p>

<h2>Charging a 60V scooter battery correctly</h2>
<ul>
<li>Use a 67.2V CC-CV lithium charger; 5–10 A is recommended.</li>
<li>Expect a full charge in about 3–4 hours, against 8–10 hours for lead-acid.</li>
<li>Charge between 0 and 45°C. After a long ride on a hot day, let the pack cool first.</li>
<li>Do not use an old lead-acid charger or a charger meant for a different voltage.</li>
</ul>

<h2>What protects the pack</h2>
<p>The smart BMS protects against over-charge, over-discharge, over-current, short circuit and high temperature, and balances the cells. The pack sits in a heavy metal case that is shock-proof and weather-proof. The warranty is 12–36 months, as per policy.</p>

<h2>Switching from lead-acid</h2>
<ul>
<li>60–70% lighter, which helps pickup and range.</li>
<li>800–1200 cycles against 250–300 for lead-acid.</li>
<li>90–95% efficiency against 70–75%.</li>
<li>No water topping or corrosion to deal with.</li>
</ul>
<p>It costs more at the start, but Litpax rates the pack for 3–5 years of reliable use, compared with about a year for lead-acid.</p>

<h2>FAQ</h2>
<h3>Which Ah 60V battery do I need?</h3>
<p>It depends on your daily distance and the space in your battery box. Tell us your scooter model, motor power and daily kilometres and we will suggest a size.</p>
<h3>Can I upgrade my 48V scooter to a 60V battery?</h3>
<p>Only if the controller and the rest of the electrics are rated for 60V. Otherwise stay with the <a href="/products/electric-bike-battery-48v">48V electric scooter battery</a> and choose a higher capacity. Read our <a href="/blog/48v-lithium-battery-for-electric-scooter">48V scooter battery guide</a> for more.</p>
<h3>Can the battery fit an unusual battery box?</h3>
<p>Yes. The enclosure can be made to suit your scooter model.</p>

<p>See range estimates for every capacity on the <a href="/products/electric-bike-battery-60v">60V electric bike battery page</a>, or compare all sizes in the <a href="/products/e-mobility">e-mobility battery range</a>.</p>
"""))

# 6 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="लिथियम इन्वर्टर बैटरी", language="hi", category="हिंदी गाइड",
cover="/uploads/products/cat-inv.webp",
slug="lithium-inverter-battery-hindi-guide",
title="लिथियम इन्वर्टर बैटरी: घर के लिए फायदे, बैकअप और सही साइज",
seo_title="लिथियम इन्वर्टर बैटरी: फायदे, बैकअप और साइज | Litpax",
seo_desc="घर के लिए लिथियम इन्वर्टर बैटरी: ट्यूबलर से फर्क, 12.8V, 25.6V या 51.2V में से कौन-सी लें, कितना बैकअप मिलेगा और लगाने से पहले क्या देखें।",
excerpt="लिथियम इन्वर्टर बैटरी लेने से पहले जानें: इसके फायदे, आपके इन्वर्टर के लिए सही वोल्टेज, कितना बैकअप मिलेगा और लगाने से पहले किन बातों का ध्यान रखें।",
body_html="""
<p>लिथियम इन्वर्टर बैटरी (LiFePO₄) घर के लिए ट्यूबलर लेड-एसिड बैटरी का हल्का, लंबी लाइफ वाला और बिना देखभाल वाला विकल्प है। Litpax की लिथियम इन्वर्टर बैटरी 80% डिस्चार्ज पर 3000 चार्ज साइकिल के लिए रेटेड है, इसमें पानी डालने की ज़रूरत नहीं होती और 12.8V 100Ah बैटरी का वज़न सिर्फ़ 12 किलो है।</p>
<p>सही बैटरी चुनने के लिए दो बातें देखें: आपका इन्वर्टर कितने वोल्ट का है, और आपको कितने घंटे का बैकअप चाहिए। इस लेख में दोनों बातें आसान भाषा में समझाई गई हैं।</p>

<h2>लिथियम इन्वर्टर बैटरी के फायदे</h2>
<ul>
<li><strong>लंबी लाइफ:</strong> 3000 चार्ज साइकिल, जबकि लेड-एसिड बैटरी 300–400 साइकिल।</li>
<li><strong>ज़्यादा इस्तेमाल लायक क्षमता:</strong> बैटरी की 95–99% क्षमता काम में आती है।</li>
<li><strong>जल्दी चार्ज:</strong> चार्जर के हिसाब से 1 से 5 घंटे।</li>
<li><strong>हल्की:</strong> 12.8V 100Ah बैटरी 12 किलो की, जबकि लेड-एसिड लगभग 50 किलो।</li>
<li><strong>कोई देखभाल नहीं:</strong> न पानी डालना, न एसिड, न टर्मिनल की सफ़ाई का झंझट।</li>
<li><strong>BMS सुरक्षा:</strong> अंदर लगा BMS ज़्यादा या कम वोल्टेज, शॉर्ट सर्किट और ज़्यादा गर्मी से बचाता है।</li>
</ul>
<p>शुरुआत में लिथियम बैटरी महंगी पड़ती है। जहां बिजली रोज़ जाती है, वहां लंबी लाइफ की वजह से यह फ़ायदे का सौदा है। जहां बिजली कभी-कभार जाती है, वहां ट्यूबलर बैटरी भी काम चला सकती है।</p>

<h2>कौन-सी वोल्टेज की बैटरी लें</h2>
<p>बैटरी की वोल्टेज आपके इन्वर्टर से मेल खानी चाहिए। इन्वर्टर के मैनुअल या उस पर लगे लेबल में बैटरी वोल्टेज लिखी होती है।</p>
<table>
<thead><tr><th>आपका इन्वर्टर</th><th>Litpax बैटरी</th><th>किसके लिए</th></tr></thead>
<tbody>
<tr><td>12V (एक बैटरी वाला)</td><td>12.8V LiFePO₄</td><td>छोटा घर: लाइट, पंखे और टीवी</td></tr>
<tr><td>24V (अभी दो बैटरी लगी हैं)</td><td>25.6V LiFePO₄ (100, 150, 200 या 300Ah)</td><td>बड़ा घर; एक बैटरी दो 12V लेड-एसिड बैटरियों की जगह लेती है</td></tr>
<tr><td>सोलर या हाइब्रिड इन्वर्टर</td><td>51.2V LiFePO₄ (100, 150, 200 या 300Ah)</td><td>घर का 3–5 kW सोलर सिस्टम, दुकान, क्लिनिक और ऑफ़िस</td></tr>
</tbody>
</table>
<p>शक हो तो अपने इन्वर्टर का मॉडल और लोड हमें भेजें, हम सही बैटरी और बैकअप बताएंगे।</p>

<h2>कितना बैकअप मिलेगा</h2>
<p>मोटा हिसाब: <strong>बैकअप (घंटे) ≈ बैटरी के Wh × 0.95 ÷ लोड (वॉट)</strong>। 0.95 का मतलब है कि बैटरी की लगभग 95% ऊर्जा काम में आती है।</p>
<p>400 वॉट के लगातार लोड पर (जैसे पंखे, लाइट और टीवी एक साथ):</p>
<ul>
<li>12.8V 100Ah (1.28 kWh): लगभग 3 घंटे</li>
<li>25.6V 100Ah (2.56 kWh): लगभग 6 घंटे</li>
<li>25.6V 150Ah (3.84 kWh): लगभग 9 घंटे</li>
<li>25.6V 200Ah (5.12 kWh): लगभग 12 घंटे</li>
<li>25.6V 300Ah (7.68 kWh): लगभग 18 घंटे</li>
</ul>
<p>51.2V सोलर बैटरी पर 1000 वॉट के लगातार लोड पर: 100Ah से लगभग 5 घंटे, 150Ah से लगभग 7 घंटे, 200Ah से लगभग 10 घंटे और 300Ah से लगभग 15 घंटे।</p>
<p>ये अंदाज़े हैं। असली बैकअप आपके इन्वर्टर और उपकरणों पर निर्भर करता है। अंग्रेज़ी में विस्तार से पढ़ें: <a href="/blog/lithium-inverter-battery-backup-time-and-size">बैकअप टाइम और सही साइज़ कैसे निकालें</a>।</p>

<h2>लगाने से पहले इन बातों का ध्यान रखें</h2>
<ul>
<li>इन्वर्टर में बैटरी टाइप "Lithium (LiFePO₄)" या "User Defined" चुनने का विकल्प होना चाहिए। Litpax के प्रोडक्ट पेज पर इंस्टॉलर के लिए सेटिंग टेबल दी गई है।</li>
<li>चार्ज वोल्टेज लिथियम के हिसाब से सेट हो। जैसे 25.6V बैटरी के लिए 28.4–29.2V।</li>
<li>लिथियम बैटरी को पुरानी लेड-एसिड बैटरी के साथ एक ही सिस्टम में न जोड़ें।</li>
<li>बैटरी को सीधा खड़ा रखें, सूखी जगह पर, जहां आसपास थोड़ी हवा रहे।</li>
</ul>

<h2>FAQ</h2>
<h3>क्या मेरे पुराने इन्वर्टर पर लिथियम बैटरी चलेगी?</h3>
<p>अक्सर हां, अगर इन्वर्टर में लिथियम या यूज़र-डिफ़ाइन्ड बैटरी सेटिंग है। अपना इन्वर्टर मॉडल भेजें, हम पुष्टि कर देंगे।</p>
<h3>लिथियम इन्वर्टर बैटरी कितने साल चलती है?</h3>
<p>Litpax बैटरी 80% डिस्चार्ज पर 3000 साइकिल के लिए रेटेड है। कितने साल चलेगी, यह इस पर निर्भर करता है कि आपके यहां बिजली कितनी बार जाती है।</p>
<h3>12.8V और 25.6V बैटरी में क्या फर्क है?</h3>
<p>12.8V बैटरी 12V इन्वर्टर के लिए है। 25.6V बैटरी 24V इन्वर्टर के लिए है और अकेली दो 12V लेड-एसिड बैटरियों की जगह लेती है।</p>

<p>सभी इन्वर्टर और सोलर बैटरियां <a href="/catalogue#cat-inv">Litpax कैटलॉग</a> में देखें, या सीधे <a href="/products/inverter-battery-12-8v">12.8V</a>, <a href="/products/inverter-battery-25-6v">25.6V</a> और <a href="/products/inverter-battery-51-2v">51.2V</a> बैटरी के पेज पर जाएं।</p>
"""))

pack = {"pack": "2026-w50", "created": "2026-12-05", "articles": [dict(a, body_html=a["body_html"].strip()) for a in A]}
json.dump(pack, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pack-2026-w50.json"), "w"), ensure_ascii=False, indent=1)
print(len(pack["articles"]), "articles")
