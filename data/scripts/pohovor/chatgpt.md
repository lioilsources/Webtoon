<!-- Pohovor pack · model: ChatGPT · style: pohovor_lada
Room (overrides the play's own set description): zasedačka v české kancelářské budově (panelák/úřad, kytky v oknech, kachlová kamna v rohu, výhled na zasněženou vesnici); lidová ilustrace Josefa Lady.
Cast: Olin = neúspěšný, Adam = úspěšný. Olin (Ol1n): 46, short blond hair, full beard, looks under 40; the unsuccessful candidate. Same look in every story of the pack.
Text: the model's play as written; only out-of-play notes to Olin cut and real company names replaced. -->

# Dva kandidáti, jedna židle

DVA KANDIDÁTI, JEDNA ŽIDLE

Divadelní hra v pěti dějstvích o AI, egu a umění naslouchat.

Postavy

* OLIN – neúspěšný kandidát. Zkušený inženýr, nadšenec do AI, rychlý myslitel, vlastní řešení, občas netrpělivý. Věří, že dobrý nápad se prosadí svou kvalitou.
* ADAM – úspěšný kandidát. Stejně technicky schopný, ale dokáže pracovat s lidmi, prioritami a nejistotou.
* AI ARCHITEKT – člen komise, technická autorita, trochu teritoriální.
* CTO – člen komise, zajímá ho výsledek pro firmu.
* HR DIRECTOR – členka komise, sleduje komunikaci a adopci změny.
* MODERÁTOR – hlídá čas.

Prostor: Moderní zasedací místnost. Velký whiteboard, projektor, notebooky, skleněné stěny. Na stole voda a nedotčené občerstvení.

Olin a Adam se nikdy nepotkají. Vystupují střídavě před stejnou komisí. Komise pokaždé pokládá stejné otázky.

PROLOG: PŘEDSTAVENÍ

Na scéně stojí dva řečnické pulty. Olin vlevo, Adam vpravo.

MODERÁTOR: Máme před sebou dva kandidáty na pozici AI Engineer. Jejich úkolem bylo navrhnout software factory pro regulovanou tradingovou firmu. Oba dostali stejné zadání. Oba měli čtyři hodiny na přípravu. Oba postavili funkční prototyp.

CTO: Tak se podívejme, co nám předvedou.

Zhasne světlo. Rozsvítí se Olin.

I. DĚJSTVÍ: VIZE

CTO: Olíne, začněme jednoduše. Co pro vás znamená software factory?

OLIN: Software factory je podle mě prostředí, kde agenti spolupracují na vývoji softwaru. Máme planner, implementera, review agenta, evaluaci, kontextové úložiště, orchestraci. Já jsem to pojal jako komplexní systém. Ukážu vám architekturu.

Otočí se k whiteboardu. Začne kreslit. Přibývají šipky, boxy, názvy agentů.

AI ARCHITEKT: A proč právě takhle?

OLIN: Protože současné nástroje mají několik zásadních omezení. Kontext se ztrácí, agenti neumí dlouhodobě plánovat, review není nezávislé, bezpečnost je nedostatečná. Tohle všechno lze řešit.

CTO: A co byste řešil jako první?

OLIN: To je právě ono, ono to všechno souvisí. Bez orchestrátoru nemáte kontext, bez kontextu nemáte kvalitní review, bez review nemáte důvěru…

CTO: Rozumím. Adame?

Rozsvítí se pravá strana.

ADAM: Pro mě je software factory především bezpečný a opakovatelný způsob, jak dostat změnu od zadání až do produkce. Agent může napsat kód, připravit testy a navrhnout pull request. Člověk ale zůstává vlastníkem změny.

CTO: Co byste řešil jako první?

ADAM: Nejdřív bych si ověřil, kde dnes vzniká největší bolest. Z předloženého zadání vidím tři kandidáty: nekontrolované PR od early adopters, ztrátu kontextu u dlouhých úloh a bezpečnostní rizika agentů. Nezačínal bych vším najednou.

AI ARCHITEKT: Takže byste nestavěl orchestrátor?

ADAM: Možná ano, ale až ve chvíli, kdy budeme vědět, jaký problém má řešit. Nechci zavádět další infrastrukturu jen proto, že je technicky zajímavá.

Krátké ticho.

CTO: Dobře. Pokračujme.

OLINOVA CHYBA č. 1

Vlastní architektura před prioritami.

Olin předvádí šíři svého technického myšlení. Adam nejdřív definuje výsledek a vybírá priority.

II. DĚJSTVÍ: LIDÉ

HR DIRECTOR: V zadání máme sedm různých uživatelů. Skeptického seniorního inženýra, nadšeného early adoptera, team leada, platform inženýra, compliance a další. Jak je získáte na svou stranu?

OLIN: To je podle mě především otázka otevřené komunikace. Tým se nesmí bát zeptat, když něco nejde. Musí existovat sdílení know-how a transparentnost.

HR DIRECTOR: A co když seniorní inženýr nechce AI používat?

OLIN: Tak ho nemůžete nutit. Musí vidět přínos. Já mám třeba servisáka, který teď sám vajbí. Není to programátor, ale s AI si dokáže vytvořit nástroje, které potřebuje.

HR DIRECTOR: To je zajímavé. Jak byste podobnou zkušenost přenesl do prostředí legal nebo HR?

OLIN: Právě tak, že jim umožníte používat AI. Nesmíte jim stavět překážky.

HR DIRECTOR: A jak zajistíte, aby nevznikaly nekontrolované aplikace s přístupem k citlivým datům?

OLIN: Tak samozřejmě bezpečnost. Ale nesmíme adopci zabít byrokracií.

Olin se vrací k whiteboardu a kreslí další komponentu.

AI ARCHITEKT: Adame?

ADAM: Nezačal bych školením všech zaměstnanců. Nejdřív bych zjistil, co konkrétně potřebují dělat.

HR DIRECTOR: Jak?

ADAM: Udělal bych rozhovory s několika lidmi z engineeringu, legal a operations. U každého bych hledal konkrétní úlohu, její riziko a současný způsob práce.

HR DIRECTOR: A co ten skeptický seniorní inženýr?

ADAM: Neříkal bych mu, že musí používat AI. Zeptal bych se ho, co mu na agentickém kódu vadí. Pokud je problém v tom, že review zabere víc času než napsání kódu, nabídnu mu experiment: nezávislé testy, menší PR, měření času review. Když to nepomůže, nebudu tvrdit, že jsme uspěli.

HR DIRECTOR: A lidé mimo engineering?

ADAM: Ti potřebují jinou vstupní cestu. Například schválené šablony, omezené datové zdroje, sandbox a jednoduché schvalování. Nechci z každého analytika dělat programátora ani bezpečnostního experta.

HR DIRECTOR: To zní rozumně.

ADAM: A ještě bych se jich zeptal, co už si sami postavili. Nechci jim přinášet řešení problému, který už vyřešili lépe.

Olin se nepatrně zamračí.

OLINOVA CHYBA č. 2

Odpovídání argumentem místo zkoumání problému.

Olin má pravdu, že adopce musí být dobrovolná. Ale přeskočí zjišťování konkrétních překážek.

Adam nejprve zjišťuje, co lidi brzdí, a teprve potom navrhuje intervenci.

III. DĚJSTVÍ: KONFRONTACE S AI ARCHITEKTEM

AI architekt vstává a jde k whiteboardu.

AI ARCHITEKT: My už máme nějaké vlastní experimenty. Máme několik agentických workflow a určitou představu o cílové architektuře.

OLIN: Jasně. Ale právě proto je důležité mít centrální orchestrace. Pokud každý tým používá něco jiného, vzniká chaos.

AI ARCHITEKT: To ale není úplně tak. My už jsme některé věci standardizovali.

OLIN: Ano, ale standardizace sama o sobě neřeší problém. Potřebujete skutečně funkční systém.

AI ARCHITEKT: A proč si myslíte, že to, co máme, nefunguje?

OLIN: To neříkám. Jen říkám, že…

AI ARCHITEKT: Ale vy jste to ještě neviděl.

OLIN: To je pravda, ale z principu…

CTO: Pojďme dál.

Olin ustoupí. Adam přistoupí k whiteboardu.

AI ARCHITEKT: My už máme nějaké vlastní experimenty. Máme několik agentických workflow a určitou představu o cílové architektuře.

ADAM: Výborně. Můžete mi ukázat, co už máte v produkci a co je zatím experiment?

AI ARCHITEKT: Něco máme v CI, něco běží lokálně. Zkoušíme různé modely a nástroje.

ADAM: A kde vidíte největší problém?

AI ARCHITEKT: Konzistence. Každý si to dělá trochu jinak. A nemáme dostatečnou kontrolu nad tím, co agenti skutečně provedli.

ADAM: Rozumím. Takže možná nepotřebujete další agentický framework, ale společnou provozní vrstvu a standardy pro audit a evaluaci?

AI ARCHITEKT: Přesně. To je jeden z našich směrů.

ADAM: To bych rád pochopil podrobněji. Které části už fungují a které byste chtěli změnit?

AI ARCHITEKT: To vám můžeme ukázat.

ADAM: Skvělé. Pak můžeme porovnat váš směr s mým prototypem a najít, kde se doplňujeme.

AI architekt se poprvé usměje.

OLINOVA CHYBA č. 3

Vstoupit do cizího prostředí jako jeho opravář.

Olin předpokládá, co je potřeba, aniž zná existující řešení.

Adam neustupuje ze své odbornosti. Ale nejprve uzná práci ostatních a zjistí její limity.

IV. DĚJSTVÍ: PROTOTYP

MODERÁTOR: Přejdeme k prototypu. Ukažte nám, co jste vytvořili.

Olin se okamžitě chopí notebooku.

OLIN: Tady mám kompletní workflow. Planner rozdělí úlohu, implementer vytvoří kód, reviewer provede kontrolu. Je tu persistentní kontext, evaluace, konfigurace modelů. Všechno jsem postavil pomocí Claude.

AI ARCHITEKT: Jak jste ověřoval kvalitu výstupu?

OLIN: Máme testy, review agenta, kontrolu výsledků.

AI ARCHITEKT: A reviewer je nezávislý na implementerovi?

OLIN: Ano, je to jiná role.

AI ARCHITEKT: Ale používá stejný model a stejné instrukce?

OLIN: To můžeme upravit.

CTO: Co byste v prvních devadesáti dnech nasadil?

OLIN: V podstatě celý systém bych postupně rozšířil…

CTO: A co byste zatím nedělal?

OLIN: To je těžké říct. Všechno má nějakou hodnotu.

Olin pokračuje v demonstraci. Na projekci přibývají další komponenty.

Adam zapne svůj notebook.

ADAM: Já jsem záměrně postavil jen jednu úzkou část. Workflow, které vezme úlohu, provede změnu v testovacím repozitáři a připraví pull request s doloženými výsledky.

AI ARCHITEKT: Proč tak malý rozsah?

ADAM: Protože jsem chtěl ověřit jednu konkrétní hypotézu: zda dokážeme agentovi svěřit implementaci a přitom neztratit kontrolu nad výsledkem.

AI ARCHITEKT: Co je na tom nejrizikovější?

ADAM: To, že agent může vytvořit přesvědčivý výsledek, který je chybný. Proto mám nezávislé testy, omezené oprávnění a lidské schválení. A samozřejmě zatím žádné automatické nasazení do produkce.

CTO: Co jste nechal mimo?

ADAM: Automatickou orchestraci více týmů, univerzální agentický framework a přístup k produkčním datům. Pro první experiment to není nutné.

AI ARCHITEKT: A co jste se naučil?

ADAM: Že největší problém nebylo napsat kód. Bylo obtížnější určit, jak ověřit, že výsledek skutečně splňuje zadání, a jak předat odpovědnost člověku.

CTO: Dobře.

OLINOVA CHYBA č. 4

Šíře místo průkaznosti.

Zadání výslovně říká: úzká funkční věc je lepší než široká nedokončená. Olin se snaží demonstrovat schopnosti systému jako celku. Adam demonstruje jednu ověřitelnou hodnotu.

V. DĚJSTVÍ: DISKUSE A NASLOUCHÁNÍ

Moderátor se podívá na hodinky.

MODERÁTOR: Zbývá nám deset minut.

CTO: Olíne, jak byste měřil úspěch adopce?

OLIN: Počet uživatelů, počet PR, počet úloh, které agenti dokončí, úspora času, spokojenost…

CTO: To je hodně metrik. Která je nejdůležitější?

OLIN: Záleží na kontextu. Musíme sledovat celý ekosystém.

AI ARCHITEKT: Ale jak zjistíte, jestli se skutečně zlepšila kvalita?

OLIN: To je právě kombinace metrik. Můžeme dělat evaluace, sledovat incidenty, review…

AI ARCHITEKT: A jak poznáte, že review nezanedbává kvalitu?

OLIN: To musí být součást procesu. Jak říkám, tým se musí nebát komunikovat.

CTO: Dobře. Děkujeme.

Olin se posadí. Vypadá trochu překvapeně, že už je konec.

Rozsvítí se Adam.

CTO: Jak byste měřil úspěch adopce?

ADAM: Nezačal bych počtem uživatelů. To může být zavádějící.

CTO: Co tedy?

ADAM: Tři věci. Zaprvé, zda lidé skutečně dodávají změny rychleji. Zadruhé, zda se nezhoršuje kvalita, bezpečnost a náklady na review. Zatřetí, zda se zlepšuje zkušenost lidí, kteří s tím pracují.

AI ARCHITEKT: Co když budou výsledky negativní?

ADAM: Pak změním hypotézu. Nechci adopci vykazovat jako úspěch jen proto, že lidé používají nový nástroj.

HR DIRECTOR: A co když budou inženýři proti?

ADAM: Pak se vrátím k jejich problémům. Možná jim nabízíme špatnou věc. Nechci vyhrát debatu. Chci, aby se zlepšila jejich práce.

CTO: To je dobrá odpověď.

AI ARCHITEKT: Ještě jedna věc. Co když vám řeknu, že váš návrh je příliš komplikovaný?

ADAM: Zeptám se, která část vám připadá komplikovaná a proč. Pokud je to skutečně zbytečná komplexita, odstraním ji. Pokud řeší konkrétní riziko, vysvětlím, proč ji tam mám. Ale rád si nechám návrh rozporovat.

Krátká pauza.

AI ARCHITEKT: Dobře. Děkujeme.

OLINOVA CHYBA č. 5

Považovat diskusi za prostor pro dokončení vlastní argumentace.

Adam dokáže přijmout, že se jeho původní představa může změnit. Olin se snaží vysvětlit, proč jeho původní představa dává smysl.

VI. DĚJSTVÍ: ROZHODNUTÍ

Komise zůstává na scéně. Kandidáti stojí vedle sebe. Poprvé se setkávají.

HR DIRECTOR: Oba kandidáti jsou technicky zajímaví. Oba prokázali schopnost pracovat s AI. Oba postavili funkční prototyp.

CTO: Jeden nám ukázal, jak by mohl vypadat jeho systém.

AI ARCHITEKT: Druhý nám ukázal, jak by mohl fungovat náš tým.

OLIN: Počkejte. To přece není fér. Já jsem splnil zadání. Připravil jsem prezentaci, postavil prototyp, odpověděl na otázky. Všechno v časovém limitu.

HR DIRECTOR: To nezpochybňujeme.

OLIN: Tak v čem je problém?

CTO: Vy jste nám chtěl ukázat, co všechno dokážete postavit. Adam nám ukázal, jak by s námi dokázal pracovat.

OLIN: Ale já jsem přece mluvil o otevřené komunikaci!

AI ARCHITEKT: Ano. Ale komunikace není jen schopnost vysvětlit vlastní názor. Je to také schopnost nechat druhého změnit ten váš.

Olin mlčí.

OLIN: A co když máte špatnou architekturu?

AI ARCHITEKT: Pak potřebujeme člověka, který nám to dokáže ukázat tak, abychom to sami chtěli změnit.

CTO: A ne člověka, který nám to vysvětlí dřív, než zjistí, proč jsme ji postavili.

Pauza.

HR DIRECTOR: Rozhodli jsme se.

Otevře obálku.

HR DIRECTOR: Vybraným kandidátem je Adam.

VÍTĚZ: ADAM

OLIN: Takže jsem prohrál?

CTO: Ne. Jen jste v tomto kole neukázal dostatečně přesvědčivě jednu důležitou věc.

OLIN: Jakou?

CTO: Že dokážete nejen měnit technologie, ale také měnit způsob, jakým o nich přemýšlejí ostatní.

Adam podá Olinovi ruku.

ADAM: Mimochodem, váš prototyp mě zaujal. Rád bych se na něj podíval.

OLIN: Jasně. Je tam několik věcí, které bych ještě chtěl vysvětlit…

ADAM: Super. Ale nejdřív mi řekněte, co jste se při jeho stavbě naučil.

Olin se nadechne. Poprvé neodpoví okamžitě.

Zhasne světlo.

EPILOG: CO SI Z TOHO ODNÉST

Na scéně zůstane svítit pouze whiteboard. Objeví se na něm pět dvojic vět.

Olin – neúčinný přístup	Adam – účinný přístup
„Takhle bych to postavil.“	„Nejdřív zjistím, co potřebujete.“
„Tohle všechno souvisí.“	„Vyberu dvě největší priority.“
„My to můžeme udělat lépe.“	„Co už funguje a proč?“
„Tohle řeší můj systém.“	„Tady je jedna ověřená funkční část.“
„Nechte mě dokončit myšlenku.“	„Rozumím. Pojďme se podívat na to, co je pro vás důležité.“
