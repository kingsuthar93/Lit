"""Week 52 (2026) article pack. Litpax facts come only from the product pages, about page and seed_products.json (December 2026).

Keywords taken in week/priority order from seed_keywords.json, skipping those already covered by an
earlier article (its keyword, its "also" list in articles/src, or the same topic as a starter post).
"""
import json, os

A = []

# 1 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="lifepo4 battery manufacturer india", language="en", category="Buying guides",
cover="/uploads/products/cat-inv.webp",
slug="what-makes-a-good-lifepo4-battery-pack",
title="LiFePO4 battery manufacturers in India: what makes a good pack",
seo_title="LiFePO4 Battery Manufacturer India: Pack Guide | Litpax",
seo_desc="What separates a good LiFePO4 battery pack from a poor one: cells, BMS, joints, case and testing, plus the questions to ask any Indian manufacturer.",
excerpt="Two LiFePO₄ packs can carry the same label and behave very differently. Here is what is inside a good pack, and what to ask an Indian manufacturer before you order.",
body_html="""
<p>A good LiFePO₄ battery manufacturer gets five things right: matched cells, a suitable BMS, sound electrical joints, a case that suits the job, and testing before dispatch. Two packs with the same volts and Ah on the label can behave very differently if one of these is weak, so ask about each of them before you compare quotes.</p>
<p>Litpax Technology designs, assembles and tests LiFePO₄ packs at its plant in Sirsa, Haryana, for e-rickshaws, inverters and solar storage. This guide explains what is inside a pack, so that you can judge any manufacturer, including us.</p>

<h2>Cell maker or pack maker?</h2>
<p>These are two different jobs. A cell maker produces the individual 3.2V LiFePO₄ cells. A pack maker selects cells, connects them, adds the BMS and case, and tests the finished battery. When you buy an inverter or e-rickshaw battery, you are buying the pack maker's work. It is fair to ask any supplier which of the two they do, and where the cells in your battery come from.</p>

<h2>1. Cells that match each other</h2>
<p>Cells are joined in series to reach the voltage you need, and the weakest cell limits the whole string. Good practice is to group cells with similar capacity, voltage and internal resistance. If they are mismatched, one cell fills or empties before the others and the BMS stops the battery early, even though energy is left in the rest.</p>
<table>
<thead><tr><th>Litpax LiFePO₄ battery</th><th>Cells in series</th><th>Used for</th></tr></thead>
<tbody>
<tr><td><a href="/products/inverter-battery-25-6v">25.6V inverter battery</a></td><td>8 (8S), prismatic</td><td>24V home and office inverters</td></tr>
<tr><td><a href="/products/inverter-battery-51-2v">51.2V solar battery</a></td><td>16 (16S)</td><td>Solar and hybrid inverters</td></tr>
<tr><td><a href="/products/electric-rikshaw-battery-51-2v">51.2V e-rickshaw battery</a></td><td>16 (16S)</td><td>Standard and long-range e-rickshaws</td></tr>
<tr><td><a href="/products/electric-rikshaw-battery-60v">60V e-rickshaw battery</a></td><td>19 (19S)</td><td>High-power e-rickshaws and loaders</td></tr>
</tbody>
</table>

<h2>2. A BMS sized for the load</h2>
<p>The battery management system watches the cells and disconnects the battery when something goes out of range. Ask what it protects against, whether it balances the cells, and how much continuous current it allows. An e-rickshaw climbing with passengers and an inverter running a few fans need very different current ratings.</p>
<p>Every Litpax pack has a smart BMS for protection, balancing and monitoring. To understand the job it does, read <a href="/blog/what-is-bms-in-lithium-battery">what a BMS is in a lithium battery</a>.</p>

<h2>3. Joints and wiring</h2>
<p>Current passes through every joint between the cells. A loose or poorly welded joint has higher resistance, so it heats up and wastes energy. You cannot see this from outside, so ask:</p>
<ul>
<li>How are the cells joined, and how are the joints checked?</li>
<li>Is the cable size suited to the maximum current?</li>
<li>How are the cells held in place, so that vibration does not strain the joints?</li>
</ul>

<h2>4. A case that suits the work</h2>
<p>A battery in a moving vehicle faces dust, water and vibration. A battery beside an inverter needs a stable case, good terminals and easy access. The Litpax 51.2V and 60V e-rickshaw batteries have an IP65 enclosure. The 51.2V solar battery comes in a cabinet with side handles and a built-in LCD status display.</p>

<h2>5. Testing before dispatch</h2>
<p>Ask which tests each finished pack goes through and whether you can see the result for your battery. Useful checks include measured capacity, cell voltage balance, and whether the BMS cuts off when it should. Testing in the same plant that builds the pack makes faults easier to trace and correct.</p>

<h2>Read the specification sheet carefully</h2>
<ul>
<li><strong>Energy in kWh</strong>, not only Ah. Volts × Ah ÷ 1,000 gives you kWh.</li>
<li><strong>Cycle life with its depth of discharge.</strong> For example, the Litpax 25.6V battery is rated at 3,000 cycles at 80% depth of discharge, and the 51.2V e-rickshaw battery at more than 4,000 cycles at 80%.</li>
<li><strong>Charge voltage and current limits</strong>, so that your charger or inverter can be set correctly.</li>
<li><strong>Warranty period</strong> and who handles a claim.</li>
</ul>
<p>For the business side, such as service, custom work and quality systems, use our <a href="/blog/how-to-choose-lithium-battery-manufacturer-india">checklist for choosing a lithium battery manufacturer</a>.</p>

<h2>FAQ</h2>
<h3>Does Litpax manufacture LiFePO₄ batteries in India?</h3>
<p>Yes. Pack design, assembly and testing are done in-house at the Litpax plant in Sirsa, Haryana, under an ISO 9001:2015 certified quality system.</p>
<h3>Is a higher Ah rating always a better battery?</h3>
<p>No. Ah tells you the capacity at that voltage, not the quality. Compare kWh, cycle life, current limits and warranty together.</p>
<h3>Can I get a LiFePO₄ pack in a special size or voltage?</h3>
<p>Yes. Litpax builds <a href="/products/custom">custom packs</a> to your voltage, capacity, dimensions and connector needs. Specifications are confirmed with the quotation.</p>

<p>Compare the 12.8V, 25.6V and 51.2V models in the <a href="/catalogue#cat-inv">Litpax LiFePO₄ inverter and solar battery range</a>.</p>
"""))

# 2 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="1000w portable inverter uses", language="en", category="Guides",
cover="/uploads/products/portable-inverter-1000w.webp",
slug="1000w-portable-inverter-uses-appliance-list",
title="What can a 1000W portable inverter run? A practical appliance list",
seo_title="1000W Portable Inverter Uses: Appliance List | Litpax",
seo_desc="See what a 1000W portable inverter can run, from fans, TV and laptops to a mini fridge, for how long on a 2 kWh battery, and which appliances to avoid.",
excerpt="Fans, lights, TV, laptop, router, mini fridge, air cooler: here is what a 1000W portable inverter can run, for how long, and what you should not plug into it.",
body_html="""
<p>A 1000W portable inverter can run lights, ceiling fans, a Wi-Fi router, phones, laptops, an LED TV, a mini fridge or an air cooler, and several of these together, as long as the total stays under 1,000 watts. It is not meant for heating appliances such as geysers, room heaters and most irons, or for most air conditioners.</p>
<p>How long it runs depends on the battery. The Litpax Portable Inverter 1000W has a 2 kWh lithium battery built in. Our runtime calculator takes about 85% of that as usable, which is about 1,700 watt-hours (Wh). The times below use that figure.</p>

<h2>Appliance list with running time</h2>
<p>Each row assumes that only this appliance is running. Wattages are typical, so check the label on yours.</p>
<table>
<thead><tr><th>Appliance</th><th>Typical power</th><th>Approximate time on its own</th></tr></thead>
<tbody>
<tr><td>4 LED bulbs</td><td>36 W</td><td>About 47 hours</td></tr>
<tr><td>32-inch LED TV</td><td>60 W</td><td>About 28 hours</td></tr>
<tr><td>Laptop</td><td>65 W</td><td>About 26 hours</td></tr>
<tr><td>1 ceiling fan</td><td>75 W</td><td>About 22 hours</td></tr>
<tr><td>Mini fridge</td><td>80 W</td><td>About 21 hours; varies as the compressor switches on and off</td></tr>
<tr><td>Air cooler</td><td>150 W</td><td>About 11 hours</td></tr>
</tbody>
</table>
<p>A Wi-Fi router (about 12 W) and a phone charger (about 10 W) use so little that they hardly change the result.</p>

<h2>Check any appliance in three steps</h2>
<ol>
<li><strong>Read the label.</strong> Look for watts (W). If it shows only volts and amps, multiply them for a rough figure.</li>
<li><strong>Add everything you will run together.</strong> The total must stay below 1,000 W.</li>
<li><strong>Divide 1,700 by that total.</strong> The answer is the approximate running time in hours.</li>
</ol>
<p>Example: a fan (75 W), four LED bulbs (36 W) and a phone charger (10 W) add up to 121 W. 1,700 ÷ 121 is about 14 hours.</p>

<h2>Useful combinations</h2>
<table>
<thead><tr><th>Place</th><th>Running together</th><th>Total</th><th>Approximate time</th></tr></thead>
<tbody>
<tr><td>Farm room</td><td>1 fan, 2 LED bulbs, 1 phone charger</td><td>103 W</td><td>About 16 hours</td></tr>
<tr><td>Street stall</td><td>1 fan, 4 LED bulbs, 1 phone charger</td><td>121 W</td><td>About 14 hours</td></tr>
<tr><td>Small event or presentation</td><td>Laptop, LED TV, 4 LED bulbs</td><td>161 W</td><td>About 10 hours</td></tr>
<tr><td>Study room in a power cut</td><td>Laptop, fan, 2 LED bulbs, router</td><td>170 W</td><td>About 10 hours</td></tr>
</tbody>
</table>

<h2>Appliances that need care</h2>
<p>Anything with a motor or compressor can draw more power for a moment when it starts than the label shows. This includes mixer grinders, water pumps, drills and fridges. An appliance that looks safe on paper may still stop the inverter at start-up. Send us the model before you rely on it.</p>

<h2>What not to plug in</h2>
<ul>
<li>Geysers, immersion rods and room heaters</li>
<li>Induction cooktops and most electric kettles</li>
<li>Most electric irons and hair dryers on high heat</li>
<li>Most air conditioners</li>
</ul>
<p>These usually need about 1,000 W or more. Even where a small model falls below the limit, it would drain the battery quickly. For bigger loads, a fixed inverter with a separate battery is the better choice. Our comparison of a <a href="/blog/portable-power-station-vs-home-inverter">portable power station and a home inverter</a> explains the difference.</p>

<h2>Tips for longer running time</h2>
<ul>
<li>Use LED bulbs, and switch off anything you do not need.</li>
<li>Switch off the AC or DC side when you are not using it. The unit has a separate switch for each.</li>
<li>Watch the battery indicator, which shows 100, 75, 50 and 25%.</li>
<li>Top it up from a wall socket, or connect a solar panel during the day.</li>
</ul>
<p>If you are still deciding on a size, read our <a href="/blog/portable-power-station-india-size-guide">portable power station size guide</a>.</p>

<h2>FAQ</h2>
<h3>Can a 1000W portable inverter run a TV and a fan together?</h3>
<p>Yes. A 32-inch LED TV and one ceiling fan need about 135 W together. With about 1,700 Wh usable, that is roughly 12 hours.</p>
<h3>Can it run an air conditioner?</h3>
<p>Most air conditioners need too much power for a 1000 W unit, especially at start-up. An air cooler, at about 150 W, is a better match.</p>
<h3>Can I charge phones directly from it?</h3>
<p>Yes. It has a USB port as well as a universal AC socket.</p>

<p>Add your own appliances in the runtime calculator on the <a href="/products/portable-inverter-1000w">Litpax Portable Inverter 1000W</a> page.</p>
"""))

# 3 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="lithium battery exporter india", language="en", category="Buying guides",
cover="/uploads/products/cat-emob.webp",
slug="importing-lithium-batteries-from-india-checklist",
title="Buying lithium batteries from India: what importers should ask a manufacturer",
seo_title="Lithium Battery Exporter India: Importer Guide | Litpax",
seo_desc="Importing lithium batteries from India? What to ask a manufacturer about specifications, UN 38.3 papers, samples, packing, shipping and support.",
excerpt="Lithium batteries need more planning than most imports. This checklist covers specifications, transport papers, samples, packing and support before you place an order in India.",
body_html="""
<p>When you buy from a lithium battery exporter in India, settle five things before you pay: the exact specification, the test and transport documents, a sample you have checked yourself, packing and shipping responsibility, and what happens if a battery fails in your country. Most problems with imported batteries start with one of these being left vague.</p>
<p>Litpax Technology builds lithium-ion and LiFePO₄ packs in Sirsa, Haryana, and accepts enquiries from importers, distributors and OEMs outside India. The checklist below works for any supplier.</p>

<h2>1. Fix the specification in writing</h2>
<p>"Lithium battery, 100Ah" is not enough for a quotation. Send these details:</p>
<ul>
<li>Application: e-rickshaw, scooter, inverter, solar storage, medical device or other equipment</li>
<li>Nominal voltage, capacity in Ah and energy in kWh</li>
<li>Continuous and peak current</li>
<li>Maximum size and weight, with connector and cable details</li>
<li>Charger or inverter model, and any communication needed, such as CAN or RS485</li>
<li>Operating temperature in your country</li>
<li>Quantity for the first order and later orders</li>
</ul>
<p>Our guide to writing a <a href="/blog/custom-lithium-battery-pack-specification-sheet">lithium battery pack specification sheet</a> covers these points in detail.</p>

<h2>2. Ask for documents early</h2>
<p>Lithium batteries are treated as dangerous goods in international transport, so paperwork matters as much as price. Requirements depend on the battery, the route and your country. Check the final list with your freight forwarder and customs broker before production starts.</p>
<table>
<thead><tr><th>Document</th><th>What it is for</th><th>What to check</th></tr></thead>
<tbody>
<tr><td>UN 38.3 test summary</td><td>Shows the battery type has passed the UN transport tests for lithium batteries</td><td>It covers the same model you are buying</td></tr>
<tr><td>Safety data sheet</td><td>Tells carriers and handlers about hazards and handling</td><td>The chemistry and energy rating match the battery</td></tr>
<tr><td>Product datasheet</td><td>Fixes the agreed specification</td><td>Voltage, capacity, current limits and charge voltage</td></tr>
<tr><td>Commercial invoice and packing list</td><td>Customs clearance</td><td>Description, quantity and weights agree with the shipment</td></tr>
<tr><td>Standards or certificates for your market</td><td>Permission to sell or install locally</td><td>Ask your local authority which ones apply</td></tr>
</tbody>
</table>
<p>Do not assume that a certificate for one model covers another. Ask for papers that name your exact pack, and ask before you order rather than when the goods are ready.</p>

<h2>3. Test a sample before a bulk order</h2>
<ol>
<li>Check size, weight, connector and label against the agreed datasheet.</li>
<li>Charge it fully with the charger you plan to supply.</li>
<li>Run it in the real vehicle, inverter or device, at the normal load.</li>
<li>Measure the capacity and compare it with the specification.</li>
<li>Record the results and make the approved sample your reference for the bulk order.</li>
</ol>

<h2>4. Agree packing and shipping responsibility</h2>
<p>Decide who books the freight, who arranges dangerous goods packing and labels, and where responsibility passes from seller to buyer. Put the trade term, such as FOB or CIF, and the named port in the order. Share your freight forwarder's contact early, because not every carrier accepts every lithium battery.</p>

<h2>5. Plan after-sales support</h2>
<ul>
<li>Is the warranty valid in your country, and how long is it?</li>
<li>What proof is needed for a claim: photos, BMS data, serial number?</li>
<li>Will faults be solved by parts, replacement or credit? Returning a lithium battery across borders can be difficult.</li>
<li>Who trains your technicians on charger and inverter settings?</li>
</ul>

<h2>What Litpax builds</h2>
<ul>
<li><a href="/products/3-wheeler">E-rickshaw and loader batteries</a> in 51.2V and 60V LiFePO₄</li>
<li><a href="/products/e-mobility">Electric scooter batteries</a> in 48V, 60V and 74V lithium-ion, with multiple Ah options</li>
<li><a href="/catalogue#cat-inv">Inverter and solar batteries</a> in 12.8V, 25.6V and 51.2V LiFePO₄</li>
<li><a href="/products/custom">Custom packs</a> to your voltage, capacity, size and connector</li>
</ul>
<p>Packs are designed, assembled and tested in-house under an ISO 9001:2015 certified quality system. You can read more <a href="/about">about the company</a>. Tell us your destination country at the start, so that we can discuss which test reports and shipping documents are available for the pack you need.</p>

<h2>FAQ</h2>
<h3>Can lithium batteries be shipped from India by sea?</h3>
<p>Yes, with the right classification, packing, labels and documents. Your freight forwarder will confirm the requirements for the battery and route.</p>
<h3>Can I order a sample first?</h3>
<p>Ask for one in your enquiry. Testing a sample in your own vehicle or system is the safest step before a bulk order.</p>
<h3>What should my first message include?</h3>
<p>Application, voltage, capacity, quantity, destination country and any standards your market requires.</p>

<p>Look through the models in the <a href="/catalogue">Litpax product catalogue</a>, then <a href="/contact">send us your requirement</a>.</p>
"""))

# 4 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="51.2v lithium battery for solar", language="en", category="Buying guides",
cover="/uploads/products/51-2v-48v-inverter-battery.webp",
slug="51-2v-lithium-battery-for-solar-sizing-settings",
title="51.2V lithium battery for solar: which size to choose and how to set it up",
seo_title="51.2V Lithium Battery for Solar: Size & Settings | Litpax",
seo_desc="Choose a 51.2V lithium battery for solar: 100 to 300 Ah sizes compared, backup hours at different loads, installer settings and a buying checklist.",
excerpt="A 51.2V LiFePO₄ battery suits larger home, shop and office solar systems. Compare the 100, 150, 200 and 300 Ah sizes and see the settings your installer needs.",
body_html="""
<p>A 51.2V lithium battery is the usual choice for solar systems of about 3 kW and above, because larger solar and hybrid inverters are commonly built for this battery voltage. For a 3–5 kW home system, start with the 100 Ah size (5.12 kWh). Choose 150 Ah for evening-to-morning backup, 200 Ah for a shop, clinic or office, and 300 Ah for large storage.</p>
<p>The Litpax 51.2V solar battery is a LiFePO₄ cabinet with side handles and a built-in LCD status display. Below are the sizes, the backup you can expect and the settings to give your installer.</p>

<h2>Why 51.2V for a larger solar system</h2>
<p>Power is volts × amps. At a higher battery voltage, the same power needs less current. A 2,000 W load draws about 39 A from a 51.2V battery, but about 78 A from a 25.6V battery. Lower current means less heat and less loss in the cables.</p>
<p>The voltage must still match your inverter. If yours is made for a 12V or 24V battery, choose the 12.8V or 25.6V model instead. You cannot use a 51.2V battery just because it stores more.</p>

<h2>Sizes and backup time</h2>
<p>These estimates use 95% of the stored energy at a constant load. Real backup will be lower if your inverter's own losses are high or your load goes up and down.</p>
<table>
<thead><tr><th>Size</th><th>Energy</th><th>At 400 W</th><th>At 1,000 W</th><th>At 2,000 W</th></tr></thead>
<tbody>
<tr><td>100 Ah</td><td>5.12 kWh</td><td>About 12 hours</td><td>About 5 hours</td><td>About 2.4 hours</td></tr>
<tr><td>150 Ah</td><td>7.68 kWh</td><td>About 18 hours</td><td>About 7 hours</td><td>About 3.6 hours</td></tr>
<tr><td>200 Ah</td><td>10.24 kWh</td><td>About 24 hours</td><td>About 10 hours</td><td>About 5 hours</td></tr>
<tr><td>300 Ah</td><td>15.36 kWh</td><td>About 36 hours</td><td>About 15 hours</td><td>About 7 hours</td></tr>
</tbody>
</table>

<h2>Choose the size in three steps</h2>
<ol>
<li><strong>Add up your use after sunset.</strong> Multiply the watts of each appliance by its hours, and total the watt-hours.</li>
<li><strong>Divide by 0.95</strong> to get the battery size in Wh, then add a margin for inverter losses and cloudy days.</li>
<li><strong>Check that your panels can refill it.</strong> A large battery on a small solar array may never get a full charge. The panels have to run your daytime loads and put back what you used at night.</li>
</ol>
<p>For worked examples by type of home, see <a href="/blog/lifepo4-battery-for-solar-home-system">how many kWh you need for a solar home system</a>.</p>

<h2>Settings for your installer</h2>
<p>These values are from the Litpax 51.2V product page. The current limits are for the 100 Ah size.</p>
<table>
<thead><tr><th>Setting</th><th>Recommended value</th></tr></thead>
<tbody>
<tr><td>Battery type</td><td>Lithium (LiFePO₄) or User Defined</td></tr>
<tr><td>Charge voltage (bulk/absorb)</td><td>56.0–58.4 V; 57.6 V is typical</td></tr>
<tr><td>Float voltage (optional)</td><td>54.0–55.2 V</td></tr>
<tr><td>Low-voltage cut-off</td><td>40.0–44.0 V</td></tr>
<tr><td>Charging current limit</td><td>Up to 50 A for 100 Ah</td></tr>
<tr><td>Discharging current limit</td><td>Up to 100 A for 100 Ah</td></tr>
</tbody>
</table>
<p>Battery capacity should be set to the real Ah of your battery. For larger sizes, ask us for the current limits before commissioning. Wiring and settings on a system of this size are a job for a qualified installer.</p>

<h2>Before you buy: a short checklist</h2>
<ul>
<li>Inverter make and model, and the battery voltage printed on its label</li>
<li>Whether it has a lithium or user-defined battery setting</li>
<li>Maximum charge current of the inverter</li>
<li>Your heaviest load, including any pump or motor</li>
<li>A dry, ventilated indoor place away from direct sun and heat</li>
<li>Whether you need CAN or RS485 communication, which is optional on this battery</li>
</ul>

<h2>FAQ</h2>
<h3>Which 51.2V battery size is right for a 5 kW solar system?</h3>
<p>The 100 Ah battery suits a 3–5 kW home system. If you want backup through the whole night, look at 150 Ah or 200 Ah. See our guide to a <a href="/blog/lithium-battery-for-5kw-solar-system">lithium battery for a 5 kW solar system</a>.</p>
<h3>How long does a 51.2V solar battery last?</h3>
<p>The Litpax 51.2V battery is rated at 3,000 cycles at 80% depth of discharge. One full cycle a day would be a little over eight years of cycles. Heat, settings and use affect the real life.</p>
<h3>Does it need maintenance?</h3>
<p>There is no water to top up and no acid. Keep the terminals tight and clean, and keep the cabinet dry.</p>

<p>See the sizes, full specifications and documents on the <a href="/products/inverter-battery-51-2v">Litpax 51.2V solar and inverter battery</a> page.</p>
"""))

# 5 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="hybrid inverter lithium battery compatibility", language="en", category="Guides",
cover="/uploads/products/51-2v-48v-inverter-battery.webp",
slug="hybrid-inverter-lithium-battery-compatibility",
title="Hybrid inverter and lithium battery compatibility: CAN, RS485 and settings",
seo_title="Hybrid Inverter & Lithium Battery Compatibility | Litpax",
seo_desc="Will a lithium battery work with your hybrid inverter? Check voltage, battery mode, charge settings, current limits and CAN or RS485 before buying.",
excerpt="A lithium battery works with a hybrid inverter when the voltage, charge settings and current limits match. CAN or RS485 communication helps, but it is not always essential.",
body_html="""
<p>A lithium battery is compatible with your hybrid inverter if four things match: the battery voltage, a lithium or user-defined battery setting, the charge voltage range, and the current limits. A CAN or RS485 data link between the two is useful, but many inverters can also run a lithium battery without it, using manual voltage settings.</p>
<p>Check them in this order. If the voltage does not match, the other points do not matter.</p>

<h2>Check 1: battery voltage</h2>
<p>Look at the battery input on the inverter's label or in its manual. Litpax LiFePO₄ batteries come in three voltages:</p>
<ul>
<li><a href="/products/inverter-battery-12-8v">12.8V</a> for 12V inverters and solar charge controllers</li>
<li><a href="/products/inverter-battery-25-6v">25.6V</a> for 24V inverters</li>
<li><a href="/products/inverter-battery-51-2v">51.2V</a> for larger solar and hybrid inverters built for a 16-cell LiFePO₄ battery</li>
</ul>
<p>Some hybrid inverters use a high-voltage battery of well over 100 V. These need a battery made for that inverter, so a 51.2V battery will not work with them.</p>

<h2>Check 2: battery type setting</h2>
<p>Open the battery menu. You need either a lithium (LiFePO₄ or LFP) option or a "User Defined" option where you can enter voltages yourself. If the inverter offers only lead-acid types with fixed values, speak to us or the inverter maker before you connect a lithium battery. Any equalisation function, which is meant for lead-acid batteries, should be off.</p>

<h2>Check 3: voltages and current limits</h2>
<p>These are the recommended values from the Litpax product pages, for the 100 Ah size:</p>
<table>
<thead><tr><th>Setting</th><th>25.6V battery</th><th>51.2V battery</th></tr></thead>
<tbody>
<tr><td>Charge voltage (bulk/absorb)</td><td>28.4–29.2 V</td><td>56.0–58.4 V</td></tr>
<tr><td>Float voltage (optional)</td><td>27.2–27.6 V</td><td>54.0–55.2 V</td></tr>
<tr><td>Low-voltage cut-off</td><td>20.8–22.6 V</td><td>40.0–44.0 V</td></tr>
<tr><td>Low-voltage recovery</td><td>22.4–23.2 V</td><td>45.0–45.6 V</td></tr>
<tr><td>Over-voltage cut-off</td><td>29.6–30.0 V</td><td>58.4–59.2 V</td></tr>
<tr><td>Charging current</td><td>Up to 40 A</td><td>Up to 50 A</td></tr>
<tr><td>Discharging current</td><td>Up to 100 A</td><td>Up to 100 A</td></tr>
</tbody>
</table>
<p>Check the discharge limit against your inverter's power. At 51.2 V, 100 A is about 5,100 W. At 25.6 V, it is about 2,560 W. If the inverter can ask for more than the battery can give, the BMS may switch the battery off under heavy load.</p>

<h2>Check 4: do you need CAN or RS485?</h2>
<p>CAN and RS485 are two types of data connection. Through them, the battery's BMS can tell the inverter its state of charge and its limits. Litpax offers CAN/RS485 as an option on the 25.6V and 51.2V batteries.</p>
<table>
<thead><tr><th></th><th>With communication</th><th>Without communication</th></tr></thead>
<tbody>
<tr><td>Charge level on the inverter</td><td>Reported by the BMS</td><td>Estimated from voltage, so less accurate</td></tr>
<tr><td>Charge and discharge limits</td><td>Can be sent by the BMS</td><td>Entered by hand</td></tr>
<tr><td>Set-up</td><td>Right cable and matching protocol needed</td><td>Correct voltage settings needed</td></tr>
<tr><td>BMS protection inside the battery</td><td>Works</td><td>Works</td></tr>
</tbody>
</table>
<p>The same type of port does not guarantee that the two devices understand each other. The protocol must also match, and the pin layout of the cable can differ between makers. Some inverters will not accept a lithium battery without communication. Confirm this with your exact inverter model before ordering.</p>

<h2>What to do if the battery is not detected</h2>
<ol>
<li>Check that the battery is switched on and its display is working.</li>
<li>Check that the cable is in the port meant for the BMS, not a similar one for monitoring.</li>
<li>Confirm the battery protocol selected in the inverter menu.</li>
<li>Ask the installer to check the cable's pin layout against both manuals.</li>
<li>If the inverter allows it, use the user-defined mode with the voltages above until the link is sorted out.</li>
</ol>
<p>Battery cables carry high current, so leave wiring changes to a qualified installer.</p>

<h2>Details to send before you buy</h2>
<ul>
<li>Inverter make, full model number and a photo of the label</li>
<li>Photo of the battery settings menu</li>
<li>Solar panel size in kW</li>
<li>The load you want to run and for how long</li>
</ul>
<p>The 51.2V product page also lists hybrid and off-grid inverters that the battery works with. To pick a capacity, read our guide to a <a href="/blog/51-2v-lithium-battery-for-solar-sizing-settings">51.2V lithium battery for solar</a>.</p>

<h2>FAQ</h2>
<h3>Can a lithium battery work with a hybrid inverter without CAN or RS485?</h3>
<p>Often, yes, if the inverter has a user-defined battery mode and the voltages are set correctly. Some models insist on communication, so check yours first.</p>
<h3>Is CAN better than RS485?</h3>
<p>Neither is better for every system. Use the one your inverter supports for its battery connection, with the correct protocol.</p>
<h3>Can I connect lithium and lead-acid batteries together?</h3>
<p>No. They charge and discharge at different voltages, so do not mix them in one battery bank.</p>

<p>See the inverter setup guide and the list of inverters on the <a href="/products/inverter-battery-51-2v">Litpax 51.2V solar and hybrid inverter battery</a> page.</p>
"""))

# 6 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="lithium battery for 1kva inverter", language="en", category="Buying guides",
cover="/uploads/products/12-8v-12v-inverter-battery.webp",
slug="lithium-battery-for-1kva-inverter",
title="Lithium battery for a 1 kVA inverter: capacity and backup time",
seo_title="Lithium Battery for 1 kVA Inverter: Size & Backup | Litpax",
seo_desc="Which lithium battery suits a 1 kVA inverter? Compare 12.8V and 25.6V LiFePO4 options, backup time at 200 to 800 W, and what to check before buying.",
excerpt="Most 1 kVA home inverters use a 12V battery, so a 12.8V LiFePO₄ battery is the usual match. Here is the backup time to expect and what to check first.",
body_html="""
<p>For a 1 kVA inverter with a 12V battery input, choose a 12.8V LiFePO₄ battery. The 100 Ah size stores 1.28 kWh, which gives about 3 hours at a 400 W load or about 6 hours at 200 W. If your 1 kVA inverter uses a 24V input (two batteries), choose a 25.6V battery instead, which starts at 2.56 kWh and gives about twice the backup.</p>
<p>So the first step is to check the inverter, not the battery. Look for "12V" or "24V" on the label, or count the lead-acid batteries: one usually means 12V, and two joined in series mean 24V.</p>

<h2>What a 1 kVA inverter can run</h2>
<p>kVA is not the same as watts. Many home inverters have a power factor of around 0.8, so a 1 kVA model supplies about 800 W. Check the watt rating in your manual. This is the maximum for everything switched on together.</p>
<p>A typical power-cut load is much lower:</p>
<ul>
<li>3 ceiling fans: about 225 W</li>
<li>6 LED bulbs: about 54 W</li>
<li>32-inch LED TV: about 60 W</li>
<li>Wi-Fi router: about 12 W</li>
</ul>
<p>That adds up to about 351 W, well within the limit of a 1 kVA inverter.</p>

<h2>Backup time by battery</h2>
<p>The estimates use 95% of the stored energy at a constant load. Inverters also lose some energy, so plan for a little less.</p>
<table>
<thead><tr><th>Load</th><th>12.8V 100 Ah (1.28 kWh)</th><th>25.6V 100 Ah (2.56 kWh)</th><th>25.6V 150 Ah (3.84 kWh)</th></tr></thead>
<tbody>
<tr><td>200 W</td><td>About 6 hours</td><td>About 12 hours</td><td>About 18 hours</td></tr>
<tr><td>350 W</td><td>About 3.5 hours</td><td>About 7 hours</td><td>About 10 hours</td></tr>
<tr><td>400 W</td><td>About 3 hours</td><td>About 6 hours</td><td>About 9 hours</td></tr>
<tr><td>800 W</td><td>About 1.5 hours</td><td>About 3 hours</td><td>About 4.5 hours</td></tr>
</tbody>
</table>
<p>The formula is simple: <strong>hours ≈ battery Wh × 0.95 ÷ load in watts</strong>. For more detail, see our guide to <a href="/blog/lithium-inverter-battery-backup-time-and-size">backup time and battery size</a>.</p>

<h2>Need more backup on a 12V inverter?</h2>
<p>You cannot connect a 25.6V battery to a 12V inverter to get longer backup. Your options are:</p>
<ol>
<li><strong>Reduce the load.</strong> LED bulbs and fewer fans make a clear difference. Halving the load doubles the backup.</li>
<li><strong>Ask for a higher capacity at 12.8V.</strong> The battery comes in multiple Ah options, and we will tell you what suits your inverter.</li>
<li><strong>Move to a 24V inverter.</strong> This makes sense if you also want to run more appliances.</li>
</ol>

<h2>What to check on the inverter</h2>
<ul>
<li><strong>Battery setting:</strong> look for a lithium, LiFePO₄ or adjustable mode. An older inverter may need a technician to check its charge voltage. Read <a href="/blog/lithium-battery-with-normal-inverter">using a lithium battery with a normal inverter</a>.</li>
<li><strong>Charging current:</strong> this decides how fast the battery refills. A 10 A charger needs about 10 hours for an empty 100 Ah battery, and a 20 A charger about 5 hours.</li>
<li><strong>Full-load current:</strong> an 800 W load draws more than 60 A from a 12.8V battery. If you plan to run close to the maximum, tell us so that we can confirm the battery suits it.</li>
<li><strong>Cables and terminals:</strong> they should be tight, clean and thick enough for that current.</li>
</ul>

<h2>Lithium compared with lead-acid on a 1 kVA inverter</h2>
<table>
<thead><tr><th></th><th>Litpax 12.8V 100 Ah lithium</th><th>Typical lead-acid</th></tr></thead>
<tbody>
<tr><td>Weight</td><td>12 kg</td><td>About 50 kg</td></tr>
<tr><td>Life cycles</td><td>3,000</td><td>300–400</td></tr>
<tr><td>Water top-up</td><td>None</td><td>Needed on flooded types</td></tr>
<tr><td>Charging time</td><td>1–5 hours, depending on the charger</td><td>Usually longer</td></tr>
</tbody>
</table>
<p>The lithium battery measures 40 × 16 × 25 cm, so check your trolley or shelf. It is much smaller and lighter than most tubular batteries.</p>

<h2>FAQ</h2>
<h3>How many batteries does a 1 kVA inverter need?</h3>
<p>One 12.8V lithium battery if it has a 12V input, or one 25.6V lithium battery if it has a 24V input. One 25.6V battery replaces two 12V lead-acid batteries.</p>
<h3>Can a 1 kVA inverter run a fridge on a lithium battery?</h3>
<p>Often a small one, but the compressor draws extra power when it starts. Check the fridge's rating and your inverter's surge limit, or send us both model numbers.</p>
<h3>Does a lithium battery increase the inverter's power?</h3>
<p>No. The inverter sets the maximum watts. The battery decides how long you can run the load.</p>

<p>Check the specifications and ask for a quote on the <a href="/products/inverter-battery-12-8v">Litpax 12.8V lithium inverter battery</a> page.</p>
"""))

pack = {"pack": "2026-w52", "created": "2026-12-19", "articles": [dict(a, body_html=a["body_html"].strip()) for a in A]}
json.dump(pack, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pack-2026-w52.json"), "w"), ensure_ascii=False, indent=1)
print(len(pack["articles"]), "articles")
