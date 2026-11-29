# Projektové kódové označení: Jarvis

**Jazyk:** **Čeština** · [English (default)](README.md)

<p><a href="README.md">🇬🇧 <strong>Otevřít anglickou výchozí verzi</strong></a></p>

**Jarvis je interní kódové označení projektu ve vývoji, nikoli finální název produktu.**

Cílem je bezplatná edice **Personal 1.0.0**. Až bude připravená k veřejnému vydání, bude zde zveřejněna pod jiným produktovým názvem.

Aktuálně zde není žádný veřejný instalační balíček ke stažení. Dřívější vývojové a beta sestavení byla ze stahovacího kanálu odstraněna, protože neodpovídají cílové kvalitě a rozsahu verze 1.0.0.

## Zpětná vazba

Jarvis je veřejně sledovaný vývojový projekt. Pro zpětnou vazbu použij prosím jednu z těchto cest:

- [🐞 Nahlásit chybu](https://github.com/jeniksoft/app-downloads/issues/new?template=bug_report.yml)
- [💡 Navrhnout zlepšení](https://github.com/jeniksoft/app-downloads/issues/new?template=feature_request.yml)
- [💬 Otevřít diskuzi](https://github.com/jeniksoft/app-downloads/discussions)

Do veřejných příspěvků nevkládej hesla, tokeny, osobní údaje ani celé soukromé logy. Přikládej pouze očištěné a nezbytné informace.

## Věkové omezení (18+)

Jarvis je určen výhradně dospělým uživatelům od 18 let. Pokud ti ještě nebylo 18 let, Jarvis nepoužívej.

<!-- JARVIS_IMPLEMENTATION_PROGRESS_BEGIN -->
## Jarvis Personal: stav implementace z roadmapy

**796 / 951 = 83.70 % s implementační evidencí**

Všechny vrcholové i vnořené řezy mají stejnou váhu. Implementační evidence počítá stavy ověřeno, implementováno bez ověření a připraveno k vydání; implementováno bez ověření není ověření ani přijetí vydání. Staré vážené evidenční přehledy se nezobrazují.

| Roadmapová skupina | S implementační evidencí / celkem |
| --- | ---: |
| Platformní základy | 55 / 55 |
| Běhové jádro | 64 / 64 |
| Personal 1.0.0 | 144 / 149 |
| Volitelné tratě | 138 / 166 |
| Tým | 70 / 70 |
| Podnik | 63 / 63 |
| Průřezové tratě schopností | 262 / 384 |

Stav: 499 ověřeno, 297 implementováno bez ověření, 0 připraveno k vydání, 4 rozpracováno, 149 pouze architektura, 2 odloženo.

Toto číslo NENÍ produkční připravenost, živé QA ani přijetí vydání. [Podrobný snímek](progress.json) může obsahovat historická QA pole s jinou metodikou.

<!-- JARVIS_IMPLEMENTATION_PROGRESS_END -->

<!-- JARVIS_SPEECH_ROLES_BEGIN -->
## Hlasové role modelů

Knihovna modelů má oddělené role `TTS` (text na řeč) a `STT` (řeč na text).
Role jsou samostatná oprávnění pro lokální i cloudové identity; cloudový kandidát
navíc potřebuje nezávislé oprávnění `Cloud`. Lokální modely zůstávají pod
správou uživatele a nejsou zaměnitelné s cloudovým providerem.

Jde o hranici katalogu a autorizace, nikoli o důkaz živého hlasového provozu.
Živý TTS → audio endpoint/loopback → STT se započítá až po ověření skutečného
účinku, trvalého audio receipt, read-backu a sémantické kvality. Cloudový PASS
nenahrazuje samostatný průchod lokálního modelu.
<!-- JARVIS_SPEECH_ROLES_END -->

<!-- JARVIS_CAPABILITY_MAP_BEGIN -->
## Sci-fi mapa schopností

![Mapa schopností Maunder Jarvis](visuals/capability-map.svg)

Mapa je graf schopností a závislostí, ne seznam intervalů scénářů. Každý uzel
ukazuje implementační stav, QA stav a počet přidružených scénářů; šipky vedou od
nutných předpokladů k navazující schopnosti.

**Snímek:** živého seznamu stavů scénářů · zdrojová revize `e350e38a0813fb6f` ·
12 uzlů schopností

| Stav | Uzly |
| --- | ---: |
| Ověřeno | 2 |
| Testuje se | 5 |
| Neotestováno | 4 |
| Neimplementováno | 1 |

`TESTED` znamená PASS podložený důkazy, nikoli přijetí vydání. `TESTING` je
částečně doložená nebo právě ověřovaná schopnost. `NOT_TESTED` nemá aktuální
důkaz QA a `NOT_IMPLEMENTED` zůstává pouze architekturou. Graf záměrně ukazuje
i závislosti na schopnostech, které ještě nejsou implementované.

### Aktualizace bez GitHub Actions

Mapa se aktualizuje místně ze scénářového běhu. Jedním příkazem se z kořene
tohoto repozitáře načte očištěný seznam stavů z CPM (bez zadání, tajemství a
surových výstupů) a znovu se vytvoří graf:

```powershell
python tools/update_jarvis_capability_map.py --cpm-root Z:\Codex\CPM --state Z:\Codex\CPM\qa\scenario-state.json
python tools/generate_jarvis_capability_map.py --check
```

Generátor je deterministický a mění pouze `capability-status.json`, českou a
anglickou SVG mapu a tuto označenou část dokumentace. Neexistuje automatizace,
placený spouštěč ani síťové volání; změna se publikuje běžným chráněným PR.
<!-- JARVIS_CAPABILITY_MAP_END -->

<!-- JARVIS_SCENARIO_MAP_BEGIN -->
## QA mapa single-computer scénářů

![Jarvis mapa stavů single-computer scénářů](visuals/scenario-map.svg)

Mapa je veřejná sanitizovaná projekce deterministického scénářového runtime.
Pokrývá **640 scénářů**: **105 PASS**,
535 neproběhnuto, 0 selhání, 0
neznámých a 0 ovlivněných změnou závislostí. Další položkou
scheduleru je **F96**. PASS se započítá až po
ověření route, result, durable receipt, skutečného účinku/read-backu a
sémantické kontroly.

Hotové ID scénářů v tomto snímku: `F00, F01, F02, F03, F04, F05, F06, F07, F08, F09, F10, F11, F12, F13, F14, F15, F16, F17, F18, F19, F20, F21, F22, F23, F24, F25, F26, F27, F28, F29, F30, F31, F32, F33, F34, F35, F36, F37, F38, F39, F40, F41, F42, F43, F44, F45, F46, F47, F48, F49, F50, F51, F52, F53, F54, F55, F56, F57, F58, F59, F60, F61, F62, F63, F64, F65, F66, F67, F68, F69, F70, F71, F72, F73, F74, F75, F76, F77, F78, F79, F80, F81, F82, F83, F84, F85, F86, F87, F88, F89, F90, F91, F92, F93, F94, F95, F480, F481, F482, F483, F484, F485, F486, F487, F488`.

Strojově čitelný snímek je [`scenario-status.json`](scenario-status.json).
Obsahuje pouze ID scénářů, jejich stav a bloky po deseti; zadání, cesty k
důkazům, pracovní cesty, výstup modelu ani identita hosta se nezveřejňují.
Zdrojová revize: `4cef17d677e65af453499755b1b0819b1104c4dda8d8950d113745fe275e45f0`. Jde o QA postup, nikoli o
prohlášení připravenosti k vydání.
<!-- JARVIS_SCENARIO_MAP_END -->

<!-- JARVIS_ROADMAP_GRAPHS_BEGIN -->
## Grafy roadmapy

Kompletní grafy roadmapy jsou v [samostatném českém souboru](ROADMAP_GRAPHS.cs.md),
aby README zůstalo kompaktní a každý graf šel otevřít samostatně i na mobilu.
K dispozici je také [anglická stránka grafů](ROADMAP_GRAPHS.md).

Přímé zdroje: [přehled implementace](visuals/implementation-overview.svg) ·
[architektonické závislosti](visuals/architecture-map.svg) ·
[architektonické kapitoly](visuals/architecture-chapters.svg) ·
[historie pokroku](visuals/progress-history.svg) ·
[milestone evidence](visuals/milestone-evidence.svg) ·
[roadmapa a historie edic](visuals/roadmap-editions.svg).

Metriky roadmapy jsou oddělené od počtu PASS single-computer scénářů výše.
<!-- JARVIS_ROADMAP_GRAPHS_END -->

## Co se připravuje

Personal 1.0.0 má být osobní agent pro Windows s předností místního běhu. Může používat místní modely, modely v síti LAN i uživatelem zvoleného poskytovatele a nemá vyžadovat povinný Jeniksoftův cloud pro výpočty modelů ani Jeniksoftovy tokenové platby.

Vývoj se nyní soustředí především na spolehlivost, obnovu, bezpečnost akcí, práci s důkazy a zdroji, paměť, podporu a reprodukci chyb, řízený samovývoj, instalaci a návrat k předchozí verzi a ověření na různých skutečných počítačích.

## Dostupnost

Veřejné datum vydání zatím není stanoveno. Verze 1.0.0 bude zveřejněna až po splnění bran vydání; samotný počet implementovaných funkcí není důvodem označit sestavení za hotové.
