"""Dealership city pages, week 2026-W53: Bihar, Jharkhand, Assam, Odisha, Delhi NCR.
Facts: geography and well-known city roles only; no invented statistics, local rules or subsidies."""
import json

def T(head, rows):
    h = '<table><thead><tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr></thead><tbody>'
    for r in rows: h += '<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>'
    return h + '</tbody></table>'

ER = '51.2V or 60V LiFePO₄ e-rickshaw battery, 105Ah or 150Ah'
ER60 = '60V LiFePO₄, 105Ah or 150Ah (60V controller)'
ER150 = '51.2V 150Ah LiFePO₄'
SC = '48V, 60V or 74V scooter battery'

OFFER = ('<p>Litpax dealers get an <strong>exclusive territory</strong>, a <strong>low starting investment</strong>, '
         '<strong>high dealer margins</strong>, training and marketing support, factory warranty support and a 24×7 service helpline.</p>')

SCHEDULE = [
    '2026-12-31 09:00:00', '2026-12-31 13:00:00', '2026-12-31 17:00:00',
    '2027-01-01 09:00:00', '2027-01-01 13:00:00',
    '2027-01-02 09:00:00', '2027-01-02 13:00:00',
    '2027-01-03 09:00:00', '2027-01-03 13:00:00',
    '2027-01-04 09:00:00', '2027-01-04 13:00:00',
    '2027-01-05 09:00:00', '2027-01-05 13:00:00',
    '2027-01-06 09:00:00', '2027-01-06 13:00:00',
]

C = []

def city(slug, name, state, tier, lead, opp, buyers, demand, why, nearby, faq, title=None, desc=None,
         banner='/uploads/dealer/dealership-hero.jpg'):
    body = f'<h2>The EV battery opportunity in {name}</h2>' + opp + OFFER
    body += f'<h2>Who buys EV batteries in {name}</h2><ul>' + ''.join(f'<li>{b}</li>' for b in buyers) + '</ul>'
    body += f'<h2>Demand a {name} dealer can serve</h2>' + T(['Customer', 'What they need', 'Litpax battery'], demand)
    body += f'<h2>Why e-rickshaw owners in {name} are switching to lithium</h2>' + why
    body += T(['', 'Lead-acid set (4 × 12V)', 'Litpax LiFePO₄'], [
        ['Weight', 'very heavy', 'much lighter'], ['Charging', 'slow, often 8–10 hours', 'faster, often 5–7 hours'],
        ['Maintenance', 'water top-ups, terminal cleaning', 'none'], ['Rated life', 'a few hundred deep cycles', '4,000+ cycles at 80% DOD'],
        ['Water and dust', 'open terminals', 'IP65 case'],
    ])
    C.append({
        'slug': slug, 'city': name, 'state': state, 'state_slug': state.lower().replace(' ', '-'), 'tier': tier,
        'seo_title': title or f'Lithium Battery Dealership in {name} | Litpax',
        'seo_desc': desc, 'h1': '', 'lead': lead, 'local_html': body, 'nearby': nearby, 'faq': faq,
        'banner': banner, 'publish_at': SCHEDULE[len(C)],
    })

# ---------------- Bihar ----------------
city('patna', 'Patna', 'Bihar', '2',
 'Start a Litpax EV lithium battery dealership in Patna, the capital of Bihar. Sell e-rickshaw and electric scooter batteries with an exclusive territory and high dealer margins.',
 '<p>Patna is the capital of Bihar and its largest city, stretched along the south bank of the Ganga. As the seat of government, a major education centre and the main trading city of the state, it draws people from across Bihar every day to its offices, coaching centres, hospitals and markets.</p>'
 '<p>Battery e-rickshaws are one of the most common ways to move around the city, linking Patna Junction, bus stands, markets and residential colonies on short shared routes. Electric scooters are popular with students, office workers and delivery riders. That gives a Patna dealer two steady lines of business: e-rickshaw batteries and scooter packs.</p>'
 '<p>Patna is also the natural supply base for the towns around it, from Danapur and Hajipur to Fatuha and Bihta, so a dealer here can build both retail sales and supply to smaller shops.</p>',
 ['<strong>E-rickshaw drivers</strong> on shared routes between the junction, markets and colonies.',
  '<strong>Fleet owners</strong> who rent e-rickshaws to drivers on a daily basis.',
  '<strong>Students and office commuters</strong> on electric scooters.',
  '<strong>Delivery riders</strong> working for food and parcel services.',
  '<strong>Battery shops and mechanics</strong> in nearby towns looking for a reliable supplier.'],
 [['E-rickshaw driver, single vehicle', 'a battery that lasts the whole working day', ER],
  ['Fleet owner', 'reliable batteries in bulk, fewer replacements', ER + ', bulk orders'],
  ['E-loader carrying goods for traders', 'pulling power with heavy loads', ER60],
  ['Student or delivery rider', 'more km per charge', SC],
  ['Nearby-town retailer', 'regular stock from a city dealer', 'mixed e-rickshaw and scooter batteries']],
 '<p>Patna summers are very hot and the monsoon brings heavy rain and waterlogged roads. A sealed IP65 lithium pack copes with splashes and dust far better than open lead-acid terminals, and LiFePO₄ chemistry stays stable in heat. Drivers on busy, stop-start city routes also gain from the lighter weight and faster charging, which means more trips in a day.</p>',
 ['Danapur', 'Phulwari Sharif', 'Khagaul', 'Hajipur', 'Fatuha', 'Bihta', 'Masaurhi', 'Maner', 'Sonpur', 'Bakhtiyarpur', 'Naubatpur', 'Punpun'],
 [['Can I get a lithium battery dealership in Patna?', 'Yes. Litpax is appointing EV battery dealers in Patna with an exclusive territory. Apply with the form on this page.'],
  ['Which e-rickshaw battery should a Patna dealer stock?', 'Mostly 51.2V LiFePO₄ batteries in 105Ah and 150Ah, plus 60V packs for e-rickshaws and loaders with a 60V controller.'],
  ['Can a Patna dealer supply Hajipur or Danapur?', 'Your exclusive territory is agreed when you sign up, so tell us which areas around Patna you want to cover.']],
 desc='Start an EV lithium battery dealership in Patna: exclusive territory, low investment, high margins. E-rickshaw and scooter batteries. Apply today.')

city('gaya', 'Gaya', 'Bihar', '2',
 'Open a Litpax EV lithium battery dealership in Gaya. Serve e-rickshaw drivers carrying pilgrims to Gaya and Bodh Gaya, plus scooter riders, with an exclusive territory.',
 '<p>Gaya is one of India\'s best-known pilgrimage cities. Hindu pilgrims come to the Vishnupad Temple on the Falgu river for pind daan rituals, and a short drive away Bodh Gaya, home of the Mahabodhi Temple, draws Buddhist visitors from India and across Asia. Gaya also has a railway junction and an international airport, and is the headquarters of Gaya district.</p>'
 '<p>All those visitors need short rides between the station, temples, hotels and markets, and battery e-rickshaws carry a large share of them. Local residents use e-rickshaws and electric scooters for daily errands and commuting, which keeps demand going outside the pilgrimage season too.</p>'
 '<p>A Litpax dealer in Gaya can serve the city, Bodh Gaya and the market towns of the district from one shop.</p>',
 ['<strong>E-rickshaw drivers</strong> carrying pilgrims and tourists between the station, temples and hotels.',
  '<strong>Drivers on the Gaya–Bodh Gaya route</strong> who need range for repeated trips.',
  '<strong>Fleet owners</strong> who add vehicles in the busy pilgrimage season.',
  '<strong>Electric scooter riders</strong> commuting in the city.',
  '<strong>Shops and mechanics</strong> in smaller towns of Gaya district.'],
 [['City e-rickshaw driver', 'full-day range, quick charging', ER],
  ['Gaya–Bodh Gaya route driver', 'extra range for repeated runs', ER150],
  ['Fleet owner', 'reliable batteries in bulk', ER + ', bulk orders'],
  ['Scooter commuter', 'more km per charge', SC]],
 '<p>Gaya is known for very hot summers, and e-rickshaws here run long hours when pilgrims arrive in large numbers. LiFePO₄ is a stable chemistry that handles heat and daily deep cycling far better than lead-acid, and it does not slow down as the battery empties. Faster charging lets a driver fit more trips into peak days, and no water top-ups means less upkeep.</p>',
 ['Bodh Gaya', 'Manpur', 'Sherghati', 'Tekari', 'Belaganj', 'Wazirganj', 'Dobhi', 'Jehanabad', 'Nawada', 'Aurangabad'],
 [['Is a Litpax dealership available in Gaya?', 'Yes. Litpax is appointing EV battery dealers in Gaya with an exclusive territory. Apply on this page to check availability.'],
  ['Can a Gaya dealer also cover Bodh Gaya?', 'Yes, Bodh Gaya can be part of your territory. Territories are agreed when you sign up.'],
  ['Which battery suits e-rickshaws on the Bodh Gaya route?', 'The 51.2V 150Ah LiFePO₄ battery gives the extra range drivers need for repeated trips between Gaya and Bodh Gaya.']],
 desc='EV lithium battery dealership in Gaya: exclusive territory, low investment, high margins. E-rickshaw batteries for Gaya and Bodh Gaya routes. Apply now.')

city('muzaffarpur', 'Muzaffarpur', 'Bihar', '2',
 'Start a Litpax EV lithium battery dealership in Muzaffarpur, the trade centre of north Bihar. Sell e-rickshaw and scooter batteries with an exclusive territory.',
 '<p>Muzaffarpur is the largest city of north Bihar and the headquarters of Tirhut division. It is famous across India for its Shahi litchi, and it works as a wholesale and trading centre for the districts around it, with busy markets, a railway junction and roads leading towards Sitamarhi, Darbhanga, Motihari and Hajipur.</p>'
 '<p>Battery e-rickshaws are a key part of everyday transport in the city, running between the station, bus stand, markets and colleges, and they also connect the city with nearby villages. Electric scooters are used by students and traders for short trips.</p>'
 '<p>Because so many towns depend on Muzaffarpur for supplies, a dealer here can build a regional business: retail sales in the city and stock for battery shops across north Bihar.</p>',
 ['<strong>City e-rickshaw drivers</strong> around the station, bus stand and markets.',
  '<strong>Village route drivers</strong> linking rural areas to the city.',
  '<strong>Traders</strong> who use e-loaders to move goods from the wholesale markets.',
  '<strong>Battery shops in nearby towns</strong> looking for a regional supplier.',
  '<strong>Scooter riders</strong>, including students and shopkeepers.'],
 [['City e-rickshaw driver', 'full-day range', ER],
  ['Village route driver', 'more km per charge on longer runs', ER150],
  ['Goods e-loader', 'pulling power with heavy loads', ER60],
  ['District retailer', 'regular stock from a nearby dealer', 'mixed e-rickshaw and scooter batteries'],
  ['Scooter rider', 'reliable daily range', SC]],
 '<p>North Bihar has hot, humid summers and a heavy monsoon, and many routes out of Muzaffarpur run long distances between villages and the city. A 150Ah lithium battery gives drivers the range for those runs, keeps its voltage steady to the end of the day and comes in an IP65 case that resists rain and dust. With no water top-ups, it suits drivers who are on the road from morning to night.</p>',
 ['Motipur', 'Kanti', 'Kurhani', 'Sakra', 'Mushahari', 'Minapur', 'Paru', 'Hajipur', 'Vaishali', 'Sitamarhi', 'Darbhanga', 'Samastipur'],
 [['Can I get an EV battery dealership in Muzaffarpur?', 'Yes. Litpax is appointing EV battery dealers in Muzaffarpur with an exclusive territory. Apply on this page.'],
  ['Can a Muzaffarpur dealer supply shops in nearby districts?', 'Yes, within the territory agreed when you sign up. Many dealers here also supply smaller battery shops.'],
  ['Which batteries should a Muzaffarpur dealer start with?', '51.2V LiFePO₄ e-rickshaw batteries in 105Ah and 150Ah, 60V packs for loaders, and a few 48V or 60V scooter batteries.']],
 desc='EV lithium battery dealership in Muzaffarpur: exclusive territory, low investment, high margins. E-rickshaw, loader and scooter batteries. Apply now.')

city('bhagalpur', 'Bhagalpur', 'Bihar', '2',
 'Open a Litpax EV lithium battery dealership in Bhagalpur, the Silk City of Bihar. Sell e-rickshaw and scooter batteries across the district with an exclusive territory.',
 '<p>Bhagalpur, on the south bank of the Ganga in eastern Bihar, is known as the Silk City for its tussar silk weaving. It is a divisional headquarters, an education centre with Tilka Manjhi Bhagalpur University and a nearby agricultural university at Sabour, and a market town for the region. The ruins of ancient Vikramshila University lie in the district.</p>'
 '<p>Inside the city, battery e-rickshaws carry passengers between the station, markets, colleges and hospitals, and weavers and traders move goods on e-loaders. Electric scooters are used by students and shopkeepers for short daily trips.</p>'
 '<p>A Litpax dealer in Bhagalpur can serve the city and the towns along the Ganga, such as Nathnagar, Sultanganj, Kahalgaon and Naugachhia.</p>',
 ['<strong>E-rickshaw drivers</strong> around the station, markets and colleges.',
  '<strong>Silk traders and weavers</strong> who move goods on e-loaders.',
  '<strong>Rural route drivers</strong> linking villages to the city.',
  '<strong>Students and shopkeepers</strong> on electric scooters.',
  '<strong>Mechanics and battery shops</strong> in smaller towns.'],
 [['City e-rickshaw driver', 'a battery that lasts the full day', ER],
  ['Goods e-loader', 'power for loaded trips', ER60],
  ['Rural route driver', 'extra range', ER150],
  ['Scooter rider', 'more km per charge', SC]],
 '<p>Bhagalpur sits on the Ganga plains, with hot summers, heavy monsoon rain and dusty roads in the dry months. An IP65 lithium battery is sealed against water splashes and dust, and LiFePO₄ handles daily deep discharge without the quick wear seen in lead-acid sets. Drivers save on water top-ups and battery replacements, which matters when every day on the road counts.</p>',
 ['Nathnagar', 'Sabour', 'Sultanganj', 'Kahalgaon', 'Pirpainti', 'Naugachhia', 'Jagdishpur', 'Banka', 'Munger', 'Goradih'],
 [['Is a Litpax dealership open in Bhagalpur?', 'Yes. Litpax is appointing EV battery dealers in Bhagalpur with an exclusive territory. Apply on this page.'],
  ['Can a Bhagalpur dealer sell e-loader batteries to traders?', 'Yes. 60V LiFePO₄ packs suit e-loaders with a 60V controller, and 51.2V packs suit most passenger e-rickshaws.'],
  ['Can I cover towns like Sultanganj and Kahalgaon?', 'Your territory is agreed when you sign up, so tell us which towns around Bhagalpur you want to cover.']],
 desc='Become an EV lithium battery dealer in Bhagalpur: exclusive territory, low investment, high margins. E-rickshaw, loader and scooter batteries. Apply.')

# ---------------- Jharkhand ----------------
city('ranchi', 'Ranchi', 'Jharkhand', '2',
 'Start a Litpax EV lithium battery dealership in Ranchi, the capital of Jharkhand. Sell e-rickshaw and scooter batteries built for hilly roads, with an exclusive territory.',
 '<p>Ranchi is the capital of Jharkhand and sits on the Chota Nagpur plateau, known for its milder climate than the plains and for nearby waterfalls such as Hundru and Dassam. It is a government and education centre, home to institutions like IIM Ranchi and BIT Mesra, and the industrial area around Hatia and HEC has long been part of the city.</p>'
 '<p>Battery e-rickshaws are widely used for short trips in the city, connecting the railway stations, Main Road markets, bus stands and residential areas. Students and young professionals use electric scooters to get around the spread-out city.</p>'
 '<p>A Litpax dealer in Ranchi can serve the capital and supply towns across the plateau, from Ramgarh to Khunti.</p>',
 ['<strong>E-rickshaw drivers</strong> on city routes between stations, markets and colonies.',
  '<strong>Fleet owners</strong> with several e-rickshaws.',
  '<strong>Students and office workers</strong> on electric scooters.',
  '<strong>Delivery riders</strong> across the city.',
  '<strong>Battery shops</strong> in towns around Ranchi.'],
 [['City e-rickshaw driver', 'power on slopes and full-day range', ER],
  ['Driver on hilly routes', 'more pulling power', ER60],
  ['Fleet owner', 'fewer replacements, bulk supply', ER + ', bulk orders'],
  ['Student or delivery rider', 'more km per charge', SC]],
 '<p>Ranchi\'s roads rise and fall across the plateau, and climbs drain a battery fast. A lithium battery holds its voltage under load, so the e-rickshaw does not slow down on slopes the way it does on a tired lead-acid set, and 60V packs give extra power for vehicles with a 60V controller. The lighter weight also helps on climbs, and the IP65 case protects against monsoon rain.</p>',
 ['Namkum', 'Kanke', 'Ratu', 'Hatia', 'Doranda', 'Tatisilwai', 'Ormanjhi', 'Bundu', 'Mandar', 'Ramgarh', 'Khunti', 'Lohardaga'],
 [['Can I get a lithium battery dealership in Ranchi?', 'Yes. Litpax is appointing EV battery dealers in Ranchi with an exclusive territory. Apply with the form on this page.'],
  ['Which battery suits e-rickshaws on Ranchi\'s slopes?', 'Many drivers use 51.2V LiFePO₄ packs; for heavy loads and steep routes, 60V packs suit vehicles with a 60V controller.'],
  ['Can a Ranchi dealer supply Ramgarh or Khunti?', 'Yes, within the territory agreed when you sign up.']],
 desc='EV lithium battery dealership in Ranchi: exclusive territory, low investment, high margins. E-rickshaw and scooter batteries for hilly roads. Apply now.')

city('jamshedpur', 'Jamshedpur', 'Jharkhand', '2',
 'Open a Litpax EV lithium battery dealership in Jamshedpur, the Steel City. Sell e-rickshaw and scooter batteries across the industrial belt with an exclusive territory.',
 '<p>Jamshedpur, in East Singhbhum district, is one of India\'s first planned industrial cities, built around the Tata steel works at the meeting of the Subarnarekha and Kharkai rivers. Alongside the steel plant, the Adityapur industrial area across the river is home to many engineering and auto-component units, which keeps the city busy with shift workers, suppliers and traders.</p>'
 '<p>E-rickshaws carry passengers between neighbourhoods such as Bistupur, Sakchi, Sonari, Kadma and Mango, the Tatanagar railway station and the markets. Electric scooters are a practical choice for shift workers and students moving across the city.</p>'
 '<p>A Litpax dealer in Jamshedpur can serve the city, Adityapur and Gamharia, and the towns towards Ghatshila and Chaibasa.</p>',
 ['<strong>E-rickshaw drivers</strong> around Tatanagar station, Bistupur and Sakchi.',
  '<strong>Shift workers</strong> who commute on electric scooters.',
  '<strong>Small businesses in Adityapur</strong> that move parts on e-loaders.',
  '<strong>Fleet owners</strong> with several e-rickshaws.',
  '<strong>Mechanics and workshops</strong> who are asked for batteries every day.'],
 [['City e-rickshaw driver', 'full-day range, quick charging', ER],
  ['Industrial e-loader', 'pulling power with loads', ER60],
  ['Shift worker on a scooter', 'reliable daily range', SC],
  ['Lead-acid owner upgrading', 'battery plus matched charger', 'Litpax lithium battery and charger']],
 '<p>Jamshedpur gets very hot in summer and dusty around its industrial areas. A sealed IP65 lithium battery resists dust and rain better than open lead-acid terminals, and LiFePO₄ stays stable in heat. Because it is rated for 4,000+ cycles at 80% DOD, a driver or fleet owner replaces batteries far less often, which keeps vehicles earning instead of standing in the workshop.</p>',
 ['Adityapur', 'Gamharia', 'Mango', 'Jugsalai', 'Sonari', 'Kadma', 'Govindpur', 'Chandil', 'Seraikela', 'Ghatshila', 'Chaibasa', 'Potka'],
 [['Is a Litpax dealership available in Jamshedpur?', 'Yes. Litpax is appointing EV battery dealers in Jamshedpur with an exclusive territory. Apply on this page.'],
  ['Can a Jamshedpur dealer serve Adityapur too?', 'Yes, Adityapur and Gamharia can be part of your territory. It is agreed when you sign up.'],
  ['Do you have scooter batteries for shift workers?', 'Yes. Litpax makes 48V, 60V and 74V NMC scooter packs in multiple Ah options to match the scooter and daily distance.']],
 desc='Become an EV lithium battery dealer in Jamshedpur: exclusive territory, low investment, high margins. E-rickshaw, loader and scooter batteries. Apply.')

city('dhanbad', 'Dhanbad', 'Jharkhand', '2',
 'Start a Litpax EV lithium battery dealership in Dhanbad, the Coal Capital of India. Sell e-rickshaw and scooter batteries across the coalfield towns with an exclusive territory.',
 '<p>Dhanbad is known as the Coal Capital of India, at the centre of the Jharia coalfield. It is a major railway division headquarters and home to IIT (ISM) Dhanbad, so the city is busy with railway passengers, students, mining staff and traders. Industrial towns such as Jharia, Sindri and Katras lie close by.</p>'
 '<p>E-rickshaws are a common sight on Dhanbad\'s crowded roads, linking the railway station, Bank More, Hirapur and the bus stands with residential areas. Electric scooters are used by students and office workers for short commutes.</p>'
 '<p>With many towns spread across the coalfield, a Litpax dealer in Dhanbad can build retail sales in the city and supply to smaller shops around it.</p>',
 ['<strong>E-rickshaw drivers</strong> around the station, Bank More and Hirapur.',
  '<strong>Drivers in coalfield towns</strong> such as Jharia, Katras and Sindri.',
  '<strong>Traders</strong> who move goods on e-loaders.',
  '<strong>Students and commuters</strong> on electric scooters.',
  '<strong>Battery shops</strong> in nearby towns looking for a regional supplier.'],
 [['City e-rickshaw driver', 'full-day range', ER],
  ['Coalfield town driver', 'durability on dusty roads', ER],
  ['Goods e-loader', 'power for loaded trips', ER60],
  ['Scooter commuter', 'more km per charge', SC]],
 '<p>Coal dust, heat and uneven roads are hard on batteries in the Dhanbad region. Open lead-acid terminals collect dust and corrode, while Litpax e-rickshaw batteries come in sealed IP65 cases. LiFePO₄ handles daily deep discharge and recharges faster, so drivers spend more of the day earning and less time waiting at the charger.</p>',
 ['Jharia', 'Sindri', 'Katras', 'Govindpur', 'Nirsa', 'Baghmara', 'Topchanchi', 'Tundi', 'Chirkunda', 'Bokaro', 'Giridih'],
 [['Can I get an EV battery dealership in Dhanbad?', 'Yes. Litpax is appointing EV battery dealers in Dhanbad with an exclusive territory. Apply on this page.'],
  ['Do lithium batteries handle coal dust better?', 'Litpax e-rickshaw batteries have sealed IP65 cases, which resist dust far better than the open terminals of lead-acid sets.'],
  ['Can a Dhanbad dealer supply Jharia and Katras?', 'Yes, within the territory agreed when you sign up.']],
 desc='EV lithium battery dealership in Dhanbad: exclusive territory, low investment, high margins. E-rickshaw and scooter batteries for the coal belt. Apply now.')

city('bokaro-steel-city', 'Bokaro Steel City', 'Jharkhand', '2',
 'Open a Litpax EV lithium battery dealership in Bokaro Steel City. Sell e-rickshaw and scooter batteries across Bokaro, Chas and the district with an exclusive territory.',
 '<p>Bokaro Steel City is a planned township built around the Bokaro Steel Plant of SAIL, one of India\'s large integrated steel plants. The city is laid out in numbered sectors with wide roads, and the neighbouring town of Chas has grown into the main market and residential area next to it. It is the headquarters of Bokaro district.</p>'
 '<p>Battery e-rickshaws carry people between the sectors, City Centre, Chas markets and the railway station. The long, straight roads between sectors also suit electric scooters for plant staff, students and shopkeepers.</p>'
 '<p>A Litpax dealer here can serve Bokaro and Chas and supply towns across the district, such as Phusro, Bermo and Chandrapura.</p>',
 ['<strong>E-rickshaw drivers</strong> on routes between the sectors, City Centre and Chas.',
  '<strong>Plant and contract workers</strong> who commute on electric scooters.',
  '<strong>Fleet owners</strong> with several e-rickshaws.',
  '<strong>Shopkeepers in Chas</strong> who use e-loaders for deliveries.',
  '<strong>Battery shops</strong> in the coal and industrial towns of the district.'],
 [['Sector route e-rickshaw', 'range for long runs between sectors', ER150],
  ['Chas market e-loader', 'pulling power with goods', ER60],
  ['Plant worker on a scooter', 'reliable daily range', SC],
  ['District retailer', 'regular stock', 'mixed e-rickshaw and scooter batteries']],
 '<p>Routes between Bokaro\'s sectors are long, so e-rickshaws cover many kilometres a day. A 150Ah lithium battery stores more usable energy than a typical lead-acid set and keeps its voltage steady, so the vehicle keeps its speed to the end of the shift. The region\'s hot summers and dusty roads are handled by the stable LiFePO₄ chemistry and the sealed IP65 case.</p>',
 ['Chas', 'Phusro', 'Bermo', 'Chandrapura', 'Jaridih', 'Petarwar', 'Gomia', 'Kasmar', 'Dhanbad', 'Ramgarh', 'Purulia'],
 [['Is a Litpax dealership available in Bokaro?', 'Yes. Litpax is appointing EV battery dealers in Bokaro Steel City with an exclusive territory. Apply on this page.'],
  ['Can my territory include Chas?', 'Yes, Bokaro and Chas can be covered together. Territories are agreed when you sign up.'],
  ['Which battery suits the long sector routes?', 'The 51.2V 150Ah LiFePO₄ battery gives the extra range drivers need on long runs between sectors.']],
 title='Lithium Battery Dealership in Bokaro | Litpax',
 desc='EV lithium battery dealership in Bokaro Steel City and Chas: exclusive territory, low investment, high margins. E-rickshaw and scooter batteries.')

# ---------------- Assam ----------------
city('guwahati', 'Guwahati', 'Assam', '2',
 'Start a Litpax EV lithium battery dealership in Guwahati, the gateway to Northeast India. Sell e-rickshaw and scooter batteries with an exclusive territory and high margins.',
 '<p>Guwahati, on the banks of the Brahmaputra in Kamrup Metropolitan district, is the largest city of Northeast India and the main gateway to the region. Dispur, the capital of Assam, is part of the city, and the Kamakhya Temple on Nilachal Hill draws pilgrims from across the country. Wholesale markets such as Fancy Bazar make it the trading hub that supplies much of the Northeast.</p>'
 '<p>E-rickshaws are widely used for short trips in the city, between markets, bus stops and residential areas, and electric scooters are popular with students, office workers and delivery riders. Battery demand comes from both, in the city and in the growing suburbs.</p>'
 '<p>Because Guwahati supplies traders from across the region, a Litpax dealer here can grow beyond city retail into supplying shops in nearby towns.</p>',
 ['<strong>E-rickshaw drivers</strong> in city neighbourhoods and suburbs.',
  '<strong>Fleet owners</strong> renting e-rickshaws to drivers.',
  '<strong>Delivery riders</strong> and office commuters on electric scooters.',
  '<strong>Traders</strong> who move goods on e-loaders around the wholesale markets.',
  '<strong>Battery shops in nearby towns</strong> that buy from a city dealer.'],
 [['City e-rickshaw driver', 'power on slopes and full-day range', ER],
  ['Goods e-loader', 'pulling power with loads', ER60],
  ['Delivery rider', 'more km per charge', SC],
  ['Nearby-town retailer', 'regular stock', 'mixed e-rickshaw and scooter batteries']],
 '<p>Guwahati gets heavy rain for months of the year and has hilly stretches across the city. Water and climbs are tough on lead-acid sets. Litpax e-rickshaw batteries come in IP65 cases that resist water splashes, and lithium holds its voltage under load, so vehicles keep their pace on slopes. The lighter weight helps on climbs, and no water top-ups means less upkeep in the wet season.</p>',
 ['Dispur', 'Beltola', 'Khanapara', 'Jalukbari', 'Paltan Bazar', 'Maligaon', 'North Guwahati', 'Amingaon', 'Sonapur', 'Changsari', 'Hajo', 'Rangia'],
 [['Can I get a lithium battery dealership in Guwahati?', 'Yes. Litpax is appointing EV battery dealers in Guwahati with an exclusive territory. Apply on this page.'],
  ['Are Litpax batteries suitable for Guwahati\'s rain?', 'Litpax e-rickshaw batteries have IP65 cases that resist water splashes and dust, which suits the long monsoon season.'],
  ['Can a Guwahati dealer supply other towns in Assam?', 'Your exclusive territory is agreed when you sign up, so tell us which areas you want to cover.']],
 desc='EV lithium battery dealership in Guwahati: exclusive territory, low investment, high margins. E-rickshaw and scooter batteries for the Northeast. Apply.')

# ---------------- Odisha ----------------
city('bhubaneswar', 'Bhubaneswar', 'Odisha', '2',
 'Open a Litpax EV lithium battery dealership in Bhubaneswar, the Temple City and capital of Odisha. Sell e-rickshaw and scooter batteries with an exclusive territory.',
 '<p>Bhubaneswar is the capital of Odisha and is known as the Temple City for the Lingaraj Temple and many other old temples in its Old Town. In recent decades it has become a planned administrative, education and IT centre, home to IIT Bhubaneswar, AIIMS and the IT corridor around Patia and Chandrasekharpur. Together with Cuttack it forms the Twin City region.</p>'
 '<p>E-rickshaws are an established part of the city\'s transport, carrying passengers between bus stops, markets, colleges and residential areas, and the city has been actively adding electric buses and e-rickshaws to its public transport. Students and IT staff use electric scooters on the city\'s wide roads.</p>'
 '<p>A Litpax dealer in Bhubaneswar can serve the capital and supply towns towards Khurda, Jatni and Puri.</p>',
 ['<strong>E-rickshaw drivers</strong> on city routes between markets, colleges and colonies.',
  '<strong>Fleet owners</strong> with several e-rickshaws.',
  '<strong>Students and IT staff</strong> on electric scooters.',
  '<strong>Delivery riders</strong> across the city.',
  '<strong>Battery shops</strong> in nearby towns.'],
 [['City e-rickshaw driver', 'full-day range, quick charging', ER],
  ['Fleet owner', 'fewer replacements, bulk supply', ER + ', bulk orders'],
  ['Student or IT commuter', 'more km per charge', SC],
  ['Lead-acid owner upgrading', 'battery plus matched charger', 'Litpax lithium battery and charger']],
 '<p>Coastal Odisha is hot and humid for much of the year and gets heavy monsoon rain. A stable LiFePO₄ battery in a sealed IP65 case handles that climate far better than an open lead-acid set, and it needs no water top-ups. Faster charging and a steady voltage through the day mean more trips for drivers on busy city routes.</p>',
 ['Patia', 'Chandrasekharpur', 'Nayapalli', 'Khandagiri', 'Old Town', 'Jatni', 'Khurda', 'Balianta', 'Pipili', 'Cuttack', 'Puri'],
 [['Is a Litpax dealership available in Bhubaneswar?', 'Yes. Litpax is appointing EV battery dealers in Bhubaneswar with an exclusive territory. Apply with the form on this page.'],
  ['Which batteries sell best in Bhubaneswar?', '51.2V LiFePO₄ e-rickshaw batteries in 105Ah and 150Ah, and 48V or 60V scooter batteries for commuters.'],
  ['Can I cover Bhubaneswar and Khurda together?', 'Territories are agreed one by one; tell us the areas you want when you apply.']],
 desc='Become an EV lithium battery dealer in Bhubaneswar: exclusive territory, low investment, high margins. E-rickshaw and scooter batteries. Apply now.')

city('cuttack', 'Cuttack', 'Odisha', '2',
 'Start a Litpax EV lithium battery dealership in Cuttack, the Silver City of Odisha. Sell e-rickshaw and scooter batteries with an exclusive territory and high margins.',
 '<p>Cuttack is one of Odisha\'s oldest cities and was its capital for centuries. It sits on a strip of land between the Mahanadi and Kathajodi rivers, and is known as the Silver City for its silver filigree work, as well as for Barabati Stadium, the Orissa High Court and its famous Durga Puja. It remains a major commercial city for the region.</p>'
 '<p>The old city has crowded markets and narrow lanes, which makes small, quiet battery e-rickshaws a practical way to move people and goods. Electric scooters are used by traders and students for short trips across the city and to Bhubaneswar.</p>'
 '<p>A Litpax dealer in Cuttack can serve the city and the towns around it, such as Choudwar, Jagatpur, Athagarh and Salipur.</p>',
 ['<strong>E-rickshaw drivers</strong> in the old city markets and around the station.',
  '<strong>Traders</strong> who move goods on e-loaders through narrow lanes.',
  '<strong>Commuters</strong> travelling between Cuttack and Bhubaneswar by scooter.',
  '<strong>Fleet owners</strong> renting e-rickshaws to drivers.',
  '<strong>Battery shops</strong> in nearby towns of the district.'],
 [['Old city e-rickshaw', 'a light battery for stop-start lanes', ER],
  ['Market e-loader', 'power for loaded trips', ER60],
  ['Twin City scooter commuter', 'range for the daily run', SC],
  ['District retailer', 'regular stock', 'mixed e-rickshaw and scooter batteries']],
 '<p>Cuttack is hot and humid, its low-lying areas see waterlogging in the monsoon, and its old lanes mean constant stopping and starting. A sealed IP65 lithium battery resists water splashes, handles the heat with a stable LiFePO₄ chemistry and is much lighter than a lead-acid set. That saves energy on every start and keeps the vehicle on the road for longer.</p>',
 ['Choudwar', 'Jagatpur', 'Badambadi', 'Athagarh', 'Banki', 'Salipur', 'Nischintakoili', 'Tangi', 'Kendrapara', 'Bhubaneswar'],
 [['Can I get an EV battery dealership in Cuttack?', 'Yes. Litpax is appointing EV battery dealers in Cuttack with an exclusive territory. Apply on this page.'],
  ['Do lithium batteries work well in Cuttack\'s monsoon?', 'Litpax e-rickshaw batteries have IP65 cases that resist water splashes and dust, which suits the wet season.'],
  ['Can a Cuttack dealer supply Choudwar and Athagarh?', 'Yes, within the territory agreed when you sign up.']],
 desc='EV lithium battery dealership in Cuttack: exclusive territory, low investment, high margins. E-rickshaw, loader and scooter batteries. Apply today.')

city('rourkela', 'Rourkela', 'Odisha', '2',
 'Open a Litpax EV lithium battery dealership in Rourkela, the Steel City of Odisha. Sell e-rickshaw and scooter batteries across Sundargarh district with an exclusive territory.',
 '<p>Rourkela, in Sundargarh district of north-western Odisha, grew around the Rourkela Steel Plant, the first integrated steel plant in India\'s public sector. It is surrounded by hills and forests, near the meeting of the Koel and Sankh rivers that form the Brahmani, and is home to NIT Rourkela. The steel township is laid out in sectors, with the older market areas of Uditnagar and Panposh around it.</p>'
 '<p>E-rickshaws carry passengers between the railway station, the sectors and the markets, and electric scooters suit students and plant workers on the city\'s spread-out roads.</p>'
 '<p>A Litpax dealer in Rourkela can serve the city and the mining and industrial towns of the district, such as Rajgangpur, Bisra and Birmitrapur.</p>',
 ['<strong>E-rickshaw drivers</strong> between the station, sectors and markets.',
  '<strong>Plant workers and students</strong> on electric scooters.',
  '<strong>Fleet owners</strong> with several e-rickshaws.',
  '<strong>Traders</strong> who use e-loaders for local deliveries.',
  '<strong>Battery shops</strong> in towns across Sundargarh district.'],
 [['Sector route e-rickshaw', 'range for long runs', ER150],
  ['Driver on hilly roads', 'more pulling power', ER60],
  ['Student or plant worker', 'reliable daily range', SC],
  ['District retailer', 'regular stock', 'mixed e-rickshaw and scooter batteries']],
 '<p>Rourkela\'s hilly setting means plenty of climbs, and summers in the region are very hot. A lithium battery holds its voltage under load, so the vehicle keeps its pace on slopes, and its lighter weight helps too. LiFePO₄ is a stable chemistry in heat, the IP65 case resists dust from the industrial areas, and the long rated life cuts replacement costs.</p>',
 ['Panposh', 'Uditnagar', 'Chhend', 'Koel Nagar', 'Bisra', 'Kalunga', 'Kuarmunda', 'Rajgangpur', 'Birmitrapur', 'Bonai', 'Sundargarh', 'Jharsuguda'],
 [['Is a Litpax dealership available in Rourkela?', 'Yes. Litpax is appointing EV battery dealers in Rourkela with an exclusive territory. Apply on this page.'],
  ['Which battery suits Rourkela\'s hilly roads?', '51.2V LiFePO₄ packs suit most e-rickshaws; 60V packs give extra power for vehicles with a 60V controller.'],
  ['Can a Rourkela dealer supply Rajgangpur and Sundargarh?', 'Your territory is agreed when you sign up, so tell us which towns you want to cover.']],
 desc='EV lithium battery dealership in Rourkela: exclusive territory, low investment, high margins. E-rickshaw and scooter batteries for Sundargarh. Apply.')

# ---------------- Delhi NCR ----------------
city('delhi', 'Delhi', 'Delhi', '1',
 'Start a Litpax EV lithium battery dealership in Delhi. Sell e-rickshaw and electric scooter batteries in one of India\'s biggest e-rickshaw markets, with an exclusive territory.',
 '<p>Delhi, the national capital, is one of the largest e-rickshaw markets in India. Battery e-rickshaws are the everyday last-mile link between Delhi Metro stations and homes, offices and markets, and they crowd the lanes of old markets such as Chandni Chowk and the colonies of east, west and outer Delhi.</p>'
 '<p>The city also has a large and growing number of electric scooters, used by commuters and by the many delivery riders who work for food, grocery and parcel apps. With a city this big, a dealer can focus on one zone and still have a large customer base on both fronts.</p>'
 '<p>A Litpax dealership gives you e-rickshaw and scooter batteries, chargers and factory support, with your zone of Delhi reserved for you.</p>',
 ['<strong>E-rickshaw drivers</strong> running last-mile routes from metro stations.',
  '<strong>Fleet owners</strong> who rent e-rickshaws to drivers on daily shifts.',
  '<strong>Delivery riders</strong> working for food, grocery and parcel apps.',
  '<strong>Office commuters</strong> on electric scooters.',
  '<strong>E-rickshaw assemblers, mechanics and charging-point operators</strong> who need a reliable battery supplier.'],
 [['Metro last-mile e-rickshaw', 'full-day range and quick charging', ER],
  ['Fleet owner', 'reliable batteries in bulk, fewer replacements', ER + ', bulk orders'],
  ['Market e-loader', 'pulling power with heavy loads', ER60],
  ['Delivery rider', 'more km per charge', SC],
  ['Anyone switching from lead-acid', 'a matched lithium charger', 'Litpax lithium charger']],
 '<p>Delhi summers are extremely hot, and the city also sees heavy monsoon rain and winter dust. Lead-acid sets lose life fast in that heat. LiFePO₄ is a stable chemistry, sealed in an IP65 case, and rated for 4,000+ cycles at 80% DOD. For drivers running long shifts on metro routes, faster charging means more trips, and fewer replacements mean lower running costs over the years.</p>',
 ['Dwarka', 'Uttam Nagar', 'Janakpuri', 'Rohini', 'Narela', 'Karol Bagh', 'Chandni Chowk', 'Shahdara', 'Laxmi Nagar', 'Mayur Vihar', 'Saket', 'Najafgarh'],
 [['Can I get a lithium battery dealership in Delhi?', 'Yes. Litpax is appointing EV battery dealers in Delhi with an exclusive territory for a zone of the city. Apply with the form on this page.'],
  ['Which battery suits metro last-mile e-rickshaws?', 'Most drivers use 51.2V LiFePO₄ batteries in 105Ah or 150Ah; 60V packs suit e-rickshaws and loaders with a 60V controller.'],
  ['Do you supply batteries for delivery scooters?', 'Yes. Litpax makes 48V, 60V and 74V NMC scooter packs in multiple Ah options for commuters and delivery riders.']],
 desc='Start an EV lithium battery dealership in Delhi: exclusive territory, low investment, high margins. E-rickshaw and scooter batteries. Apply today.')

city('noida', 'Noida', 'Uttar Pradesh', '2',
 'Open a Litpax EV lithium battery dealership in Noida. Sell e-rickshaw and electric scooter batteries across Noida and Greater Noida with an exclusive territory.',
 '<p>Noida, in Gautam Buddh Nagar district of Uttar Pradesh, is a planned city next to Delhi and one of the main IT, media and manufacturing hubs of the National Capital Region. It is laid out in numbered sectors, with industrial areas, large housing societies and office parks, and continues into Greater Noida and the Yamuna Expressway region.</p>'
 '<p>Battery e-rickshaws are the usual way to get from metro stations to sectors, markets and housing societies, and they run on shared routes across the city. Electric scooters are widely used by IT staff, students and the delivery riders serving Noida\'s many residential societies.</p>'
 '<p>A Litpax dealer in Noida can serve the sectors, the industrial areas and the fast-growing parts of Greater Noida West.</p>',
 ['<strong>E-rickshaw drivers</strong> on metro-to-sector routes.',
  '<strong>Fleet owners</strong> renting e-rickshaws to drivers.',
  '<strong>Delivery riders</strong> serving housing societies.',
  '<strong>IT staff and students</strong> on electric scooters.',
  '<strong>Factories and shops</strong> that move goods on e-loaders.'],
 [['Metro-to-sector e-rickshaw', 'full-day range', ER],
  ['Industrial e-loader', 'pulling power with loads', ER60],
  ['Delivery rider', 'more km per charge', SC],
  ['Fleet owner', 'fewer replacements, bulk supply', ER + ', bulk orders']],
 '<p>Noida shares Delhi\'s very hot summers, monsoon rain and winter dust, and its sectors are spread out, so e-rickshaws cover long distances in a day. A lithium battery charges faster, keeps its voltage steady to the end of the shift and comes in a sealed IP65 case. Over its rated life it usually costs less per year than replacing lead-acid sets again and again.</p>',
 ['Sector 18', 'Sector 62', 'Botanical Garden', 'Greater Noida', 'Greater Noida West', 'Knowledge Park', 'Surajpur', 'Dadri', 'Dankaur', 'Jewar', 'Ghaziabad'],
 [['Is a Litpax dealership available in Noida?', 'Yes. Litpax is appointing EV battery dealers in Noida with an exclusive territory. Apply on this page to check availability.'],
  ['Can my territory include Greater Noida?', 'Territories are agreed when you sign up, so tell us which sectors and areas you want to cover.'],
  ['Which batteries sell best in Noida?', '51.2V LiFePO₄ e-rickshaw batteries and 48V or 60V scooter batteries for delivery riders and commuters.']],
 desc='Become an EV lithium battery dealer in Noida: exclusive territory, low investment, high margins. E-rickshaw and scooter batteries for NCR. Apply now.')

city('ghaziabad', 'Ghaziabad', 'Uttar Pradesh', '2',
 'Start a Litpax EV lithium battery dealership in Ghaziabad, the Gateway of Uttar Pradesh. Sell e-rickshaw and scooter batteries with an exclusive territory and high margins.',
 '<p>Ghaziabad lies on the eastern edge of Delhi and is often called the Gateway of Uttar Pradesh. It is a major industrial city, with areas such as Sahibabad and Loni, and a big residential city, with Indirapuram, Vaishali, Vasundhara and Raj Nagar Extension. It is linked to Delhi by the Metro and to Meerut by the Namo Bharat rapid rail line.</p>'
 '<p>Battery e-rickshaws are the main last-mile transport from metro and rail stations to colonies, markets and factories. Electric scooters are popular with daily commuters into Delhi and Noida and with delivery riders.</p>'
 '<p>A Litpax dealer in Ghaziabad can serve the city and towns along the routes towards Hapur, Modinagar and Muradnagar.</p>',
 ['<strong>E-rickshaw drivers</strong> on last-mile routes from metro and rail stations.',
  '<strong>Factories and traders</strong> in industrial areas who use e-loaders.',
  '<strong>Fleet owners</strong> renting e-rickshaws to drivers.',
  '<strong>Commuters</strong> riding electric scooters to Delhi and Noida.',
  '<strong>Battery shops</strong> in towns around Ghaziabad.'],
 [['Last-mile e-rickshaw', 'full-day range, quick charging', ER],
  ['Industrial e-loader', 'pulling power with goods', ER60],
  ['Scooter commuter', 'range for the daily run', SC],
  ['Nearby-town retailer', 'regular stock', 'mixed e-rickshaw and scooter batteries']],
 '<p>Ghaziabad has extreme summer heat, monsoon rain and dust around its industrial areas. Litpax LiFePO₄ batteries are stable in heat and sealed in IP65 cases, and they need no water top-ups. For drivers on busy station routes, faster charging and a steady voltage all day mean more trips, and the long rated life means far fewer replacements.</p>',
 ['Indirapuram', 'Vaishali', 'Kaushambi', 'Vasundhara', 'Raj Nagar Extension', 'Sahibabad', 'Crossings Republik', 'Loni', 'Dasna', 'Muradnagar', 'Modinagar', 'Hapur'],
 [['Can I get a lithium battery dealership in Ghaziabad?', 'Yes. Litpax is appointing EV battery dealers in Ghaziabad with an exclusive territory. Apply on this page.'],
  ['Can a Ghaziabad dealer sell e-loader batteries to factories?', 'Yes. 60V LiFePO₄ packs suit e-loaders with a 60V controller, and 51.2V packs suit most passenger e-rickshaws.'],
  ['Can I cover Indirapuram and Vaishali?', 'Yes, within the territory agreed when you sign up.']],
 desc='EV lithium battery dealership in Ghaziabad: exclusive territory, low investment, high margins. E-rickshaw, loader and scooter batteries. Apply now.')

if __name__ == '__main__':
    for c in C:
        assert len(c['seo_title']) <= 60 and c['seo_title'].endswith('| Litpax'), (c['slug'], len(c['seo_title']))
        assert 120 <= len(c['seo_desc']) <= 155, (c['slug'], len(c['seo_desc']))
    json.dump({'batch': 'cities-2026-w53', 'created': '2026-12-30', 'cities': C},
              open('/home/claude/lit/articles/cities-2026-w53.json', 'w'), ensure_ascii=False, indent=1)
    print(len(C), 'cities written')
