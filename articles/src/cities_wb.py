"""West Bengal dealership city pages (batch 1). Facts: geography and well-known city roles only; no invented statistics."""
import json

def T(head, rows):
    h = '<table><thead><tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr></thead><tbody>'
    for r in rows: h += '<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>'
    return h + '</tbody></table>'

ER = '51.2V or 60V LiFePO₄ e-rickshaw battery, 105Ah or 150Ah'
SC = '48V, 60V or 74V scooter battery'

C = []

def city(slug, name, tier, lead, opp, buyers, demand, why, nearby, faq, title=None, desc=None, banner='/uploads/dealer/bengal-hero.jpg'):
    body = f'<h2>The EV battery opportunity in {name}</h2>' + opp
    body += f'<h2>Who buys EV batteries in {name}</h2><ul>' + ''.join(f'<li>{b}</li>' for b in buyers) + '</ul>'
    body += f'<h2>Demand a {name} dealer can serve</h2>' + T(['Customer', 'What they need', 'Litpax battery'], demand)
    body += f'<h2>Why toto owners in {name} are switching to lithium</h2>' + why
    body += T(['', 'Lead-acid set (4 × 12V)', 'Litpax LiFePO₄'], [
        ['Weight', 'very heavy', 'much lighter'], ['Charging', 'slow, often 8–10 hours', 'faster, often 5–7 hours'],
        ['Maintenance', 'water top-ups, terminal cleaning', 'none'], ['Rated life', 'a few hundred deep cycles', '4,000+ cycles at 80% DOD'],
        ['Water and dust', 'open terminals', 'IP65 case'],
    ])
    C.append({
        'slug': slug, 'city': name, 'state': 'West Bengal', 'state_slug': 'west-bengal', 'tier': tier,
        'seo_title': title or f'Lithium Battery Dealership in {name} | Litpax',
        'seo_desc': desc, 'h1': '', 'lead': lead, 'local_html': body, 'nearby': nearby, 'faq': faq,
        'banner': banner, 'publish_at': '2026-12-29 09:00:00',
    })

city('kolkata', 'Kolkata', '1',
 'Start a Litpax EV lithium battery dealership in Kolkata. Sell toto (e-rickshaw) and electric scooter batteries with an exclusive territory, low starting investment and high dealer margins.',
 '<p>Kolkata is one of India\'s biggest markets for battery e-rickshaws. On the streets of the city and its suburbs they are simply called <strong>toto</strong>, and they carry passengers on short routes from metro stations, bus stops and markets every day. West Bengal is also known as a hub for e-three-wheelers, so a Kolkata dealer sells into a large and active base of vehicles.</p>'
 '<p>Most of these vehicles were built around lead-acid battery sets. As those sets wear out, owners are moving to <strong>lithium</strong>, which is lighter, charges faster and needs no water. Add the city\'s growing number of electric scooters used for commuting and delivery work, and a Kolkata dealer has steady demand on two fronts: replacement batteries and upgrades.</p>'
 '<p>A Litpax dealership gives you the products, the training and the factory support to serve that demand, with your territory reserved for you.</p>',
 ['<strong>Toto drivers</strong> replacing worn lead-acid sets or upgrading to lithium for longer daily routes.',
  '<strong>Fleet owners</strong> running several e-rickshaws who want fewer breakdowns and fewer battery replacements.',
  '<strong>E-rickshaw assemblers and dealers</strong> who need a reliable battery supplier for new vehicles.',
  '<strong>Electric scooter riders</strong> commuting across the city or doing delivery work.',
  '<strong>Mechanics and charging-point operators</strong> who are asked for batteries every day.'],
 [['Toto driver, single vehicle', 'a lighter battery that lasts the full day', ER],
  ['E-rickshaw fleet owner', 'several batteries, fewer replacements', ER + ', bulk orders'],
  ['Loader or heavy-route rickshaw', 'more power on loads and bridges', '60V LiFePO₄ (with a 60V controller)'],
  ['Scooter commuter or delivery rider', 'more km per charge', SC],
  ['Anyone switching from lead-acid', 'a matched lithium charger', 'Litpax lithium charger']],
 '<p>For a toto driver, every hour spent charging or waiting for a battery replacement is lost income. A LiFePO₄ battery recharges faster than a lead-acid set and is designed for thousands of cycles, so the vehicle spends more time on the road. The lighter weight also helps on Kolkata\'s busy, stop-start roads. The main hurdle is the higher price at the start, which is where a trusted local dealer, who explains the long-term saving and handles warranty, makes the sale.</p>',
 ['Howrah', 'Salt Lake (Bidhannagar)', 'New Town', 'Dum Dum', 'Barasat', 'Barrackpore', 'Behala', 'Garia', 'Sonarpur', 'Baruipur', 'Madhyamgram', 'Rajarhat'],
 [['Can I get a lithium battery dealership in Kolkata?', 'Yes. Litpax is appointing EV battery dealers in Kolkata with an exclusive territory. Apply with the form on this page.'],
  ['Which toto battery should a Kolkata dealer stock?', 'Mostly 51.2V LiFePO₄ e-rickshaw batteries in 105Ah and 150Ah, plus 60V packs for vehicles with a 60V controller.'],
  ['Do Kolkata buyers prefer lithium or lead-acid?', 'Lead-acid is still common, but many toto owners are switching to lithium for faster charging, lighter weight and longer life.']],
 desc='Become an EV lithium battery dealer in Kolkata: exclusive territory, low investment, high margins. Toto (e-rickshaw) and scooter batteries. Apply today.',
 title='Lithium Battery Dealership in Kolkata | Toto Battery – Litpax')

city('howrah', 'Howrah', '2',
 'Open a Litpax EV lithium battery dealership in Howrah. Supply toto and electric scooter batteries across Howrah district with an exclusive territory and high dealer margins.',
 '<p>Howrah sits across the Hooghly river from Kolkata and is home to one of India\'s busiest railway stations. Every day, large numbers of people travel between the station, the ghats, markets and residential areas, and battery e-rickshaws, the familiar <strong>toto</strong>, carry many of those last-mile trips.</p>'
 '<p>Howrah district is also an industrial and trading area, with small factories, wholesale markets and workshops. That mix creates demand from passenger toto drivers, goods carriers and business owners who run e-loaders, as well as electric scooter riders who commute into Kolkata.</p>'
 '<p>A Litpax dealer in Howrah can serve the city and the towns along the river and the highways, with batteries, chargers and fitting under one roof.</p>',
 ['<strong>Toto drivers</strong> around the station, ghats and markets.',
  '<strong>E-loader operators</strong> moving goods for shops and small factories.',
  '<strong>Fleet owners</strong> renting out e-rickshaws to drivers.',
  '<strong>Scooter commuters</strong> crossing into Kolkata every day.',
  '<strong>Workshops and mechanics</strong> who repair e-rickshaws.'],
 [['Passenger toto', 'full-day range and quick charging', ER],
  ['E-loader for goods', 'pulling power with heavy loads', '60V LiFePO₄ (60V controller)'],
  ['Fleet owner', 'reliable batteries in bulk', ER],
  ['Scooter rider', 'more km per charge', SC]],
 '<p>Goods carriers and passenger totos in Howrah work long hours. A lithium battery that charges faster and does not need water top-ups means less downtime. Because LiFePO₄ is rated for thousands of cycles, owners replace batteries far less often than with lead-acid sets, which matters to anyone running several vehicles.</p>',
 ['Bally', 'Liluah', 'Shibpur', 'Santragachi', 'Domjur', 'Uluberia', 'Bagnan', 'Amta', 'Andul', 'Sankrail'],
 [['Is there a Litpax dealership opening in Howrah?', 'Yes. Litpax is appointing EV battery dealers in Howrah with an exclusive territory. Apply on this page to check availability.'],
  ['Can a Howrah dealer sell e-loader batteries?', 'Yes. 60V LiFePO₄ packs suit e-loaders with a 60V controller, and 51.2V packs suit most other e-rickshaws.'],
  ['Can I serve customers across Howrah district?', 'Your exclusive territory is agreed when you sign up, so tell us which areas you want to cover.']],
 desc='Start an EV lithium battery dealership in Howrah: exclusive territory, low investment, high margins. Toto, e-loader and scooter batteries. Apply now.')

city('siliguri', 'Siliguri', '2',
 'Start a Litpax EV lithium battery dealership in Siliguri, the gateway to North Bengal, Sikkim and the Northeast. Toto and scooter batteries with an exclusive territory.',
 '<p>Siliguri is North Bengal\'s biggest trading city and the gateway to Darjeeling, Sikkim and the Northeast. It sits close to the borders with Nepal and Bhutan, and goods and people move through it every day. That makes it a natural base for a distributor-style dealer who supplies not only the city but the towns around it.</p>'
 '<p>Battery e-rickshaws (toto) are a common sight on Siliguri\'s roads, carrying passengers between markets, bus stands and the railway station. Electric scooters are popular for city commuting. Both groups need batteries, chargers and local service.</p>'
 '<p>A Litpax dealer in Siliguri can build a strong regional business: retail sales in the city and supply to smaller shops and fleet owners across the surrounding districts.</p>',
 ['<strong>Toto drivers</strong> in Siliguri and nearby towns.',
  '<strong>Retailers in smaller towns</strong> who buy from a regional dealer.',
  '<strong>E-rickshaw fleet owners</strong> serving bus stands and the railway station.',
  '<strong>Scooter riders</strong> commuting in the city.',
  '<strong>Traders</strong> serving customers towards Nepal and the hills.'],
 [['City toto driver', 'full-day range, quick charging', ER],
  ['Small-town battery shop', 'regular stock from a nearby dealer', 'mixed e-rickshaw and scooter batteries'],
  ['Fleet owner', 'reliable batteries in bulk', ER],
  ['Scooter commuter', 'more km per charge', SC]],
 '<p>In and around Siliguri, a battery has to cope with heat in summer, heavy rain in the monsoon and dusty roads. Litpax e-rickshaw batteries come in IP65 cases that resist dust and water splashes, and LiFePO₄ handles daily deep cycling far better than lead-acid. That durability is a strong selling point for drivers who cannot afford breakdowns.</p>',
 ['Jalpaiguri', 'Matigara', 'Bagdogra', 'Naxalbari', 'Phansidewa', 'Islampur', 'Kurseong', 'Mirik', 'Dhupguri', 'Mal Bazar'],
 [['Can I get an EV battery dealership in Siliguri?', 'Yes. Litpax is appointing a dealer in Siliguri with an exclusive territory. Apply on this page.'],
  ['Can a Siliguri dealer supply nearby towns?', 'Yes. Many Siliguri dealers supply shops in surrounding towns; your territory is agreed when you sign up.'],
  ['Does Litpax also export to Nepal?', 'Yes, Litpax handles export enquiries for Nepal separately. See the exports page or ask our team.']],
 desc='EV lithium battery dealership in Siliguri: exclusive territory, low investment, high margins. Supply toto and scooter batteries across North Bengal.')

city('durgapur', 'Durgapur', '2',
 'Open a Litpax EV lithium battery dealership in Durgapur. Sell toto and electric scooter batteries across the industrial belt with an exclusive territory and high margins.',
 '<p>Durgapur is one of West Bengal\'s main industrial cities, known for its steel plant and planned townships in Paschim Bardhaman district. Workers, students and traders move between the townships, the market areas and the railway station every day, and battery e-rickshaws (toto) carry many of those trips.</p>'
 '<p>The city\'s planned layout and long roads between sectors also suit electric scooters for daily commuting. Together, totos and scooters create steady demand for batteries, chargers and fitting.</p>'
 '<p>A Litpax dealer in Durgapur can cover the city and the wider industrial belt along the Grand Trunk Road.</p>',
 ['<strong>Toto drivers</strong> serving townships, markets and the station.',
  '<strong>Fleet owners</strong> with several e-rickshaws.',
  '<strong>Scooter commuters</strong>, including shift workers and students.',
  '<strong>Workshops</strong> repairing e-rickshaws and scooters.'],
 [['Township toto', 'full-day range', ER],
  ['Fleet owner', 'fewer replacements, bulk supply', ER],
  ['Shift worker on a scooter', 'reliable daily range', SC],
  ['Lead-acid owner upgrading', 'battery plus matched charger', 'Litpax lithium battery and charger']],
 '<p>Long routes between Durgapur\'s sectors mean e-rickshaws run many kilometres a day. A lithium battery keeps its voltage steady through the day, so the vehicle does not slow down as the battery empties, and it recharges faster for the next shift. Over its life, a LiFePO₄ battery usually costs less per year than repeated lead-acid replacements.</p>',
 ['Asansol', 'Raniganj', 'Andal', 'Panagarh', 'Bankura', 'Bishnupur', 'Kanksa', 'Ukhra'],
 [['Is a Litpax dealership available in Durgapur?', 'Yes. Litpax is appointing EV battery dealers in Durgapur with an exclusive territory. Apply on this page.'],
  ['Which batteries sell best in Durgapur?', '51.2V LiFePO₄ toto batteries and 48V or 60V scooter batteries are the main lines.'],
  ['Can I cover Durgapur and Asansol together?', 'Territories are agreed one by one; tell us the areas you want when you apply.']],
 desc='Become an EV lithium battery dealer in Durgapur: exclusive territory, low investment, high margins. Toto and scooter batteries for the industrial belt.')

city('asansol', 'Asansol', '2',
 'Start a Litpax EV lithium battery dealership in Asansol. Supply toto and scooter batteries across the coal belt and the Jharkhand border area with an exclusive territory.',
 '<p>Asansol is the headquarters of Paschim Bardhaman district and a major centre of the coal and industrial belt, close to the Jharkhand border. It is also an important railway hub. Busy markets, the station and the surrounding mining and industrial towns keep battery e-rickshaws (toto) in constant use.</p>'
 '<p>Because Asansol connects with many smaller towns around it, a dealer here can build both a city retail business and supply to shops in nearby towns. Electric scooters add a second line of demand from commuters.</p>'
 '<p>A Litpax dealership gives you EV batteries built for heavy daily use, with training and factory support.</p>',
 ['<strong>Toto drivers</strong> around the station, markets and townships.',
  '<strong>E-loader operators</strong> carrying goods for traders.',
  '<strong>Battery shops in nearby towns</strong> looking for a regional supplier.',
  '<strong>Scooter commuters</strong> in the city.'],
 [['Passenger toto', 'full-day range, quick charging', ER],
  ['Goods e-loader', 'pulling power on slopes and loads', '60V LiFePO₄ (60V controller)'],
  ['Nearby-town retailer', 'regular stock', 'mixed e-rickshaw and scooter batteries'],
  ['Scooter rider', 'more km per charge', SC]],
 '<p>Dust, heat and heavy loads are part of daily driving in and around Asansol. A sealed IP65 lithium battery copes with dust better than open lead-acid terminals, and LiFePO₄ handles daily deep discharge without the fast wear lead-acid suffers. Drivers who carry goods also benefit from the steady voltage of lithium on loaded trips.</p>',
 ['Raniganj', 'Kulti', 'Barakar', 'Jamuria', 'Burnpur', 'Chittaranjan', 'Salanpur', 'Durgapur'],
 [['Can I get a lithium battery dealership in Asansol?', 'Yes. Litpax is appointing EV battery dealers in Asansol with an exclusive territory. Apply on this page.'],
  ['Are 60V batteries useful in Asansol?', 'Yes, for e-loaders and heavy-use rickshaws with a 60V controller; most passenger totos use 51.2V.'],
  ['Can an Asansol dealer supply nearby towns?', 'Yes, within the territory agreed when you sign up.']],
 desc='EV lithium battery dealership in Asansol: exclusive territory, low investment, high margins. Toto, e-loader and scooter batteries. Apply in 1 minute.')

city('bardhaman', 'Bardhaman', '2',
 'Open a Litpax EV lithium battery dealership in Bardhaman (Burdwan). Sell toto and scooter batteries across Purba Bardhaman with an exclusive territory.',
 '<p>Bardhaman, also written Burdwan, is the headquarters of Purba Bardhaman district, one of West Bengal\'s main farming regions, often called the state\'s rice bowl. The town sits on the Grand Trunk Road and is a trading centre for the villages and small towns around it.</p>'
 '<p>Battery e-rickshaws (toto) are the everyday transport between the station, markets, colleges and hospitals, and they increasingly link nearby villages too. That gives a Bardhaman dealer a wide customer base across the district.</p>'
 '<p>With a Litpax dealership you can serve town drivers, rural routes and scooter riders with one product range.</p>',
 ['<strong>Town toto drivers</strong> around the station, markets and colleges.',
  '<strong>Rural route drivers</strong> linking villages to the town.',
  '<strong>Small-town battery shops</strong> across the district.',
  '<strong>Scooter riders</strong>, including students and office workers.'],
 [['Town toto', 'full-day range', ER],
  ['Rural route driver', 'more km per charge on longer runs', '51.2V 150Ah LiFePO₄'],
  ['District retailer', 'regular stock from a nearby dealer', 'mixed e-rickshaw and scooter batteries'],
  ['Scooter rider', 'reliable daily range', SC]],
 '<p>On longer rural runs, range matters most. A 150Ah lithium battery stores more usable energy than a typical lead-acid set and keeps its voltage steady, so drivers finish the day without the slowdown lead-acid batteries show as they empty. No water top-ups also means less work for drivers who are on the road all day.</p>',
 ['Memari', 'Kalna', 'Katwa', 'Guskara', 'Galsi', 'Shaktigarh', 'Bhatar', 'Ausgram'],
 [['Is there a Litpax dealership in Bardhaman?', 'Litpax is appointing EV battery dealers in Bardhaman with an exclusive territory. Apply on this page.'],
  ['Which battery suits rural toto routes?', 'A 51.2V 150Ah LiFePO₄ battery gives the extra range longer rural routes need.'],
  ['Can I supply shops across Purba Bardhaman?', 'Yes, within the territory agreed when you sign up.']],
 desc='Start an EV lithium battery dealership in Bardhaman (Burdwan): exclusive territory, low investment, high margins. Toto and scooter batteries.')

city('kharagpur', 'Kharagpur', '2',
 'Start a Litpax EV lithium battery dealership in Kharagpur. Toto and electric scooter batteries for the railway town and Paschim Medinipur, with an exclusive territory.',
 '<p>Kharagpur in Paschim Medinipur district is a major railway junction and home to IIT Kharagpur. Railway staff, students and traders move around the town every day, and battery e-rickshaws (toto) handle many of those short trips between the station, the campus area and the markets.</p>'
 '<p>Students and young professionals are also natural buyers of electric scooters, which adds a second line of demand for a local battery dealer.</p>'
 '<p>A Litpax dealer in Kharagpur can serve the town and the surrounding district with e-rickshaw and scooter batteries, chargers and fitting.</p>',
 ['<strong>Toto drivers</strong> serving the station, campus area and markets.',
  '<strong>Students and staff</strong> riding electric scooters.',
  '<strong>Fleet owners</strong> renting e-rickshaws.',
  '<strong>Battery and parts shops</strong> in nearby towns.'],
 [['Station and campus toto', 'quick charging, full-day range', ER],
  ['Student or staff scooter', 'reliable range, matched charger', SC],
  ['Fleet owner', 'fewer replacements', ER],
  ['Lead-acid owner upgrading', 'battery plus lithium charger', 'Litpax lithium battery and charger']],
 '<p>Toto drivers around Kharagpur\'s station work long shifts. Lithium batteries recharge faster between shifts and carry less weight, and LiFePO₄\'s long cycle life means fewer replacements over the years. For scooter riders, a good lithium pack with a matched charger gives dependable daily range.</p>',
 ['Medinipur', 'Debra', 'Belda', 'Jhargram', 'Panskura', 'Salboni', 'Keshiary', 'Narayangarh'],
 [['Can I get an EV battery dealership in Kharagpur?', 'Yes. Litpax is appointing EV battery dealers in Kharagpur with an exclusive territory. Apply on this page.'],
  ['Do scooter batteries sell well in Kharagpur?', 'Students and staff are natural scooter buyers, so 48V and 60V scooter batteries are a good second line next to toto batteries.'],
  ['Can I cover Medinipur too?', 'Tell us the areas you want when you apply; territories are agreed one by one.']],
 desc='EV lithium battery dealership in Kharagpur: exclusive territory, low investment, high margins. Toto and scooter batteries for Paschim Medinipur.')

city('haldia', 'Haldia', '2',
 'Open a Litpax EV lithium battery dealership in Haldia. Supply toto, e-loader and scooter batteries in the port and industrial town with an exclusive territory.',
 '<p>Haldia in Purba Medinipur district is a port and industrial town, with large plants, a dock complex and townships for the people who work there. Daily movement between the townships, the industrial area and the markets keeps battery e-rickshaws (toto) busy.</p>'
 '<p>An industrial town also means goods movement: small carriers and e-loaders that move supplies for shops and workshops. Shift workers who commute by electric scooter add a third group of buyers.</p>'
 '<p>A Litpax dealer in Haldia can cover the town and the coastal and riverside towns of the district.</p>',
 ['<strong>Toto drivers</strong> serving townships and the industrial area.',
  '<strong>E-loader operators</strong> moving goods.',
  '<strong>Shift workers</strong> on electric scooters.',
  '<strong>Battery shops</strong> in nearby towns.'],
 [['Township toto', 'full-day range', ER],
  ['E-loader', 'power for loads', '60V LiFePO₄ (60V controller)'],
  ['Shift worker scooter', 'dependable daily range', SC],
  ['District retailer', 'regular stock', 'mixed e-rickshaw and scooter batteries']],
 '<p>Coastal humidity and monsoon rain are hard on open lead-acid terminals. Litpax e-rickshaw batteries come in IP65 cases that resist dust and water splashes, and they need no water top-ups. For drivers and loader operators who run all day, faster charging and long cycle life are the main gains.</p>',
 ['Tamluk', 'Mahishadal', 'Nandakumar', 'Sutahata', 'Contai', 'Digha', 'Panskura', 'Egra'],
 [['Is a Litpax dealership available in Haldia?', 'Yes. Litpax is appointing EV battery dealers in Haldia with an exclusive territory. Apply on this page.'],
  ['Are lithium batteries good in humid coastal areas?', 'Yes. Litpax e-rickshaw batteries have IP65 cases and need no water; keep connectors dry and charge under cover.'],
  ['Can a Haldia dealer serve Tamluk and Contai?', 'Yes, within the territory agreed when you sign up.']],
 desc='Start an EV lithium battery dealership in Haldia: exclusive territory, low investment, high margins. Toto, e-loader and scooter batteries.')

city('malda', 'Malda', '2',
 'Start a Litpax EV lithium battery dealership in Malda (English Bazar). Sell toto and scooter batteries across Malda district with an exclusive territory.',
 '<p>Malda, with English Bazar as its main town, is the headquarters of Malda district and a key trading centre between South and North Bengal, famous for its mangoes. Traders, farmers and shoppers come into town from across the district, and battery e-rickshaws (toto) carry much of that local traffic.</p>'
 '<p>The district\'s many small towns and village routes create demand beyond the city itself. A dealer in Malda can supply drivers in town and shops and fleet owners across the district.</p>'
 '<p>A Litpax dealership gives you e-rickshaw and scooter batteries, chargers, training and factory support.</p>',
 ['<strong>Town toto drivers</strong> around markets and the station.',
  '<strong>Rural route drivers</strong> linking villages to town.',
  '<strong>Battery shops</strong> in smaller towns of the district.',
  '<strong>Scooter riders</strong> commuting in town.'],
 [['Town toto', 'full-day range', ER],
  ['Village route driver', 'extra range', '51.2V 150Ah LiFePO₄'],
  ['District retailer', 'regular stock from a nearby dealer', 'mixed e-rickshaw and scooter batteries'],
  ['Scooter rider', 'reliable daily range', SC]],
 '<p>Drivers on Malda\'s longer district routes need range they can count on. A lithium battery delivers most of its stored energy at a steady voltage, charges faster overnight and needs no water. Over the years it usually works out cheaper than replacing lead-acid sets again and again.</p>',
 ['Old Malda', 'Gazole', 'Kaliachak', 'Chanchal', 'Harishchandrapur', 'Manikchak', 'Raiganj', 'Farakka'],
 [['Can I get an EV battery dealership in Malda?', 'Yes. Litpax is appointing EV battery dealers in Malda with an exclusive territory. Apply on this page.'],
  ['Which batteries should a Malda dealer start with?', '51.2V LiFePO₄ toto batteries in 105Ah and 150Ah, plus a few scooter batteries.'],
  ['Can I supply shops across Malda district?', 'Yes, within the territory agreed when you sign up.']],
 desc='EV lithium battery dealership in Malda (English Bazar): exclusive territory, low investment, high margins. Toto and scooter batteries. Apply now.')

if __name__ == '__main__':
    for c in C:
        assert len(c['seo_title']) <= 62, (c['slug'], len(c['seo_title']))
        assert 110 <= len(c['seo_desc']) <= 160, (c['slug'], len(c['seo_desc']))
    json.dump({'batch': 'cities-2026-wb', 'created': '2026-12-29', 'cities': C}, open('/home/claude/lit/articles/cities-2026-wb.json', 'w'), ensure_ascii=False, indent=1)
    print(len(C), 'cities written')
