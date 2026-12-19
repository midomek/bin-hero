-- Bin Hero: "Why it matters" facts. Every fact comes from a Polish legal act and names it,
-- so a teacher can check it. Texts of the acts: https://isap.sejm.gov.pl (or api.sejm.gov.pl/eli).
-- No statistics are invented here: the numbers are the legal requirements written in these acts.
--
--   big    the large headline on the card
--   icon   drawing from main/icons.lua (or a bin key, drawn as a bin)
--   pl/en  the fact
--   src    the source, short form

local M = {}

M.FACTS = {
	{
		big = "4 + 1", bins = { "paper", "glass", "yellow", "bio" },
		pl = "Kolory koszy są w prawie: niebieski PAPIER, zielony SZKŁO, żółty METALE I TWORZYWA SZTUCZNE, brązowy BIO. Reszta to odpady zmieszane.",
		en = "Bin colours are set by law: blue PAPER, green GLASS, yellow METAL & PLASTIC, brown BIO. The rest is mixed waste.",
		src = "Rozporządzenie Ministra Klimatu i Środowiska z 10.05.2021, Dz.U. 2021 poz. 906, § 2",
	},
	{
		big = "", icon = "carton",
		pl = "Kartony po mleku i soku to opakowania wielomateriałowe. Przepis mówi wprost: zbiera się je razem z metalami i tworzywami, w żółtym koszu.",
		en = "Milk and juice cartons are multi-material packaging. The regulation says it plainly: they go with metal and plastic, in the yellow bin.",
		src = "Dz.U. 2021 poz. 906, § 2 ust. 4",
	},
	{
		big = "x2 - x4",
		pl = "Segregowanie to obowiązek każdego domu. Kto nie segreguje, płaci podwyższoną opłatę: od dwóch do czterech razy więcej.",
		en = "Sorting is required in every home. A home that does not sort pays a higher fee: two to four times the normal rate.",
		src = "Ustawa o utrzymaniu czystości i porządku w gminach, art. 5 ust. 1 pkt 3 i art. 6k ust. 3 (Dz.U. 2025 poz. 733)",
	},
	{
		big = "56%",
		pl = "Za rok 2026 każda gmina musi przygotować do ponownego użycia i recyklingu co najmniej 56% odpadów komunalnych (wagowo), a od 2035 roku 65%. Jeden zły przedmiot może zepsuć całą partię surowca.",
		en = "For 2026 every municipality must prepare at least 56% of municipal waste (by weight) for reuse and recycling, and 65% from 2035. One wrong item can spoil a whole batch.",
		src = "Ustawa o utrzymaniu czystości i porządku w gminach, art. 3b ust. 1 (Dz.U. 2025 poz. 733)",
	},
	{
		big = "", icon = "battery",
		pl = "Zużytych baterii nie wolno wrzucać do jednego pojemnika z innymi odpadami. Oddaj je do pojemnika w sklepie, szkole lub w PSZOK-u.",
		en = "Used batteries must not go in the same container as other waste. Use a collection box in a shop or school, or the drop-off point (PSZOK).",
		src = "Ustawa o bateriach i akumulatorach, art. 12 (Dz.U. 2025 poz. 809)",
	},
	{
		big = "25 cm",
		pl = "Elektroodpadów nie wolno wyrzucać z innymi śmieciami. Sklep z elektroniką o powierzchni co najmniej 400 m² musi za darmo przyjąć mały sprzęt (do 25 cm), bez kupowania nowego.",
		en = "E-waste must not go out with other rubbish. An electronics shop of at least 400 m² must take small devices (up to 25 cm) for free, without a purchase.",
		src = "Ustawa o zużytym sprzęcie elektrycznym i elektronicznym, art. 34 i art. 37 ust. 3 (Dz.U. 2024 poz. 573)",
	},
	{
		big = "PSZOK", icon = "pills",
		pl = "Każda gmina musi mieć punkt selektywnej zbiórki (PSZOK). Przyjmuje m.in. odpady niebezpieczne, przeterminowane leki i chemikalia, elektroodpady i baterie.",
		en = "Every municipality must run a drop-off point (PSZOK). It takes hazardous waste, expired medicine and chemicals, e-waste and batteries, among others.",
		src = "Ustawa o utrzymaniu czystości i porządku w gminach, art. 3 ust. 2 pkt 6 (Dz.U. 2025 poz. 733)",
	},
}

return M
