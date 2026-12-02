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

<!-- JARVIS_CAPABILITY_MAP_BEGIN -->
## Sci-fi mapa schopností

![Mapa schopností Maunder Jarvis](visuals/capability-map.svg)

Mapa je graf schopností a závislostí, ne seznam intervalů scénářů. Každý uzel
ukazuje implementační stav, QA stav a počet přidružených scénářů; šipky vedou od
nutných předpokladů k navazující schopnosti.

**Snímek:** živého seznamu stavů scénářů · zdrojová revize `7eff05473f575df2` ·
12 uzlů schopností

| Stav | Uzly |
| --- | ---: |
| Ověřeno | 5 |
| Testuje se | 6 |
| Neotestováno | 0 |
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
Pokrývá **640 scénářů**: **459 PASS**,
181 neproběhnuto, 0 selhání, 0
neznámých a 0 ovlivněných změnou závislostí. Další položkou
scheduleru je **F450**. PASS se započítá až po
ověření route, result, durable receipt, skutečného účinku/read-backu a
sémantické kontroly.

Hotové ID scénářů v tomto snímku: `F00, F01, F02, F03, F04, F05, F06, F07, F08, F09, F10, F11, F12, F13, F14, F15, F16, F17, F18, F19, F20, F21, F22, F23, F24, F25, F26, F27, F28, F29, F30, F31, F32, F33, F34, F35, F36, F37, F38, F39, F40, F41, F42, F43, F44, F45, F46, F47, F48, F49, F50, F51, F52, F53, F54, F55, F56, F57, F58, F59, F60, F61, F62, F63, F64, F65, F66, F67, F68, F69, F70, F71, F72, F73, F74, F75, F76, F77, F78, F79, F80, F81, F82, F83, F84, F85, F86, F87, F88, F89, F90, F91, F92, F93, F94, F95, F96, F97, F98, F99, F100, F101, F102, F103, F104, F105, F106, F107, F108, F109, F110, F111, F112, F113, F114, F115, F116, F117, F118, F119, F120, F121, F122, F123, F124, F125, F126, F127, F128, F129, F130, F131, F132, F133, F134, F135, F136, F137, F138, F139, F140, F141, F142, F143, F144, F145, F146, F147, F148, F149, F150, F151, F152, F153, F154, F155, F156, F157, F158, F159, F160, F161, F162, F163, F164, F165, F166, F167, F168, F169, F170, F171, F172, F173, F174, F175, F176, F177, F178, F179, F180, F181, F182, F183, F184, F185, F186, F187, F188, F189, F190, F191, F192, F193, F194, F195, F196, F197, F198, F199, F200, F201, F202, F203, F204, F205, F206, F207, F208, F209, F210, F211, F212, F213, F214, F215, F216, F217, F218, F219, F220, F221, F222, F223, F224, F225, F226, F227, F228, F229, F230, F231, F232, F233, F234, F235, F236, F237, F238, F239, F240, F241, F242, F243, F244, F245, F246, F247, F248, F249, F250, F251, F252, F253, F254, F255, F256, F257, F258, F259, F260, F261, F262, F263, F264, F265, F266, F267, F268, F269, F270, F271, F272, F273, F274, F275, F276, F277, F278, F279, F280, F281, F282, F283, F284, F285, F286, F287, F288, F289, F290, F291, F292, F293, F294, F295, F296, F297, F298, F299, F300, F301, F302, F303, F304, F305, F306, F307, F308, F309, F310, F311, F312, F313, F314, F315, F316, F317, F318, F319, F320, F321, F322, F323, F324, F325, F326, F327, F328, F329, F330, F331, F332, F333, F334, F335, F336, F337, F338, F339, F340, F341, F342, F343, F344, F345, F346, F347, F348, F349, F350, F351, F352, F353, F354, F355, F356, F357, F358, F359, F360, F361, F362, F363, F364, F365, F366, F367, F368, F369, F370, F371, F372, F373, F374, F375, F376, F377, F378, F379, F380, F381, F382, F383, F384, F385, F386, F387, F388, F389, F390, F391, F392, F393, F394, F395, F396, F397, F398, F399, F400, F401, F402, F403, F404, F405, F406, F407, F408, F409, F410, F411, F412, F413, F414, F415, F416, F417, F418, F419, F420, F421, F422, F423, F424, F425, F426, F427, F428, F429, F430, F431, F432, F433, F434, F435, F436, F437, F438, F439, F440, F441, F442, F443, F444, F445, F446, F447, F448, F449, F480, F481, F482, F483, F484, F485, F486, F487, F488`.

Strojově čitelný snímek je [`scenario-status.json`](scenario-status.json) a
pravidelně obnovovaná tabulka důkazů je [`scenario-report.cs.md`](scenario-report.cs.md).
Obsahuje pouze ID scénářů, jejich stav a bloky po deseti; zadání, cesty k
důkazům, pracovní cesty, výstup modelu ani identita hosta se nezveřejňují.
Zdrojová revize: `7eff05473f575df2b94cb50bd0c356df93f54ccec0b36e01fb36aed32436fe26`. Snímek nejdřív exportuj
příkazem `public` kanonického scénářového runtime a teprve potom obnov mapu a
report; staré snímky bez runtime otisku čerstvosti se odmítnou. Jde o QA
postup, nikoli o prohlášení připravenosti k vydání.
<!-- JARVIS_SCENARIO_MAP_END -->

<!-- JARVIS_ROADMAP_GRAPHS_BEGIN -->
## Grafy roadmapy

Roadmapové vizualizace jsou součástí tohoto repozitáře. Kompaktní grafy jsou
zobrazené níže; podrobné grafy mají samostatnou Markdown stránku, aby je GitHub
vykreslil po omezených stránkách místo jednoho SVG vysokého přes 60 000 px.

![Přehled implementace roadmapy Jarvis](visuals/implementation-overview.svg)

![Graf architektonických závislostí Jarvis](visuals/architecture-map.svg)

![Architektonické kapitoly Jarvis](visuals/architecture-chapters.svg)

![Historie pokroku Jarvis](visuals/progress-history.svg)

[Podrobný index grafů roadmapy](visuals/roadmap-graphs.cs.md) ·
[anglický index grafů](visuals/roadmap-graphs.md).
Metriky roadmapy jsou oddělené od počtu PASS single-computer scénářů výše.
<!-- JARVIS_ROADMAP_GRAPHS_END -->

## Co se připravuje

Personal 1.0.0 má být osobní agent pro Windows s předností místního běhu. Může používat místní modely, modely v síti LAN i uživatelem zvoleného poskytovatele a nemá vyžadovat povinný Jeniksoftův cloud pro výpočty modelů ani Jeniksoftovy tokenové platby.

Vývoj se nyní soustředí především na spolehlivost, obnovu, bezpečnost akcí, práci s důkazy a zdroji, paměť, podporu a reprodukci chyb, řízený samovývoj, instalaci a návrat k předchozí verzi a ověření na různých skutečných počítačích.

## Dostupnost

Veřejné datum vydání zatím není stanoveno. Verze 1.0.0 bude zveřejněna až po splnění bran vydání; samotný počet implementovaných funkcí není důvodem označit sestavení za hotové.
