"""Blog posts seeded on install (written to lpx/seed_posts.json)."""
import json

posts = []

posts.append(dict(
    slug="difference-between-lithium-ion-and-lead-acid-battery",
    title="Lithium-ion vs lead-acid battery: what is the real difference?",
    category="Comparisons",
    cover="/uploads/products/12-8v-12v-inverter-battery.webp",
    excerpt="Life, weight, charging time, usable capacity and cost per year: a plain comparison of lithium and lead-acid batteries for inverters and electric vehicles.",
    seo_title="Lithium-ion vs Lead-Acid Battery: Key Differences | Litpax",
    seo_desc="Compare lithium and lead-acid batteries on life cycles, weight, charging time, usable capacity, maintenance and lifetime cost, for inverters and EVs.",
    body="""
<p>Most Indian homes and e-rickshaws still run on lead-acid batteries, but lithium is replacing them quickly. Both store energy, yet they behave very differently in daily use. Here is what actually changes when you switch.</p>

<h2>The short answer</h2>
<p>A lithium battery lasts several times longer, weighs about a quarter as much, charges faster, lets you use almost all of its capacity, and needs no maintenance. It costs more on day one, but usually less per year of use.</p>

<h2>Side by side</h2>
<table>
<thead><tr><th></th><th>Lithium (LiFePO₄)</th><th>Lead-acid</th></tr></thead>
<tbody>
<tr><td>Life</td><td>3000–4000+ cycles</td><td>Typically 300–500 cycles</td></tr>
<tr><td>Usable capacity</td><td>About 95%</td><td>About 50% if you want it to last</td></tr>
<tr><td>Weight (12V, 100 Ah class)</td><td>About 12 kg</td><td>About 50 kg</td></tr>
<tr><td>Charging time</td><td>1–5 hours, depending on charger</td><td>Often 8–10 hours or more</td></tr>
<tr><td>Maintenance</td><td>None</td><td>Water topping, terminal cleaning</td></tr>
<tr><td>Efficiency</td><td>High: little energy lost in charging</td><td>Lower: more energy lost as heat</td></tr>
</tbody>
</table>
<p>Lithium figures above are from Litpax <a href="/products/inverter-battery-12-8v">12.8V</a> and <a href="/products/electric-rikshaw-battery-51-2v">51.2V</a> LiFePO₄ batteries. Lead-acid figures are typical for flat-plate and tubular batteries in Indian use; check your battery's own datasheet.</p>

<h2>Why usable capacity matters</h2>
<p>A 100 Ah lead-acid battery should not be drained much below half if you want it to survive, so in practice you get roughly 50 Ah. A 100 Ah LiFePO₄ battery can deliver about 95 Ah day after day. That is why a lithium battery of the same Ah rating gives noticeably longer backup or range.</p>

<h2>Lithium-ion is a family, not one battery</h2>
<p>“Lithium-ion” covers several chemistries. The two you will meet most:</p>
<ul>
<li><strong>LiFePO₄ (lithium iron phosphate, LFP):</strong> very long life and very stable. Ideal for e-rickshaws, inverters and solar, where the battery works hard every day.</li>
<li><strong>NMC and similar lithium-ion:</strong> more energy in less space and weight. Used in electric scooters and bikes where every kilogram counts.</li>
</ul>
<p>Litpax uses LiFePO₄ for <a href="/products/3-wheeler">e-rickshaw</a> and <a href="/catalogue#cat-inv">inverter batteries</a>, and lithium-ion packs for <a href="/products/e-mobility">electric bikes</a>.</p>

<h2>What about cost?</h2>
<p>The fair way to compare is cost per year, not price on the bill. If a lithium battery lasts three to four times as long as lead-acid, one lithium battery replaces several lead-acid replacements, plus the water, the downtime and, in vehicles, the lost payload from carrying extra weight.</p>

<h2>When lead-acid still makes sense</h2>
<p>If a battery is used rarely, for example an inverter in an area with almost no power cuts, the lower upfront price of lead-acid can still win. For anything that charges and discharges daily, lithium usually comes out ahead.</p>

<h2>Switching from lead-acid to lithium</h2>
<ul>
<li>Match the system voltage: 12.8V, 25.6V or 51.2V lithium for inverters and solar; 51.2V or 60V for e-rickshaws.</li>
<li>Use a charger or inverter setting meant for lithium. A lead-acid charging profile is not suitable.</li>
<li>Tell us your inverter or vehicle model and we will confirm compatibility.</li>
</ul>
"""))

posts.append(dict(
    slug="51-2v-150ah-battery-for-electric-rickshaw",
    title="51.2V 150Ah lithium battery for e-rickshaws: specs, range and who it suits",
    category="Guides",
    cover="/uploads/products/51-2v-e-rickshaw-battery.webp",
    excerpt="What a 51.2V 150 Ah LiFePO₄ battery offers an e-rickshaw driver: energy, life, charging, fit and how to estimate your own range.",
    seo_title="51.2V 150Ah E-Rickshaw Lithium Battery: Specs & Range | Litpax",
    seo_desc="Litpax 51.2V 150Ah LiFePO₄ e-rickshaw battery explained: 7.68 kWh, 4000+ cycles, IP65, 36-month warranty, and how to estimate range for your route.",
    body="""
<p>The 51.2V battery is the lithium replacement for the standard 48V lead-acid set used in most Indian e-rickshaws. The 150 Ah version is the long-range option, built for drivers who run long shifts or carry heavy loads.</p>

<h2>Key specifications</h2>
<table>
<tbody>
<tr><td>Nominal voltage</td><td>51.2 V (16 LiFePO₄ cells in series)</td></tr>
<tr><td>Capacity and energy</td><td>150 Ah, 7.68 kWh (also available: 105 Ah, 5.37 kWh)</td></tr>
<tr><td>Cycle life</td><td>More than 4000 cycles at 80% depth of discharge</td></tr>
<tr><td>Charge voltage</td><td>58.4 V, with a lithium CC/CV charger</td></tr>
<tr><td>Protection</td><td>Smart BMS with cell balancing; IP65 sealed metal enclosure</td></tr>
<tr><td>Size (150 Ah)</td><td>39 × 38 × 28 cm</td></tr>
<tr><td>Warranty</td><td>36 months</td></tr>
</tbody>
</table>

<h2>Will it fit my e-rickshaw?</h2>
<p>It suits vehicles with a <strong>48 V controller</strong> and a motor of about <strong>1000–1500 W</strong>, which covers most passenger e-rickshaws. If your controller is 60 V or your motor is larger, look at the <a href="/products/electric-rikshaw-battery-60v">60V battery</a> instead. Not sure? Read <a href="/blog/51-2v-or-60v-which-e-rickshaw-battery">51.2V or 60V: which do I need?</a></p>

<h2>105 Ah or 150 Ah?</h2>
<ul>
<li><strong>105 Ah (5.37 kWh):</strong> regular city routes, one charge a day.</li>
<li><strong>150 Ah (7.68 kWh):</strong> long shifts, highway stretches, heavier loads, or fewer charging stops.</li>
</ul>

<h2>How to estimate your range</h2>
<p>Range depends on load, road, speed and driving style, so no single number is honest for every rickshaw. You can estimate it yourself:</p>
<p><strong>Range (km) ≈ usable energy (Wh) ÷ energy used per km (Wh/km)</strong></p>
<p>For example, if your vehicle uses about 60 Wh per km and you use 80% of a 7.68 kWh battery (about 6,140 Wh), you would get roughly 100 km. If it uses 80 Wh per km, expect about 75 km. Your current lead-acid range and the battery's kWh are a good starting point for working out your own Wh/km.</p>

<h2>Why drivers switch from lead-acid</h2>
<ul>
<li>Lasts three to four times longer, so fewer replacements.</li>
<li>Much lighter, which helps mileage and payload.</li>
<li>Faster, more efficient charging.</li>
<li>No water topping or acid spills.</li>
</ul>
<p>More detail is in our <a href="/blog/difference-between-lithium-ion-and-lead-acid-battery">lithium vs lead-acid comparison</a>.</p>

<h2>Charging tips for long life</h2>
<ul>
<li>Use a lithium charger set to 58.4 V. Do not use a lead-acid charger.</li>
<li>Charge between 0 °C and 45 °C, and avoid charging a battery that is hot from a long run in direct sun.</li>
<li>You do not need to wait for it to empty. Topping up is fine for LiFePO₄.</li>
</ul>
<p>See the full specification on the <a href="/products/electric-rikshaw-battery-51-2v">51.2V e-rickshaw battery page</a>, or send us your vehicle model for a quote.</p>
"""))

posts.append(dict(
    slug="51-2v-or-60v-which-e-rickshaw-battery",
    title="51.2V or 60V: which e-rickshaw battery do I need?",
    category="Guides",
    cover="/uploads/products/60v-e-rickshaw-battery.webp",
    excerpt="How to choose between a 51.2V and a 60V LiFePO₄ e-rickshaw battery, based on your controller voltage, motor power and daily load.",
    seo_title="51.2V vs 60V E-Rickshaw Battery: Which Do I Need? | Litpax",
    seo_desc="Choose between Litpax 51.2V and 60V LiFePO₄ e-rickshaw batteries by controller voltage, motor power and load. Simple checklist inside.",
    body="""
<p>Both Litpax e-rickshaw batteries use LiFePO₄ cells, a smart BMS and an IP65 enclosure, and both come in 105 Ah and 150 Ah. The right one depends on your vehicle, not on which is “better”.</p>

<h2>Step 1: check your controller voltage</h2>
<p>This is the deciding factor. The battery must match the controller. The voltage is usually printed on the controller label or in the vehicle manual.</p>
<ul>
<li><strong>48 V controller → 51.2V battery</strong></li>
<li><strong>60 V controller → 60V battery</strong></li>
</ul>

<h2>Step 2: confirm the motor power</h2>
<table>
<thead><tr><th></th><th>51.2V</th><th>60V</th></tr></thead>
<tbody>
<tr><td>Motor power</td><td>1000–1500 W</td><td>1200–2000 W</td></tr>
<tr><td>Controller</td><td>48 V compatible</td><td>60 V compatible</td></tr>
<tr><td>Energy (105 / 150 Ah)</td><td>5.37 / 7.68 kWh</td><td>about 6.3 / 9.0 kWh</td></tr>
<tr><td>Charge voltage</td><td>58.4 V</td><td>69.35 V</td></tr>
<tr><td>Best for</td><td>Passenger e-rickshaws on city routes</td><td>Higher-power e-rickshaws and e-loaders</td></tr>
</tbody>
</table>

<h2>Step 3: pick the capacity</h2>
<p>Choose <strong>105 Ah</strong> for regular daily routes and <strong>150 Ah</strong> for long shifts or heavy loads. More Ah means more range per charge.</p>

<h2>Common mistakes</h2>
<ul>
<li>Fitting a 60V battery to a 48 V controller to “get more speed”. This can damage the controller.</li>
<li>Keeping the old lead-acid charger. Each battery needs its own lithium charger.</li>
<li>Choosing only by price. A bigger pack that suits your route often costs less per kilometre.</li>
</ul>

<h2>Still unsure?</h2>
<p>Send us your vehicle model and motor power on WhatsApp and we will confirm the right pack. Compare both on the <a href="/products/3-wheeler">e-rickshaw battery range</a>, or go straight to the <a href="/products/electric-rikshaw-battery-51-2v">51.2V</a> or <a href="/products/electric-rikshaw-battery-60v">60V</a> page.</p>
"""))

posts.append(dict(
    slug="lithium-inverter-battery-backup-time-and-size",
    title="Lithium inverter battery: how to work out backup time and the right size",
    category="Guides",
    cover="/uploads/products/25-6v-24v-inverter-battery.webp",
    excerpt="A simple formula for inverter backup time, and how to choose between 12.8V, 25.6V and 51.2V lithium batteries for your home, shop or solar system.",
    seo_title="Inverter Battery Backup Time & Sizing Guide | Litpax",
    seo_desc="Work out inverter backup time with one formula, then choose a 12.8V, 25.6V or 51.2V LiFePO₄ battery for your home, shop or solar system.",
    body="""
<p>The two questions everyone asks about an inverter battery are “how long will it run?” and “which one do I need?”. Both are easier to answer with lithium than with lead-acid, because a lithium battery delivers almost all of its rated energy.</p>

<h2>Step 1: add up your load</h2>
<p>List what must run during a power cut and add the watts. A typical home load might be a few fans, LED lights, a Wi-Fi router and a TV. Check the label on each appliance; if you only know amps, watts ≈ volts × amps.</p>

<h2>Step 2: the backup formula</h2>
<p><strong>Backup (hours) ≈ battery energy (Wh) × usable share ÷ load (W)</strong></p>
<p>For a lithium LiFePO₄ battery, use about 95% as the usable share. Some energy is also lost in the inverter itself, so treat the result as an estimate.</p>
<p><strong>Example:</strong> a <a href="/products/inverter-battery-12-8v">12.8V 100 Ah</a> battery stores 1,280 Wh. At a 400 W load: 1,280 × 0.95 ÷ 400 ≈ 3 hours.</p>

<h2>Step 3: match your inverter's system voltage</h2>
<table>
<thead><tr><th>Inverter system</th><th>Lithium battery</th><th>Capacities</th><th>Energy</th></tr></thead>
<tbody>
<tr><td>12V (single battery)</td><td><a href="/products/inverter-battery-12-8v">12.8V</a></td><td>100 Ah</td><td>1.28 kWh</td></tr>
<tr><td>24V (two batteries)</td><td><a href="/products/inverter-battery-25-6v">25.6V</a></td><td>100–300 Ah</td><td>2.56–7.68 kWh</td></tr>
<tr><td>Solar / hybrid inverter</td><td><a href="/products/inverter-battery-51-2v">51.2V</a></td><td>100–300 Ah</td><td>5.12–15.36 kWh</td></tr>
</tbody>
</table>
<p>The battery voltage must match the inverter. A 24V inverter that used two 12V lead-acid batteries takes one 25.6V lithium battery.</p>

<h2>Quick sizing guide</h2>
<ul>
<li><strong>Small home or shop, short cuts:</strong> 12.8V 100 Ah.</li>
<li><strong>Larger home or longer power cuts:</strong> 25.6V, 150–200 Ah.</li>
<li><strong>Solar or hybrid systems, offices:</strong> 51.2V, sized to the night-time load you want to cover.</li>
</ul>

<h2>Check your inverter's charging setting</h2>
<p>Many modern inverters have a lithium or “Li-ion” battery setting. Older ones may be set only for lead-acid. Share your inverter model with us and we will confirm compatibility before you buy.</p>
<p>Lithium also needs no water topping and charges in hours rather than overnight. See the <a href="/catalogue#cat-inv">inverter and solar battery range</a>.</p>
"""))

posts.append(dict(
    slug="environmental-impact-of-lithium-ion-vs-lead-acid-batteries",
    title="Environmental impact of lithium-ion vs lead-acid batteries",
    category="Sustainability",
    cover="/uploads/products/cat-inv.webp",
    excerpt="Lead, mining, recycling and lifespan: an honest look at how lithium and lead-acid batteries compare for the environment, and what India's battery rules require.",
    seo_title="Lithium-ion vs Lead-Acid: Environmental Impact | Litpax",
    seo_desc="How lithium and lead-acid batteries compare on toxic materials, mining, recycling and lifespan, plus what India's Battery Waste Management Rules mean for you.",
    body="""
<p>No battery is impact-free. Both lithium and lead-acid batteries need mining, manufacturing and, at the end, recycling. The useful question is which one does less harm over the years it serves you.</p>

<h2>Lead-acid: recyclable, but lead is toxic</h2>
<p>Lead-acid batteries contain lead and sulphuric acid. Lead is a well-known poison that harms the nervous system, especially in children. Lead-acid batteries are highly recyclable, but when they are broken open and smelted informally, without proper controls, lead dust and acid can contaminate soil, water and the people doing the work.</p>

<h2>Lithium: mining matters, but no lead</h2>
<p>Lithium batteries do not contain lead. Their main impacts come from mining and refining raw materials such as lithium, and in some chemistries nickel and cobalt. <strong>LiFePO₄ (lithium iron phosphate)</strong> batteries, used in Litpax e-rickshaw and inverter batteries, contain no cobalt or nickel. They use iron and phosphate, which are abundant and less toxic.</p>

<h2>Lifespan is the biggest factor</h2>
<p>A battery that lasts longer means fewer batteries made, transported and thrown away. A LiFePO₄ battery rated for 3000–4000+ cycles can replace several lead-acid batteries over the same period. Lithium also wastes less energy during charging, so less electricity is needed for the same work.</p>

<h2>Weight and efficiency in vehicles</h2>
<p>In an e-rickshaw, a lighter battery means the motor moves less dead weight on every trip. That improves mileage per charge and reduces the electricity used per kilometre.</p>

<h2>India's Battery Waste Management Rules</h2>
<p>India's Battery Waste Management Rules, 2022 apply extended producer responsibility (EPR) to batteries: producers are responsible for collecting and recycling the batteries they sell, and old batteries should go to registered recyclers rather than the informal market.</p>

<h2>What you can do</h2>
<ul>
<li>Choose a battery sized and specified for your use, so it lasts its full life.</li>
<li>Follow the charging guidance. Correct charging is the easiest way to extend life.</li>
<li>When a battery reaches the end of its life, return it to the seller or a registered recycler. Do not open it or sell it for scrap informally.</li>
</ul>
<p>Read more in our <a href="/blog/difference-between-lithium-ion-and-lead-acid-battery">lithium vs lead-acid comparison</a>, or ask us about end-of-life returns for Litpax batteries.</p>
"""))

for p in posts:
    p["body"] = p["body"].strip()
    assert len(p["seo_title"]) <= 65, (p["slug"], len(p["seo_title"]))
    assert len(p["seo_desc"]) <= 160, (p["slug"], len(p["seo_desc"]))
json.dump(posts, open("/home/claude/litpax/backend/public_html/lpx/seed_posts.json", "w"), ensure_ascii=False, indent=1)
print(len(posts), "posts written")
