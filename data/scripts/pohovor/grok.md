<!-- Pohovor pack · model: Grok · style: pohovor_manga
Room (overrides the play's own set description): zasedačka na vesmírné stanici na oběžné dráze (Země v okně, magnetické fixy, beztížné kapky vody); manga.
Cast: Marek = neúspěšný (Olinova podoba), Tomáš = úspěšný. Olin (Ol1n): 46, short blond hair, full beard, looks under 40; the unsuccessful candidate. Same look in every story of the pack.
Text: the model's play as written; only out-of-play notes to Olin cut and real company names replaced. -->

# Dva kandidáti, jedna tabule

Scénář: „Dva kandidáti, jedna tabule“
Prostředí Malá zasedačka. Uprostřed velký whiteboard. U stolu sedí tři lidé:
	•	AI Lead (muž, 40, klidný, trochu unavený, „žába na prameni“)
	•	Platform Lead (žena, pragmatická)
	•	Engineering Manager (mladší, zvědavý)
Dveře. Za nimi čekají dva kandidáti. Jeden se jmenuje TOMÁŠ (úspěšný). Druhý se jmenuje MAREK (neúspěšný – ty).
Osvětlení: když mluví jeden, druhý stojí v polostínu a jen naslouchá. Střídají se.

1. scéna – Vstup
AI Lead: (pohled na papíry) Máme 40 minut. Case study jste oba dostali. Chceme vidět, jak přemýšlíte. Kdo začne?
Marek (rychle vstane, už má v ruce fixu): Já. Mám připravenou prezentaci.
Tomáš (klidně, ještě sedí): Já bych nejdřív rád pochopil, kde jste teď. Ale klidně ať začne Marek.
(Marek jde k tabuli. Tomáš zůstává sedět a jen pozoruje.)

2. scéna – Marek (špatně)
Marek (už píše na tabuli velké nadpisy: „Software Factory“, „Agent Orchestration“, „Governance Layer“…): Takže software factory pro mě není pipeline. Je to protokol, jak spolu agenti mluví, jak sdílí kontext a jak se předává ownership. Tady je moje architektura…
(kreslí velké diagramy, mluví rychle)
Senior engineer, co nevěří agentům – to je klasika. Já bych ho přesvědčil tím, že mu ukážu evals a audit trail. Early adopter, co generuje obří PR – tomu bych dal guardrails. Non-engineer, co si postavil recon tool na laptopu – tomu bych dal guarded path…
(AI Lead se podívá na hodinky. Marek si toho nevšimne.)
AI Lead (tiše): Máme jen 40 minut.
Marek (bez zastavení): Jasně, jen ještě rychle governance… Když agent napíše kód, autor je pořád člověk, který to schválil. Audit trail musí být…
Platform Lead: Co už u nás teď běží?
Marek (na chvíli se zarazí, pak pokračuje): To nevím, ale obecně je potřeba… (a zase kreslí)
Engineering Manager: Jak bys přistoupil k tomu, že polovina týmu agenty používá a polovina ne?
Marek: Musí se sjednotit setup. Sdílené prompty, společné evals… (mluví dál, tabule se plní)
(Po 18 minutách)
AI Lead: Děkujeme. Tomáši?

3. scéna – Tomáš (správně)
Tomáš (vstane, k tabuli jde pomalu, fixu zatím nebere): Než začnu cokoliv kreslit… můžu se vás na tři věci zeptat?
AI Lead (přikývne, trochu překvapeně): Ano.
Tomáš:
	1	Co už z té „factory“ reálně běží? I když je to jen pár skriptů nebo interní bot.
	2	Která z těch bolestí, co jste napsali v case study, vás teď bolí nejvíc?
	3	A co by se stalo, kdybychom za 90 dní nedodali skoro nic viditelného pro inženýry – jen infrastrukturu?
(Ticho. AI Lead se podívá na Platform Lead.)
AI Lead: Momentálně máme… (mluví 2–3 minuty o tom, co mají. Tomáš si zapisuje na okraj tabule)
Tomáš: Díky. Takže největší bolest je teď ten senior na trading platformě a absence audit trailu. A non-engineering lidi už začínají stavět věci mimo dohled.
(teprve teď bere fixu)
Já bych první tři měsíce nepostavil „factory“. Postavil bych jen jednu úzkou věc: Sandboxovaný agent, který smí sahat jen na jeden konkrétní repozitář, všechno loguje, a výstup musí projít lidským review s explicitním „já jsem to četl“.
(kreslí velmi malý, jednoduchý diagram – jen 4 boxy)
Tady je, proč to řeší ty dvě největší bolesti… (mluví 4 minuty, pak se zastaví)
Chcete, abych šel hlouběji do evals, nebo do toho, jak bych přesvědčil toho seniora, nebo do non-engineer path?
Platform Lead: Jak bys přesvědčil seniora, co nechce?
Tomáš: Nejdřív bych s ním strávil dva dny. Nechal bych ho, ať mi ukáže tři místa, kde mu agenti naposledy rozbili invarianty. Pak bych ty samé scénáře pustil přes můj sandbox a ukázal mu diff + eval score. Až když uvidí, že to umí chytit to, co on chytá, teprve bych mu nabídl, ať to zkusí na jednom malém ticketu. Žádný mandate. Jen důkaz.
(AI Lead pomalu přikývne.)

4. scéna – Střídání (kontrast)
Marek (znovu u tabule, už nervózní): Já bych to stejně postavil šíř. Protože adopce musí jít napříč… Když jste zmínili legal a HR, tak já mám příklad ze své firmy – servisák si teď sám generuje skripty a…
AI Lead (přeruší): A jak to řešíte u vás s compliance?
Marek: No… zatím nijak oficiálně, ale ten princip je stejný…
Tomáš (když přijde řada): Když jste zmínili legal a HR – jak to teď u vás vypadá? Mají už nějaké AI nástroje, nebo je to zatím divoký západ? A kdo je u vás ten člověk, který by musel říct „ano, tohle smí jít do produkce“?
(AI Lead a Platform Lead se dívají na sebe a začínají mluvit. Tomáš jen poslouchá a občas se doptá.)

5. scéna – Konec
AI Lead: Čas. Děkujeme oběma.
(Krátká porada u stolu. Pak vstane.)
AI Lead: Máme rozhodnutí.
Marek – jsi technicky silný, máš vizi, umíš stavět. Ale dnes jsi k nám přišel s hotovou odpovědí. My jsme ti dali case study, abychom viděli, jak přemýšlíš s námi, ne za nás.
Tomáši – ty jsi nejdřív přišel o mapu. Pak jsi navrhl malou věc, která bolí právě teď. A pořád jsi nechával prostor, abychom tě mohli opravit.
Vítěz je Tomáš.
(Světla pomalu zhasínají. Marek stojí u tabule plné diagramů. Tomáš sedí a má na tabuli jen čtyři boxy a spoustu poznámek z jejich odpovědí.)
