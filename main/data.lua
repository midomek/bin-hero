-- Bin Hero: waste sorting rules data.
--
-- Source of the rules: the Polish national segregation system. The bin colours and fractions are
-- set by the regulation of the Minister of Climate and Environment of 10 May 2021 (Dz.U. 2021
-- poz. 906), which replaced the 2016 regulation (Dz.U. 2017 poz. 19) on 1 July 2021. Which item
-- goes where in detail comes from public municipal guides that follow it. Written fresh for
-- Cosmo Hacks 2026.
--
-- Some details differ between municipalities (for example tissues or crisp packets).
-- The game uses the most common national rule and the guide screen says to check local rules.
--
-- Item fields:
--   id     unique key
--   pl/en  name shown on the card
--   bin    correct target (see BINS)
--   icon   key of the drawing in main/icons.lua
--   trap   true if people often get it wrong
--   looks  for traps: the bin people wrongly pick
--   why    one-line reason {pl=..., en=...}

local M = {}

M.ORDER = { "paper", "yellow", "glass", "bio", "mixed", "pszok" }

M.BINS = {
	paper = {
		short_pl = "PAPIER", short_en = "PAPER",
		color = "1f5fbf", lid = "174a96", text = "ffffff", icon = "sheet",
		pl = "PAPIER", en = "PAPER",
		hint_pl = "Czysty papier i tektura", hint_en = "Clean paper and cardboard",
	},
	yellow = {
		short_pl = "TWORZYWA", short_en = "PLASTIC/METAL",
		color = "f2c230", lid = "c99a0e", text = "2a2a2a", icon = "bottle_pet",
		pl = "METALE I TWORZYWA", en = "METAL & PLASTIC",
		hint_pl = "Opakowania z plastiku i metalu, kartony po napojach",
		hint_en = "Plastic and metal packaging, drink cartons",
	},
	glass = {
		short_pl = "SZKŁO", short_en = "GLASS",
		color = "1e8a46", lid = "156834", text = "ffffff", icon = "jar",
		pl = "SZKŁO", en = "GLASS",
		hint_pl = "Szklane butelki i słoiki (opakowania)", hint_en = "Glass bottles and jars (packaging only)",
	},
	bio = {
		short_pl = "BIO", short_en = "BIO",
		color = "7a4a24", lid = "5b3617", text = "ffffff", icon = "apple_full",
		pl = "BIO", en = "BIO",
		hint_pl = "Resztki roślinne z kuchni i ogrodu", hint_en = "Plant scraps from kitchen and garden",
	},
	mixed = {
		short_pl = "ZMIESZANE", short_en = "MIXED",
		color = "2b2d31", lid = "141518", text = "ffffff", icon = "bag",
		pl = "ZMIESZANE", en = "MIXED",
		hint_pl = "Wszystko, czego nie da się odzyskać", hint_en = "Everything that cannot be recycled",
	},
	pszok = {
		short_pl = "PSZOK", short_en = "DROP-OFF",
		color = "c62e2e", lid = "8f1d1d", text = "ffffff", icon = "battery",
		pl = "PSZOK / SKLEP", en = "DROP-OFF",
		hint_pl = "Odpady niebezpieczne i elektro: PSZOK, sklep, apteka",
		hint_en = "Hazardous and electronic waste: drop-off point, shop, pharmacy",
	},
}

local function item(id, pl, en, bin, icon, why_pl, why_en, trap, looks)
	return { id = id, pl = pl, en = en, bin = bin, icon = icon, trap = trap or false, looks = looks,
		why = { pl = why_pl, en = why_en } }
end

M.ITEMS = {
	-- PAPER (blue)
	item("newspaper", "gazeta", "newspaper", "paper", "newspaper",
		"Gazety i czasopisma to czysty papier.", "Newspapers and magazines are clean paper."),
	item("cardboard", "karton z paczki", "parcel box", "paper", "box",
		"Tektura idzie do papieru. Złóż ją na płasko.", "Cardboard goes to paper. Flatten it first."),
	item("notebook", "zeszyt", "notebook", "paper", "notebook",
		"Zeszyt to papier (zdejmij folię i spiralę).", "A notebook is paper (remove foil and spiral)."),
	item("paperbag", "papierowa torba", "paper bag", "paper", "paperbag",
		"Papierowe torby to makulatura.", "Paper bags are recyclable paper."),
	item("a4", "kartka A4", "sheet of paper", "paper", "sheet",
		"Kartki i wydruki to czysty papier.", "Sheets and printouts are clean paper."),
	item("eggbox", "wytłaczanka po jajkach", "egg box", "paper", "eggbox",
		"Wytłaczanka jest z masy papierowej.", "An egg box is made of paper pulp."),
	item("flyer", "ulotka", "flyer", "paper", "flyer",
		"Ulotki to papier.", "Flyers are paper."),

	-- traps that look like paper
	item("receipt", "paragon", "receipt", "mixed", "receipt",
		"Paragon to papier termiczny z chemikaliami. Psuje makulaturę.",
		"A receipt is thermal paper with chemicals. It spoils recycled paper.", true, "paper"),
	item("pizzabox", "tłusty karton po pizzy", "greasy pizza box", "mixed", "pizza",
		"Tłuszcz niszczy makulaturę. Tłusty karton to zmieszane.",
		"Grease ruins paper recycling. A greasy box is mixed waste.", true, "paper"),
	item("tissue", "zużyta chusteczka", "used tissue", "mixed", "tissue",
		"Brudne chusteczki nie nadają się do recyklingu.",
		"Used tissues cannot be recycled.", true, "paper"),
	item("milkcarton", "karton po mleku", "milk carton", "yellow", "carton",
		"Karton po mleku ma warstwy plastiku i aluminium. Żółty!",
		"A milk carton has plastic and aluminium layers. Yellow bin!", true, "paper"),
	item("juicecarton", "karton po soku", "juice carton", "yellow", "carton_juice",
		"Kartony po napojach idą do metali i tworzyw.",
		"Drink cartons go with metal and plastic.", true, "paper"),
	item("photo", "zdjęcie", "photo print", "mixed", "photo",
		"Papier fotograficzny jest powlekany chemicznie.",
		"Photo paper is chemically coated.", true, "paper"),
	item("wallpaper", "tapeta", "wallpaper", "mixed", "wallpaper",
		"Tapeta ma klej i powłoki. To zmieszane.",
		"Wallpaper has glue and coatings. It is mixed waste.", true, "paper"),

	-- METAL & PLASTIC (yellow)
	item("petbottle", "plastikowa butelka", "plastic bottle", "yellow", "bottle_pet",
		"Butelki PET zgnieć i wrzuć do żółtego.", "Squash PET bottles and put them in yellow."),
	item("can", "puszka po napoju", "drink can", "yellow", "can",
		"Puszki aluminiowe to metal.", "Aluminium cans are metal."),
	item("tin", "puszka po konserwie", "food tin", "yellow", "tin",
		"Puszki stalowe to metal.", "Steel tins are metal."),
	item("yogurt", "kubek po jogurcie", "yogurt pot", "yellow", "yogurt",
		"Plastikowe opakowania po żywności to tworzywa.", "Plastic food packaging goes to yellow."),
	item("plasticbag", "foliowa reklamówka", "plastic bag", "yellow", "plasticbag",
		"Torebki i folie to tworzywa sztuczne.", "Plastic bags and film are plastic."),
	item("cap", "plastikowa nakrętka", "bottle cap", "yellow", "cap",
		"Nakrętki to tworzywa sztuczne.", "Caps are plastic."),
	item("shampoo", "butelka po szamponie", "shampoo bottle", "yellow", "shampoo",
		"Opakowania po kosmetykach to tworzywa.", "Cosmetics bottles are plastic packaging."),
	item("foil", "folia aluminiowa", "aluminium foil", "yellow", "foil",
		"Folia aluminiowa to metal.", "Aluminium foil is metal."),
	item("jarlid", "metalowa zakrętka od słoika", "metal jar lid", "yellow", "lid",
		"Zakrętkę odkręć: metal do żółtego, słoik do zielonego.",
		"Unscrew it: the metal lid goes to yellow, the jar to green.", true, "glass"),

	-- traps that look like plastic or metal
	item("toothbrush", "szczoteczka do zębów", "toothbrush", "mixed", "toothbrush",
		"To plastik, ale nie opakowanie. Zmieszane.",
		"It is plastic, but not packaging. Mixed waste.", true, "yellow"),
	item("pen", "długopis", "ballpoint pen", "mixed", "pen",
		"Długopis to plastik, metal i tusz razem. Zmieszane.",
		"A pen mixes plastic, metal and ink. Mixed waste.", true, "yellow"),
	item("oilbottle", "butelka po oleju silnikowym", "motor oil bottle", "pszok", "oilbottle",
		"Resztki oleju są niebezpieczne. Do PSZOK-u.",
		"Oil leftovers are hazardous. Take it to a drop-off point.", true, "yellow"),
	item("paintcan", "puszka z resztką farby", "paint tin with paint", "pszok", "paintcan",
		"Farba to odpad niebezpieczny. Do PSZOK-u.",
		"Paint is hazardous waste. Take it to a drop-off point.", true, "yellow"),
	item("sponge", "gąbka do naczyń", "kitchen sponge", "mixed", "sponge",
		"Zużyta gąbka nie jest opakowaniem. Zmieszane.",
		"A used sponge is not packaging. Mixed waste.", true, "yellow"),

	-- GLASS (green)
	item("glassbottle", "szklana butelka", "glass bottle", "glass", "bottle_glass",
		"Szklane butelki to szkło opakowaniowe.", "Glass bottles are packaging glass."),
	item("jar", "słoik", "glass jar", "glass", "jar",
		"Pusty słoik bez zakrętki do zielonego.", "An empty jar without the lid goes to green."),
	item("perfume", "flakon po perfumach", "perfume bottle", "glass", "perfume",
		"Szklany flakon to opakowanie. Zielony.", "A glass perfume bottle is packaging. Green."),

	-- traps that look like glass
	item("drinkglass", "szklanka", "drinking glass", "mixed", "drinkglass",
		"Szkło stołowe topi się w innej temperaturze niż butelki. Zmieszane.",
		"Tableware glass melts at a different temperature than bottles. Mixed.", true, "glass"),
	item("mirror", "lusterko", "small mirror", "mixed", "mirror",
		"Lustro ma warstwę metalu. Zmieszane (duże lustro: PSZOK).",
		"A mirror has a metal layer. Mixed (big mirrors: drop-off point).", true, "glass"),
	item("mug", "kubek ceramiczny", "ceramic mug", "mixed", "mug",
		"Ceramika to nie szkło. Jeden kawałek psuje całą partię szkła.",
		"Ceramics are not glass. One piece can spoil a whole glass batch.", true, "glass"),
	item("bulb", "żarówka LED", "LED bulb", "pszok", "bulb",
		"Żarówki LED i świetlówki to elektroodpad: sklep lub PSZOK.",
		"LED and fluorescent bulbs are e-waste: shop or drop-off point.", true, "glass"),
	item("pane", "szyba z okna", "window pane", "pszok", "pane",
		"Szyba to nie opakowanie. Oddaj ją do PSZOK-u.",
		"A window pane is not packaging. Take it to a drop-off point.", true, "glass"),
	item("bakingdish", "naczynie żaroodporne", "oven dish", "mixed", "dish",
		"Szkło żaroodporne nie topi się z butelkami. Zmieszane.",
		"Heat-proof glass does not melt with bottles. Mixed.", true, "glass"),
	item("thermometer", "termometr rtęciowy", "mercury thermometer", "pszok", "thermometer",
		"Rtęć jest trująca. Do PSZOK-u.", "Mercury is toxic. Take it to a drop-off point.", true, "glass"),

	-- BIO (brown)
	item("banana", "skórka od banana", "banana peel", "bio", "banana",
		"Skórki owoców to bioodpady.", "Fruit peels are bio waste."),
	item("apple", "ogryzek", "apple core", "bio", "apple",
		"Resztki owoców to bioodpady.", "Fruit scraps are bio waste."),
	item("peels", "obierki z ziemniaków", "potato peels", "bio", "peels",
		"Obierki warzyw to bioodpady.", "Vegetable peels are bio waste."),
	item("coffee", "fusy z kawy", "coffee grounds", "bio", "coffee",
		"Fusy z kawy i herbaty to bio.", "Coffee and tea grounds are bio."),
	item("flowers", "zwiędłe kwiaty", "wilted flowers", "bio", "flowers",
		"Cięte kwiaty to bioodpady.", "Cut flowers are bio waste."),
	item("leaves", "liście", "leaves", "bio", "leaf",
		"Liście i trawa to odpady zielone.", "Leaves and grass are green waste."),

	-- traps that look like bio
	item("bones", "kości z kurczaka", "chicken bones", "mixed", "bone",
		"Mięso i kości nie idą do bio. Zmieszane.",
		"Meat and bones do not go in bio. Mixed waste.", true, "bio"),
	item("litter", "żwirek dla kota", "cat litter", "mixed", "litter",
		"Odchody zwierząt to zmieszane.", "Animal droppings are mixed waste.", true, "bio"),
	item("butt", "niedopałek", "cigarette butt", "mixed", "butt",
		"Filtr papierosa to plastik z toksynami. Zmieszane.",
		"A cigarette filter is plastic full of toxins. Mixed.", true, "bio"),

	-- DROP-OFF (special)
	item("battery", "bateria", "battery", "pszok", "battery",
		"Baterie mają metale ciężkie: pojemnik w sklepie lub PSZOK.",
		"Batteries contain heavy metals: shop collection box or drop-off point.", true, "mixed"),
	item("phone", "stary telefon", "old phone", "pszok", "phone",
		"Elektroodpad: sklep z elektroniką lub PSZOK.",
		"E-waste: electronics shop or drop-off point.", true, "mixed"),
	item("pills", "przeterminowane leki", "expired medicine", "pszok", "pills",
		"Leki oddaj do pojemnika w aptece.", "Return medicine to the pharmacy collection box.", true, "mixed"),

	-- MIXED (black)
	item("diaper", "pielucha", "diaper", "mixed", "diaper",
		"Pieluchy to odpady zmieszane.", "Diapers are mixed waste."),

	-- added with the level packs (school, bathroom, garage)
	item("gum", "guma do żucia", "chewing gum", "mixed", "gum",
		"Guma do żucia to syntetyczny kauczuk, nie jedzenie. Zmieszane.",
		"Chewing gum is synthetic rubber, not food. Mixed waste.", true, "bio"),
	item("calculator", "zepsuty kalkulator", "broken calculator", "pszok", "calculator",
		"Kalkulator to elektroodpad (ma baterię i układy). Sklep lub PSZOK.",
		"A calculator is e-waste (battery and circuits). Shop or drop-off point.", true, "mixed"),
	item("toothpaste", "pusta tubka po paście", "empty toothpaste tube", "yellow", "toothpaste",
		"Tubka to opakowanie z tworzywa. Żółty.",
		"A tube is plastic packaging. Yellow bin.", true, "mixed"),
	item("cottonbuds", "patyczki higieniczne", "cotton buds", "mixed", "cottonbuds",
		"Zużyte patyczki to odpady higieniczne. Zmieszane.",
		"Used cotton buds are hygiene waste. Mixed."),
	item("cable", "kabel od ładowarki", "charger cable", "pszok", "cable",
		"Kable i ładowarki to elektroodpad. Sklep z elektroniką lub PSZOK.",
		"Cables and chargers are e-waste. Electronics shop or drop-off point.", true, "mixed"),
}

-- Rooms: each level pack draws items from one room of the house or school.
M.ROOMS = {
	kitchen = { pl = "KUCHNIA", en = "KITCHEN", icon = "mug", color = "f2c230" },
	school = { pl = "SZKOŁA", en = "SCHOOL", icon = "notebook", color = "1f5fbf" },
	bathroom = { pl = "ŁAZIENKA", en = "BATHROOM", icon = "shampoo", color = "26a69a" },
	garage = { pl = "GARAŻ I OGRÓD", en = "GARAGE & GARDEN", icon = "paintcan", color = "7a4a24" },
}

local ROOM_OF = {
	kitchen = { "paperbag", "eggbox", "pizzabox", "milkcarton", "tin", "yogurt", "plasticbag", "jarlid", "sponge",
		"glassbottle", "jar", "drinkglass", "mug", "bakingdish", "peels", "coffee", "bones" },
	school = { "newspaper", "notebook", "a4", "flyer", "receipt", "juicecarton", "photo", "petbottle", "can", "cap",
		"foil", "pen", "banana", "apple", "gum", "calculator" },
	bathroom = { "tissue", "shampoo", "toothbrush", "perfume", "mirror", "thermometer", "pills", "diaper",
		"toothpaste", "cottonbuds" },
	garage = { "cardboard", "wallpaper", "oilbottle", "paintcan", "bulb", "pane", "flowers", "leaves", "litter",
		"butt", "battery", "phone", "cable" },
}

M.BY_ID = {}
for _, it in ipairs(M.ITEMS) do
	M.BY_ID[it.id] = it
end
for room, ids in pairs(ROOM_OF) do
	for _, id in ipairs(ids) do
		assert(M.BY_ID[id], "unknown item in ROOM_OF: " .. id)
		M.BY_ID[id].room = room
	end
end
for _, it in ipairs(M.ITEMS) do
	assert(it.room, "item without a room: " .. it.id)
end

-- Levels: four rooms, then a boss wave made only of traps from every room.
--   n      items in the level
--   speed  fall speed at the start (pixels per second)
--   maxn   items on screen at the same time
M.LEVELS = {
	{ id = "kitchen", room = "kitchen", n = 15, speed = 80, maxn = 2 },
	{ id = "school", room = "school", n = 15, speed = 95, maxn = 3 },
	{ id = "bathroom", room = "bathroom", n = 15, speed = 105, maxn = 3 },
	{ id = "garage", room = "garage", n = 15, speed = 115, maxn = 3 },
	{ id = "boss", room = nil, traps_only = true, n = 20, speed = 125, maxn = 4, boss = true },
}

-- Stars for a level (3 hearts, so a finished level has 0-2 mistakes):
-- 3 stars = no mistakes, 2 stars = one mistake, 1 star = finished.
function M.stars_for(finished, mistakes)
	if not finished then return 0 end
	if mistakes == 0 then return 3 end
	if mistakes == 1 then return 2 end
	return 1
end

return M
