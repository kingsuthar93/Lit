"""Week 53 (2026) article pack. Litpax facts come only from the product pages, about/solutions/custom pages
and seed_products.json (December 2026).

Keywords taken in week/priority order from seed_keywords.json, skipping those already covered by an
earlier article (its keyword, its "also" list in articles/src, or the same topic as a starter post).
Skipped as covered: lithium vs lead acid (starter post + c01/c02/w01), 60v scooter price (w50, c02),
inverter backup calculation in English (starter post + c08), best scooty battery (c01), medical packs (c08),
camping power station (w51, c05, c07, w52), best inverter brand (w01, w52, c07), Sirsa/Hisar (w50, c03),
लिथियम बैटरी के फायदे (w50 Hindi, c02 Hindi).
"""
import json, os

A = []

# 1 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="इन्वर्टर बैटरी बैकअप कैसे निकालें", language="hi", category="हिंदी गाइड",
cover="/uploads/products/25-6v-24v-inverter-battery.webp",
slug="inverter-battery-backup-kaise-nikale",
title="इन्वर्टर बैटरी बैकअप कैसे निकालें: आसान फॉर्मूला और उदाहरण",
seo_title="इन्वर्टर बैटरी बैकअप कैसे निकालें: फॉर्मूला | Litpax",
seo_desc="इन्वर्टर बैटरी का बैकअप घंटों में कैसे निकालें: वोल्ट × Ah से वाट-घंटे, फिर लोड से भाग। 12.8V, 25.6V और 51.2V लिथियम बैटरी के उदाहरणों के साथ।",
excerpt="बैटरी का बैकअप निकालना आसान है: पहले बैटरी की ऊर्जा वाट-घंटे में निकालें, फिर उसे अपने लोड से भाग दें। यहाँ फॉर्मूला और घर के उदाहरण हैं।",
body_html="""
<p>इन्वर्टर बैटरी का बैकअप निकालने का आसान फॉर्मूला है: <strong>बैकअप (घंटे) = बैटरी वोल्ट × Ah × उपयोग योग्य हिस्सा ÷ आपका लोड (वाट)</strong>। उदाहरण के लिए, 25.6V 100Ah लिथियम बैटरी में 2,560 वाट-घंटे ऊर्जा है। इसका 95% इस्तेमाल करें तो 400 वाट के लोड पर लगभग 6 घंटे बैकअप मिलता है।</p>
<p>नीचे हम यही हिसाब कदम-दर-कदम समझाते हैं, घर के एक उदाहरण के साथ, और बताते हैं कि अपनी ज़रूरत के हिसाब से सही Ah कैसे चुनें।</p>

<h2>स्टेप 1: बैटरी की ऊर्जा निकालें</h2>
<p>बैटरी पर दो नंबर लिखे होते हैं: वोल्ट (V) और एम्पियर-घंटे (Ah)। दोनों का गुणा करने पर वाट-घंटे (Wh) मिलते हैं, यानी बैटरी में कुल कितनी ऊर्जा है।</p>
<ul>
<li>12.8V × 100Ah = 1,280 Wh (1.28 kWh)</li>
<li>25.6V × 150Ah = 3,840 Wh (3.84 kWh)</li>
<li>51.2V × 200Ah = 10,240 Wh (10.24 kWh)</li>
</ul>
<p>Ah की तुलना तभी करें जब वोल्ट एक जैसे हों। अलग-अलग वोल्ट की बैटरियों की तुलना हमेशा Wh या kWh में करें। इस पर और जानकारी के लिए पढ़ें <a href="/blog/ah-wh-kwh-battery-calculator-explained">Ah, Wh और kWh की आसान गाइड</a> (अंग्रेज़ी में)।</p>

<h2>स्टेप 2: उपयोग योग्य हिस्सा जोड़ें</h2>
<p>कोई भी बैटरी अपनी पूरी ऊर्जा सुरक्षित रूप से नहीं देती। Litpax LiFePO₄ इन्वर्टर बैटरियों के बैकअप अनुमान 95% उपयोग योग्य ऊर्जा पर आधारित हैं। इसलिए 25.6V 100Ah बैटरी के लिए: 2,560 × 0.95 = लगभग 2,430 Wh।</p>

<h2>स्टेप 3: अपना लोड जोड़ें</h2>
<p>हर उपकरण पर उसकी वाट क्षमता लिखी होती है। बिजली जाने पर जो उपकरण साथ चलेंगे, उनके वाट जोड़ें। एक उदाहरण (आपके उपकरणों के वाट अलग हो सकते हैं):</p>
<table>
<thead><tr><th>उपकरण</th><th>संख्या</th><th>वाट (उदाहरण)</th><th>कुल</th></tr></thead>
<tbody>
<tr><td>छत का पंखा</td><td>3</td><td>75</td><td>225 W</td></tr>
<tr><td>LED बल्ब</td><td>4</td><td>10</td><td>40 W</td></tr>
<tr><td>TV</td><td>1</td><td>60</td><td>60 W</td></tr>
<tr><td colspan="3"><strong>कुल लोड</strong></td><td><strong>325 W</strong></td></tr>
</tbody>
</table>

<h2>स्टेप 4: भाग दें</h2>
<p>अब उपयोग योग्य ऊर्जा को लोड से भाग दें:</p>
<ul>
<li><strong>12.8V 100Ah:</strong> 1,280 × 0.95 ÷ 325 = लगभग 3.7 घंटे</li>
<li><strong>25.6V 100Ah:</strong> 2,560 × 0.95 ÷ 325 = लगभग 7.5 घंटे</li>
<li><strong>25.6V 150Ah:</strong> 3,840 × 0.95 ÷ 325 = लगभग 11 घंटे</li>
</ul>
<p>इन्वर्टर खुद भी कुछ बिजली खर्च करता है, और पंखे की स्पीड या TV की चमक से लोड बदलता है। इसलिए असली बैकअप इन अनुमानों से थोड़ा कम हो सकता है।</p>

<h2>Litpax बैटरियों का अनुमानित बैकअप</h2>
<p>ये अनुमान Litpax के प्रोडक्ट पेजों से हैं, एक स्थिर लोड पर और 95% ऊर्जा इस्तेमाल करके:</p>
<table>
<thead><tr><th>बैटरी</th><th>ऊर्जा</th><th>अनुमानित बैकअप</th></tr></thead>
<tbody>
<tr><td><a href="/products/inverter-battery-12-8v">12.8V 100Ah</a></td><td>1.28 kWh</td><td>लगभग 3 घंटे, 400 W पर</td></tr>
<tr><td><a href="/products/inverter-battery-25-6v">25.6V 100Ah</a></td><td>2.56 kWh</td><td>लगभग 6 घंटे, 400 W पर</td></tr>
<tr><td>25.6V 150Ah</td><td>3.84 kWh</td><td>लगभग 9 घंटे, 400 W पर</td></tr>
<tr><td>25.6V 200Ah</td><td>5.12 kWh</td><td>लगभग 12 घंटे, 400 W पर</td></tr>
<tr><td>25.6V 300Ah</td><td>7.68 kWh</td><td>लगभग 18 घंटे, 400 W पर</td></tr>
<tr><td><a href="/products/inverter-battery-51-2v">51.2V 100Ah</a></td><td>5.12 kWh</td><td>लगभग 5 घंटे, 1000 W पर</td></tr>
<tr><td>51.2V 200Ah</td><td>10.24 kWh</td><td>लगभग 10 घंटे, 1000 W पर</td></tr>
</tbody>
</table>

<h2>उल्टा हिसाब: कितने Ah की बैटरी चाहिए?</h2>
<p>अगर आपको पता है कि कितने घंटे का बैकअप चाहिए, तो फॉर्मूला उल्टा कर दें: <strong>Ah = लोड (वाट) × घंटे ÷ (बैटरी वोल्ट × 0.95)</strong>।</p>
<p>ऊपर के 325 W लोड को 8 घंटे चलाना है और इन्वर्टर 24V का है: 325 × 8 = 2,600 Wh। 25.6 × 0.95 = 24.3। 2,600 ÷ 24.3 = लगभग 107Ah। यानी 100Ah थोड़ी कम पड़ेगी, 150Ah सही रहेगी। अगला बड़ा साइज़ चुनने से आगे लोड बढ़ने पर भी गुंजाइश रहती है।</p>
<p>ध्यान रखें कि बैटरी का वोल्ट आपके इन्वर्टर से मेल खाना चाहिए: 12V इन्वर्टर के लिए 12.8V बैटरी, 24V इन्वर्टर के लिए 25.6V बैटरी। घर के साइज़ के हिसाब से सुझाव के लिए देखें <a href="/blog/inverter-battery-size-1bhk-2bhk-3bhk">1 BHK, 2 BHK और 3 BHK के लिए इन्वर्टर बैटरी साइज़</a>।</p>

<h2>FAQ</h2>
<h3>क्या इन्वर्टर की kVA रेटिंग से बैकअप बढ़ता है?</h3>
<p>नहीं। इन्वर्टर की kVA रेटिंग बताती है कि वह एक साथ कितना लोड चला सकता है। बैकअप कितनी देर चलेगा, यह बैटरी की ऊर्जा और आपके लोड पर निर्भर करता है।</p>
<h3>पुरानी बैटरी का बैकअप कम क्यों हो जाता है?</h3>
<p>समय और चार्ज साइकल के साथ हर बैटरी की क्षमता धीरे-धीरे घटती है। जितनी कम क्षमता बचेगी, उतना कम बैकअप मिलेगा, भले ही लोड वही हो।</p>
<h3>क्या एक 25.6V बैटरी दो 12V बैटरियों की जगह ले सकती है?</h3>
<p>हाँ। 24V इन्वर्टर में आम तौर पर दो 12V लेड-एसिड बैटरियाँ लगती हैं। Litpax की एक 25.6V लिथियम बैटरी उनकी जगह लेती है। इन्वर्टर में बैटरी टाइप लिथियम / LFP पर सेट करें।</p>

<p>अपने इन्वर्टर के लिए सही बैटरी चुनने के लिए <a href="/catalogue#cat-inv">Litpax लिथियम इन्वर्टर और सोलर बैटरी रेंज</a> देखें।</p>
"""))

# 2 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="lithium solar battery maintenance", language="en", category="Guides",
cover="/uploads/products/51-2v-48v-inverter-battery.webp",
slug="lithium-solar-battery-maintenance-care",
title="Lithium solar battery maintenance: temperature, settings and simple checks",
seo_title="Lithium Solar Battery Maintenance: Care Guide | Litpax",
seo_desc="A lithium solar battery needs no water topping, but it still needs care: correct inverter settings, a cool dry place, tight terminals and simple checks.",
excerpt="A LiFePO₄ solar battery needs no water and no acid checks. It does need the right settings, a sensible place to live and a few quick checks. Here is the routine.",
body_html="""
<p>A lithium solar battery needs very little maintenance: no water topping, no acid checks and no equalising charge. What it does need is the correct battery settings on your inverter or solar charge controller, a cool, dry and ventilated place, clean and tight terminals, and a quick look at its readings now and then. Get those right and the battery largely looks after itself.</p>
<p>This guide uses the Litpax LiFePO₄ solar and inverter batteries (12.8V, 25.6V and 51.2V) as examples. If you have another battery, use the values on its own datasheet.</p>

<h2>What "maintenance-free" really means</h2>
<p>A lead-acid battery loses water as it charges, so it needs topping up and its terminals corrode. A LiFePO₄ battery is sealed and has a built-in BMS (battery management system) that protects the cells and keeps them balanced. That removes the chores, but it does not remove the need for correct charging. Most problems with lithium solar batteries come from wrong settings, heat or loose connections, not from the cells.</p>

<h2>1. Set the inverter or controller correctly</h2>
<p>This is the most important step, and it is done once at installation. Choose the lithium (LiFePO₄) or user-defined battery type, never a lead-acid profile. For the Litpax 51.2V solar battery the recommended values are:</p>
<table>
<thead><tr><th>Setting</th><th>Litpax 51.2V solar battery</th></tr></thead>
<tbody>
<tr><td>Battery type</td><td>Lithium (LiFePO₄) or user defined</td></tr>
<tr><td>Charge voltage (bulk/absorb)</td><td>56.0–58.4 V, 57.6 V typical</td></tr>
<tr><td>Float voltage</td><td>54.0–55.2 V (optional for LFP)</td></tr>
<tr><td>Low-voltage cut-off</td><td>40.0–44.0 V</td></tr>
<tr><td>Charging current limit</td><td>≤ 50 A (0.5C) for 100 Ah</td></tr>
<tr><td>Temperature protection</td><td>Enabled, 0–60 °C</td></tr>
</tbody>
</table>
<p>The 25.6V battery has its own values, such as a charge voltage of 28.4–29.2 V, listed on the <a href="/products/inverter-battery-25-6v">25.6V product page</a>. Turn off any "equalise" mode, which is meant for lead-acid. If your inverter talks to the battery over CAN or RS485, the BMS can share its limits directly. See <a href="/blog/hybrid-inverter-lithium-battery-compatibility">hybrid inverter and lithium battery compatibility</a>.</p>
<p>Re-check these settings after any inverter repair, reset or firmware update, because some inverters go back to a lead-acid default.</p>

<h2>2. Keep it cool, dry and ventilated</h2>
<p>Heat shortens the life of every battery. The 51.2V solar battery is rated to operate from 0 to 60 °C, but a battery that lives at the top of that range ages faster than one kept comfortable. In practice:</p>
<ul>
<li>Install it indoors or in a shaded enclosure, away from direct sun and roof heat.</li>
<li>Leave space around it for air to move. Do not box it in or stack things on it.</li>
<li>Keep it away from water, damp walls and dust.</li>
<li>Stand it the way the maker says. The 25.6V battery, for example, should be kept upright.</li>
</ul>
<p>On a rare cold morning below 0 °C, the BMS may hold off charging until the battery warms. That is protection working, not a fault.</p>

<h2>3. A simple check routine</h2>
<table>
<thead><tr><th>How often</th><th>What to check</th></tr></thead>
<tbody>
<tr><td>Every few days</td><td>The state of charge on the battery display, inverter screen or app. Does it reach full on sunny days?</td></tr>
<tr><td>Monthly</td><td>Dust on the case and vents; any warning or fault code on the inverter.</td></tr>
<tr><td>Every few months</td><td>With the system switched off, that terminals and cable lugs are tight, clean and not discoloured.</td></tr>
<tr><td>After a change</td><td>Inverter settings after a repair, reset, update or new solar panels.</td></tr>
</tbody>
</table>
<p>The Litpax 51.2V solar battery has a built-in LCD status display. Compatible Litpax packs also work with the Litpax Connect app, which shows charge, voltage, temperature and health over Bluetooth. To read voltage correctly, use the <a href="/blog/51-2v-lithium-battery-voltage-soc-chart">51.2V voltage and SOC chart</a>.</p>

<h2>4. Signs that need attention</h2>
<ul>
<li>The battery never reaches full charge, even after several sunny days.</li>
<li>Backup time drops suddenly rather than slowly over the years.</li>
<li>The case is hot to touch, swollen or smells unusual.</li>
<li>The inverter shows repeated battery or communication errors.</li>
</ul>
<p>Switch off the charging source and call your installer or the battery maker. Do not open the battery yourself. Our guide on <a href="/blog/how-to-check-lithium-battery-health">how to check a lithium battery's health</a> explains what you can safely check at home.</p>

<h2>5. If the system will be off for a while</h2>
<p>If you are shutting the system down, for example while a house is empty, store the battery partly charged rather than full or empty, and disconnect loads that could drain it slowly. For the 25.6V battery, Litpax specifies storage at 0–35 °C at about 50% charge for up to 6 months. More tips are in <a href="/blog/lithium-battery-storage-shelf-life">lithium battery storage and shelf life</a>.</p>

<h2>FAQ</h2>
<h3>Does a lithium solar battery need water or distilled water?</h3>
<p>No. LiFePO₄ batteries are sealed and have no liquid to top up. If someone offers to "top up" a lithium battery, it is not needed.</p>
<h3>Should I fully discharge my lithium battery once a month?</h3>
<p>No. A LiFePO₄ battery does not need regular deep discharges. Let the BMS and the correct low-voltage cut-off handle the bottom limit.</p>
<h3>Can I clean the battery with a wet cloth?</h3>
<p>Use a dry cloth on the case only, with the system switched off. Keep water and cleaning liquids away from the terminals and vents.</p>

<p>See the full specifications and installer settings on the <a href="/products/inverter-battery-51-2v">Litpax 51.2V LiFePO₄ solar battery</a> page.</p>
"""))

# 3 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="lithium battery recycling india", language="en", category="Guides",
cover="/uploads/products/cat-3w.webp",
slug="lithium-battery-recycling-india-end-of-life",
title="Lithium battery recycling in India: what happens at end of life",
seo_title="Lithium Battery Recycling in India: End of Life | Litpax",
seo_desc="What is inside a lithium battery, how to store and hand over an old pack safely, and how recyclers recover its metals, explained for Indian owners.",
excerpt="An old lithium battery should never go in the rubbish or to a scrap dealer who will break it open. Here is what is inside it, how to handle it safely and how it is recycled.",
body_html="""
<p>An old lithium battery should be handed to a recycler that is authorised to handle battery waste, not thrown in the rubbish or broken open for scrap. Recyclers discharge and dismantle the pack, then recover metals such as lithium, copper and aluminium (and nickel and cobalt from NMC cells) for reuse. Until it is collected, keep the battery cool, dry, undamaged and with its terminals covered.</p>
<p>This guide explains when a battery has reached end of life, how to store and hand it over safely, and what happens to it afterwards.</p>

<h2>When has a lithium battery reached end of life?</h2>
<p>A lithium battery rarely stops working all at once. Its capacity falls slowly with each charge cycle. Cycle life is usually rated to a point such as 80% of the original capacity. For example, Litpax electric scooter packs are rated at 800–1200 cycles to 80% capacity. After that the battery still works, but gives less range or backup.</p>
<p>So "end of life" is often your decision: the battery no longer does the job you need. Some packs retired from heavy use may still be useful for lighter work, but only a qualified technician with proper test equipment should decide that. Read <a href="/blog/lithium-battery-cycle-life-explained">lithium battery cycle life explained</a> for more.</p>

<h2>What is inside a lithium battery pack</h2>
<table>
<thead><tr><th>Part</th><th>Main materials</th><th>What recycling recovers</th></tr></thead>
<tbody>
<tr><td>Cathode (positive)</td><td>Lithium iron phosphate (LFP) or nickel manganese cobalt (NMC)</td><td>Lithium; nickel and cobalt from NMC</td></tr>
<tr><td>Anode (negative)</td><td>Graphite on copper foil</td><td>Copper, graphite</td></tr>
<tr><td>Cathode foil</td><td>Aluminium</td><td>Aluminium</td></tr>
<tr><td>Electrolyte</td><td>Lithium salt in organic solvent</td><td>Handled as hazardous material</td></tr>
<tr><td>Case, busbars, cables</td><td>Steel, aluminium, copper, plastic</td><td>Metals and plastics</td></tr>
<tr><td>BMS</td><td>Circuit board and components</td><td>Treated as electronic waste</td></tr>
</tbody>
</table>
<p>Litpax builds packs in both chemistries: LiFePO₄ for e-rickshaws, inverters and solar storage, and NMC lithium-ion for electric scooters and bikes. Neither contains lead or liquid acid, unlike a lead-acid battery. For the wider comparison, see <a href="/blog/environmental-impact-of-lithium-ion-vs-lead-acid-batteries">the environmental impact of lithium-ion vs lead-acid batteries</a>.</p>

<h2>How to store and hand over an old battery safely</h2>
<ul>
<li><strong>Do not open, cut or crush the pack.</strong> A damaged cell can short-circuit and catch fire.</li>
<li><strong>Cover the terminals</strong> with insulating tape or their caps so nothing metal can bridge them.</li>
<li><strong>Keep it cool and dry</strong>, away from sunlight, water, and anything that burns. Keep children away from it.</li>
<li><strong>Do not charge a swollen, leaking or burnt battery.</strong> Keep it apart from other batteries and tell the collector about the damage.</li>
<li><strong>Do not sell it to an informal scrap buyer</strong> who will break it open by hand. That is dangerous for the workers and the people nearby.</li>
<li><strong>Ask for written proof</strong> of handover from the recycler or collection point, especially for business and fleet batteries.</li>
</ul>
<p>Our guide to <a href="/blog/lithium-battery-safety-fire-swelling">lithium battery safety, fire risk and swelling</a> explains the warning signs in more detail.</p>

<h2>How a lithium battery is recycled</h2>
<p>The details vary from plant to plant, but the main steps are the same:</p>
<ol>
<li><strong>Collection and sorting.</strong> Batteries are checked, sorted by chemistry and damaged packs are separated.</li>
<li><strong>Discharge.</strong> Remaining energy is removed so the pack can be handled safely.</li>
<li><strong>Dismantling.</strong> The case, cables, busbars and BMS are removed and sent for metal or electronic recycling.</li>
<li><strong>Shredding.</strong> Cells are shredded in controlled conditions. The fine powder left, often called "black mass", holds the valuable cathode and anode materials.</li>
<li><strong>Metal recovery.</strong> Metals are extracted from the black mass, either chemically (hydrometallurgy) or by high-temperature smelting (pyrometallurgy), and refined so they can be used again.</li>
</ol>

<h2>What fleet owners and businesses should do</h2>
<p>If you run e-rickshaws, a solar site or many inverters, plan for end of life when you buy. Keep a list of battery serial numbers and install dates, store retired packs in one safe place, and arrange collection in batches through an authorised recycler. Ask your battery supplier how they can help with old packs. Litpax customers can contact our <a href="/contact">support team</a> for guidance on an old Litpax battery.</p>

<h2>FAQ</h2>
<h3>Can I throw a small lithium battery in household rubbish?</h3>
<p>No. Even small lithium batteries can start fires in rubbish trucks and dumps. Keep them aside with terminals covered and hand them to an e-waste or battery collection point.</p>
<h3>Is a LiFePO₄ battery easier to recycle than lead-acid?</h3>
<p>They are recycled in different ways. LiFePO₄ contains no lead or liquid acid, but it still needs proper handling by a recycler equipped for lithium batteries.</p>
<h3>Does a longer-life battery help the environment?</h3>
<p>Yes. A battery that lasts more cycles needs replacing less often, so fewer packs reach end of life over the years. That is one reason to compare cycle life, not only price.</p>

<p>Learn more about how Litpax designs, builds and supports its battery packs on the <a href="/about">About Litpax</a> page.</p>
"""))

# 4 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="telecom tower lithium battery", language="en", category="Buying guides",
cover="/uploads/products/cat-inv.webp",
slug="telecom-tower-lithium-battery-backup-sizing",
title="Lithium batteries for telecom towers: requirements and sizing",
seo_title="Telecom Tower Lithium Battery: Sizing Guide | Litpax",
seo_desc="How to choose a lithium battery for a telecom tower: system voltage, backup hours, temperature, space, monitoring and a worked sizing example.",
excerpt="A telecom site battery must match the DC power system, last through outages and survive a hot shelter. Here is what to specify and how to size it.",
body_html="""
<p>A lithium battery for a telecom tower must match the site's DC power system voltage, store enough energy for the backup hours you need, survive the temperature of the shelter or outdoor cabinet, fit the space available, and report its status to your monitoring system. LiFePO₄ (lithium iron phosphate) is usually the chemistry of choice for this job because of its long cycle life and strong thermal stability.</p>
<p>This guide lists what to put in your specification and shows a simple sizing example. Litpax builds LiFePO₄ packs in Sirsa, Haryana, and makes <a href="/products/custom">custom packs</a> for telecom and industrial backup.</p>

<h2>Why LiFePO₄ for telecom sites</h2>
<ul>
<li><strong>Long cycle life.</strong> Sites with frequent outages cycle the battery daily. LiFePO₄ is suited to regular deep cycling.</li>
<li><strong>Thermal stability.</strong> Shelters and cabinets get hot. LiFePO₄ is the more thermally stable of the common lithium chemistries.</li>
<li><strong>Lighter and smaller</strong> than lead-acid for the same usable energy, which helps on rooftops and small cabinets.</li>
<li><strong>A BMS with data.</strong> A smart BMS protects the cells and, with CAN or RS485 communication, can report charge and alarms remotely.</li>
</ul>

<h2>What to put in your specification</h2>
<table>
<thead><tr><th>Item</th><th>What to state</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>System voltage</td><td>Nominal voltage, rectifier charge (float) voltage and low-voltage disconnect</td><td>The pack's cell count must match the DC system and rectifier settings</td></tr>
<tr><td>Load</td><td>Average site load in watts, and peak current</td><td>Sets the energy needed and the BMS current rating</td></tr>
<tr><td>Backup time</td><td>Hours of backup required per outage</td><td>Sets the kWh you need</td></tr>
<tr><td>Duty</td><td>How often outages happen; whether the battery sits on float or cycles daily</td><td>Affects cell choice and expected life</td></tr>
<tr><td>Environment</td><td>Indoor shelter or outdoor cabinet, highest and lowest temperature, dust</td><td>Affects enclosure and charging limits</td></tr>
<tr><td>Space</td><td>Rack, cabinet or floor space; weight limit</td><td>Decides the pack shape and mounting</td></tr>
<tr><td>Monitoring</td><td>CAN, RS485 or dry-contact alarms needed</td><td>Lets the network team see the battery remotely</td></tr>
<tr><td>Charging sources</td><td>Grid rectifier, solar, generator</td><td>Charge current and voltage limits</td></tr>
</tbody>
</table>
<p>Do not assume the voltage. A LiFePO₄ cell is 3.2 V nominal, so a 16-cell pack is 51.2 V nominal. Check that your rectifier's float voltage and low-voltage disconnect fall inside the pack's safe range before you order.</p>

<h2>A worked sizing example</h2>
<p>Say a site draws an average of 1,200 W and needs 4 hours of backup:</p>
<ol>
<li>Energy needed: 1,200 W × 4 h = 4,800 Wh.</li>
<li>Allow for usable depth. At 95% usable energy: 4,800 ÷ 0.95 = about 5,050 Wh.</li>
<li>A 16-cell (51.2V) LiFePO₄ pack of 100 Ah stores 5,120 Wh. That only just covers it.</li>
<li>Add margin for ageing, hot days and load growth. A 150 Ah pack (7,680 Wh) is the safer choice.</li>
</ol>
<p>The same steps work for any site. If you are new to the units, our guide to <a href="/blog/ah-wh-kwh-battery-calculator-explained">Ah, Wh and kWh</a> explains them.</p>

<h2>Standard or custom pack?</h2>
<p>For sites that can take a cabinet-style battery, the <a href="/products/inverter-battery-51-2v">Litpax 51.2V LiFePO₄ battery</a> comes in 100, 150, 200 and 300 Ah, with a built-in BMS, an LCD status display and optional CAN / RS485 communication. Its charge voltage is 56.0–58.4 V.</p>
<p>Where the site needs a rack format, a different voltage, special connectors or a particular enclosure, Litpax builds custom packs in lithium-ion (NMC) or LiFePO₄, with smart BMS and CAN / RS485 communication on request. Final specifications, pricing and warranty are confirmed with your quotation. Our <a href="/solutions">solutions page</a> describes how we size telecom and industrial backup around load, space, charging and operating conditions.</p>

<h2>Questions to ask any supplier</h2>
<ul>
<li>What cell count and voltage range does the pack have, and does it suit our rectifier settings?</li>
<li>What continuous and peak current can the BMS handle?</li>
<li>What is the cycle life, and at what depth of discharge and temperature?</li>
<li>Which communication protocols does the BMS support?</li>
<li>What is the warranty, and who handles service at remote sites?</li>
</ul>

<h2>FAQ</h2>
<h3>Can a lithium battery replace lead-acid at an existing telecom site?</h3>
<p>Often yes, if the pack voltage range matches the rectifier and its charge settings can be adjusted for lithium. Share your rectifier model and settings before you order.</p>
<h3>Can a telecom lithium battery be charged by solar?</h3>
<p>Yes, through a charge controller or rectifier set within the battery's charge voltage and current limits.</p>
<h3>How do I know the battery's state of charge remotely?</h3>
<p>Choose a BMS with CAN or RS485 communication and connect it to your site controller or monitoring system.</p>

<p>Send your site load, backup hours and space details through the <a href="/products/custom">Litpax custom battery pack</a> page.</p>
"""))

# 5 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="second hand e rickshaw battery", language="en", category="Buying guides",
cover="/uploads/products/51-2v-e-rickshaw-battery.webp",
slug="second-hand-e-rickshaw-battery-what-to-check",
title="Buying a second-hand e-rickshaw battery: risks and what to check",
seo_title="Second Hand E-Rickshaw Battery: What to Check | Litpax",
seo_desc="A used e-rickshaw battery can look cheap but hide a short life. The risks, a step-by-step checklist and when a new lithium battery is the better buy.",
excerpt="A used e-rickshaw battery may cost less today, but you cannot see how many cycles it has done. Here are the risks and the checks to make before you pay.",
body_html="""
<p>A second-hand e-rickshaw battery can save money on the day, but it is a gamble: you cannot see how many charge cycles it has already done, how it was charged, or whether its cells are still balanced. If you do buy one, check the paperwork, the case, the voltage at rest, a full charge and a loaded test drive, and confirm whether any warranty is left. If the seller will not allow these checks, walk away.</p>
<p>Below are the main risks, a checklist you can use on the spot, and a simple way to judge whether a used battery is really cheaper than a new one.</p>

<h2>The main risks of a used battery</h2>
<ul>
<li><strong>Unknown remaining life.</strong> A new Litpax 51.2V e-rickshaw battery is rated at more than 4,000 cycles at 80% depth of discharge. A used battery has already spent part of its life, and you cannot see how much.</li>
<li><strong>Hidden damage.</strong> Water, heat, a crash or overloading can damage cells without visible marks.</li>
<li><strong>Unbalanced or weak cells.</strong> One weak cell limits the whole pack, so range drops and the BMS cuts out early.</li>
<li><strong>Tampering.</strong> A bypassed or replaced BMS removes the battery's protection and is a safety risk.</li>
<li><strong>Wrong match.</strong> The battery must match your vehicle's system voltage, controller and charger.</li>
<li><strong>No warranty or service.</strong> A warranty may not pass to a new owner. Ask the maker, not only the seller.</li>
</ul>

<h2>Checklist before you pay</h2>
<table>
<thead><tr><th>Check</th><th>What to look for</th></tr></thead>
<tbody>
<tr><td>Label and serial number</td><td>Readable brand, model, voltage, Ah and serial. Missing or scratched-off labels are a warning sign.</td></tr>
<tr><td>Invoice and warranty card</td><td>Purchase date and original buyer. Call the maker to confirm the serial and any warranty left.</td></tr>
<tr><td>Case</td><td>No swelling, cracks, burn marks, melted plastic, rust or signs it has been opened.</td></tr>
<tr><td>Terminals and cables</td><td>No heavy corrosion, loose lugs or heat discolouration.</td></tr>
<tr><td>Voltage at rest</td><td>Compare with a voltage chart for that system. Very low resting voltage is a warning sign.</td></tr>
<tr><td>Full charge</td><td>Charges fully with the correct lithium charger, without the case getting hot.</td></tr>
<tr><td>Loaded test drive</td><td>Steady pick-up with passengers or load, no sudden cut-outs, sensible range.</td></tr>
<tr><td>App or meter reading</td><td>If the pack supports it, check charge, voltage and health on its app.</td></tr>
</tbody>
</table>
<p>For the voltage check, use our <a href="/blog/e-rickshaw-battery-voltage-48v-51v-60v-64v">e-rickshaw battery voltage guide</a>. For the charge test, use the right charger: the Litpax 51.2V pack charges to 58.4 V and the 60V pack to 69.35 V. Compatible Litpax packs work with the Litpax Connect app, which shows charge, voltage and health over Bluetooth. More checks are in <a href="/blog/how-to-check-lithium-battery-health">how to check a lithium battery's health</a>.</p>

<h2>Is it really cheaper? Compare cost per remaining km</h2>
<p>A battery's real cost is what you pay divided by how many kilometres it will still give you. A used battery at half the price is not a bargain if it has a third of its life left. Ask yourself:</p>
<ol>
<li>How old is it, and roughly how many days a week was it run?</li>
<li>What range does it give now, compared with when it was new?</li>
<li>How much warranty is left, if any?</li>
<li>What will a breakdown cost you in lost working days?</li>
</ol>
<p>For a driver whose earnings depend on the vehicle running every day, a new battery with a full warranty is often the cheaper choice over its life. See <a href="/blog/e-rickshaw-lithium-battery-life">how long an e-rickshaw lithium battery lasts</a> and <a href="/blog/e-rickshaw-battery-warranty-what-is-covered">what an e-rickshaw battery warranty covers</a>.</p>

<h2>What about used lead-acid batteries?</h2>
<p>The same checks apply, but lead-acid batteries have a much shorter cycle life to begin with, so a used set may have very little left. If you are replacing old lead-acid batteries anyway, compare the cost of a new lithium battery with care. Our <a href="/blog/lead-acid-vs-lithium-battery-for-e-rickshaw">lead-acid vs lithium e-rickshaw battery guide</a> explains the difference.</p>

<h2>FAQ</h2>
<h3>Can I check a used battery's remaining cycles?</h3>
<p>Only if its BMS records them and you can read them through an app or a service tool. Otherwise, the range test and the charge test are your best guide.</p>
<h3>Is it safe to buy a battery that has been opened and repaired?</h3>
<p>Be very careful. Ask who repaired it and what was changed. A pack with a bypassed BMS or mixed cells is not safe to use.</p>
<h3>Does the warranty transfer to the new owner?</h3>
<p>It depends on the maker's policy. Call the manufacturer with the serial number and invoice before you buy.</p>

<p>Compare new 51.2V and 60V LiFePO₄ packs in the <a href="/products/3-wheeler">Litpax e-rickshaw battery range</a>.</p>
"""))

# 6 ─────────────────────────────────────────────────────────────────────────────
A.append(dict(
keyword="battery energy storage system for business", language="en", category="Buying guides",
cover="/uploads/products/cat-inv.webp",
slug="battery-energy-storage-for-shops-offices",
title="Battery energy storage for business: shops, clinics and offices",
seo_title="Battery Energy Storage for Business: Guide | Litpax",
seo_desc="How a battery energy storage system helps a shop, clinic or office: what it powers, how to size it in kWh, and how to pick the inverter and lithium battery.",
excerpt="A battery storage system keeps a business running through power cuts and stores solar for the evening. Here is how to size one for a shop, clinic or office.",
body_html="""
<p>A battery energy storage system (BESS) for a business is a lithium battery paired with an inverter, and often with solar panels. It keeps essential loads such as lights, computers, billing, CCTV, internet and fans running through power cuts, and stores solar energy for use after sunset. To size one, add up the watts of the loads you must keep running, multiply by the hours you need, and choose a battery with enough usable kWh and an inverter that can carry the peak load.</p>
<p>This guide walks through those steps using the Litpax 51.2V LiFePO₄ battery, which is built for solar and large backup systems in homes, shops and industry.</p>

<h2>What a business battery system does</h2>
<ul>
<li><strong>Backup during power cuts</strong>, switching over without the shop or clinic going dark.</li>
<li><strong>Storing solar</strong> generated during the day for evening opening hours.</li>
<li><strong>Running the generator less</strong>, because the battery can cover shorter cuts on its own.</li>
<li><strong>Protecting sensitive equipment</strong> such as computers and network devices from sudden shutdowns.</li>
</ul>

<h2>Step 1: List the loads that must keep running</h2>
<p>Not everything needs backup. Separate essential loads from heavy loads you can switch off during a cut. Check the wattage on each appliance's label. A typical essential list for a shop or small office includes lighting, fans, a billing computer and printer, the internet router, CCTV and a few phone chargers. Large air conditioners, heaters and motors need much more power and are usually left off the backup circuit unless the system is sized for them.</p>

<h2>Step 2: Work out the energy needed</h2>
<p>Energy (Wh) = total essential load (W) × backup hours. Then divide by 0.95, because Litpax backup estimates use 95% of the battery's stored energy.</p>
<p>Example: a shop has 1,500 W of essential load and wants 4 hours of backup. 1,500 × 4 = 6,000 Wh. 6,000 ÷ 0.95 = about 6,300 Wh. A 51.2V 150 Ah battery (7.68 kWh) covers this with some margin for load growth and ageing.</p>

<h2>Step 3: Pick the battery size</h2>
<table>
<thead><tr><th>Litpax 51.2V battery</th><th>Stored energy</th><th>Approx. backup at 1000 W</th><th>Suggested for</th></tr></thead>
<tbody>
<tr><td>100 Ah</td><td>5.12 kWh</td><td>≈ 5 h</td><td>Home solar or small shop</td></tr>
<tr><td>150 Ah</td><td>7.68 kWh</td><td>≈ 7 h</td><td>Longer, evening-to-morning backup</td></tr>
<tr><td>200 Ah</td><td>10.24 kWh</td><td>≈ 10 h</td><td>Shop, clinic or office</td></tr>
<tr><td>300 Ah</td><td>15.36 kWh</td><td>≈ 15 h</td><td>Large storage for business or industry</td></tr>
</tbody>
</table>
<p>Backup times are estimates at a constant 1000 W load using 95% of stored energy. Real backup depends on your inverter and appliances. Smaller sites with a 24V inverter can use the <a href="/products/inverter-battery-25-6v">25.6V LiFePO₄ battery</a> (2.56 to 7.68 kWh). For storage larger than these sizes, ask about <a href="/products/custom">custom packs</a>.</p>

<h2>Step 4: Match the inverter</h2>
<p>The battery decides how long you can run; the inverter decides how much you can run at once. Choose an inverter whose continuous rating covers your essential load and whose surge rating covers motor starting currents, such as a fridge or water pump. If you have or plan solar, a hybrid inverter manages panels, grid and battery together.</p>
<p>The Litpax 51.2V battery works with many popular hybrid and off-grid inverters, using the lithium / LFP setting, and offers optional CAN / RS485 communication with its BMS. Read <a href="/blog/hybrid-inverter-lithium-battery-compatibility">hybrid inverter and lithium battery compatibility</a> and <a href="/blog/lithium-battery-for-3kw-5kw-inverter">lithium batteries for 3 kW and 5 kW inverters</a> before you buy.</p>

<h2>Why LiFePO₄ suits business use</h2>
<ul>
<li>3000 cycles at 80% depth of discharge on the Litpax inverter and solar range, for daily use over many years.</li>
<li>No water topping or acid, so no maintenance visits for the battery itself.</li>
<li>Built-in BMS protection and an LCD status display on the 51.2V battery.</li>
<li>Charging in 1–5 hours, depending on the charger or inverter, so the battery is ready for the next cut sooner.</li>
</ul>

<h2>Plan the installation</h2>
<p>Put the battery and inverter in a cool, dry, ventilated place, away from customers and direct sun. Keep the essential loads on a separate backup circuit so heavy loads cannot drain the battery by mistake. Ask your installer to set the inverter's battery settings to the values on the battery datasheet. For computers and network equipment, see also <a href="/blog/lithium-battery-for-ups-computer">lithium batteries for UPS systems</a>.</p>

<h2>FAQ</h2>
<h3>Can a battery system run my shop's air conditioner?</h3>
<p>Only if both the inverter and the battery are sized for it. An air conditioner draws far more than lights and fans, so it shortens backup sharply. Many businesses keep it off the backup circuit.</p>
<h3>Do I need solar panels for a battery storage system?</h3>
<p>No. The battery can charge from the grid when power is available. Solar adds free daytime charging and lets you use stored solar in the evening.</p>
<h3>How do I know which size is right?</h3>
<p>Send us your essential load list, backup hours and inverter model. Our team will recommend the capacity.</p>

<p>See the sizes, specifications and installer settings on the <a href="/products/inverter-battery-51-2v">Litpax 51.2V LiFePO₄ battery</a> page.</p>
"""))

pack = {"pack": "2026-w53", "created": "2026-12-26", "articles": [dict(a, body_html=a["body_html"].strip()) for a in A]}
json.dump(pack, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pack-2026-w53.json"), "w"), ensure_ascii=False, indent=1)
print(len(pack["articles"]), "articles")
