# Kapitoly roadmapy Jarvise

Tento index rozděluje kanonickou roadmapu podle uzlů kapitoly. Každá kapitola má vlastní Markdown s legendou, popisem a rozepsanými uzly; grafický SVG náhled zůstává dostupný jako zdroj.

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Seznam kapitol

| Oblast | Kapitola | Popis | Stav | Uzly | Markdown |
| --- | --- | --- | --- | ---: | --- |
| Platformní základy | PF0 — Stable identities and namespaces | Jednotné identity rozlišují vlastníka, zařízení, zdroje a původ dat. | Ověřeno | 4 | [PF0](roadmap-chapters/PF0.md) |
| Platformní základy | PF1 — Schémata, persistence a migrace | Trvalé uložení, kompatibilita schémat a bezpečné převody dat s návratem. | Ověřeno | 6 | [PF1](roadmap-chapters/PF1.md) |
| Platformní základy | PF2 — Time epochs and leases | Časové epochy a dočasná oprávnění chrání před prošlými rozhodnutími. | Ověřeno | 6 | [PF2](roadmap-chapters/PF2.md) |
| Platformní základy | PF3 — Secrets and credential boundary | Přístup k tajemstvím vyžaduje ověřeného vlastníka a souhlas. | Ověřeno | 15 | [PF3](roadmap-chapters/PF3.md) |
| Platformní základy | PF4 — Resource budgets cancellation and cleanup | Rozpočty zdrojů, storno a úklid omezují náklady a vedlejší účinky. | Ověřeno | 5 | [PF4](roadmap-chapters/PF4.md) |
| Platformní základy | PF5 — Artifact evidence and provenance | Původ artefaktu a nezávislé důkazy oddělují výsledek od tvrzení modelu. | Ověřeno | 5 | [PF5](roadmap-chapters/PF5.md) |
| Platformní základy | PF6 — Capability health degraded and quarantine states | Detekce degradace, zdravotní stavy a karanténa vadných schopností. | Ověřeno | 5 | [PF6](roadmap-chapters/PF6.md) |
| Platformní základy | PF7 — Configuration ownership precedence and portability | Vlastnictví konfigurace, priorita nastavení a přenos mezi počítači. | Ověřeno | 5 | [PF7](roadmap-chapters/PF7.md) |
| Platformní základy | PF8 — Architecture Self-Model integration | Aktuální přehled komponent, jejich schopností a vazeb v architektuře. | Ověřeno | 4 | [PF8](roadmap-chapters/PF8.md) |
| Jádro runtime | C0 — Polaris durable owner goal authority | Polaris udržuje vlastnictví cíle a jeho trvalou identitu přes restart. | Implementováno – neověřeno | 7 | [C0](roadmap-chapters/C0.md) |
| Jádro runtime | C1 — Ariadna Hydra Norn Nanity Mimir execution control plane | Ariadna, Hydra, Norn, Nanity a Mimir koordinují vykonávání a obnovu úloh. | Implementováno – neověřeno | 10 | [C1](roadmap-chapters/C1.md) |
| Jádro runtime | C2 — Kormidlo benchmark Work Report and deployment decision | Kormidlo porovnává modely, měří výsledky a volí vhodné nasazení. | Ověřeno | 8 | [C2](roadmap-chapters/C2.md) |
| Jádro runtime | C3 — Typed executor scope source authority and structured edit boundary | Typovaný executor vynucuje rozsah a původ povolených úprav. | Ověřeno | 10 | [C3](roadmap-chapters/C3.md) |
| Jádro runtime | C4 — Pulse and Saga truthful owner observability | Pulse a Saga zobrazují pravdivý průběh, zásahy a výsledky práce. | Ověřeno | 8 | [C4](roadmap-chapters/C4.md) |
| Jádro runtime | C5 — Independent Aegis verification and acceptance authority | Aegis nezávisle ověřuje důkazy a odděluje provedení od přijetí. | Implementováno – neověřeno | 14 | [C5](roadmap-chapters/C5.md) |
| Jádro runtime | C6 — CoreService Bifrost and typed same-user process boundary | CoreService a Bifrost zajišťují oddělené procesy a ověřenou identitu IPC. | Ověřeno | 7 | [C6](roadmap-chapters/C6.md) |
| Personal 1.0.0 | P1 — Recovery and durable execution | Obnovení trvalé rozpracované práce po pádu bez slepého opakování akcí. | Ověřeno | 11 | [P1](roadmap-chapters/P1.md) |
| Personal 1.0.0 | P2 — Model and provider reliability | Prověrky providerů, dostupnosti modelů a bezpečného náhradního postupu. | Rozpracováno | 22 | [P2](roadmap-chapters/P2.md) |
| Personal 1.0.0 | P3 — Intake Research and source quality | Sběr a prověřování zdrojů před jejich použitím ve výzkumu a rozhodování. | Ověřeno | 11 | [P3](roadmap-chapters/P3.md) |
| Personal 1.0.0 | P4 — Workspace action reliability | Úpravy workspace jen ve schváleném rozsahu s kontrolou a návratem. | Rozpracováno | 17 | [P4](roadmap-chapters/P4.md) |
| Personal 1.0.0 | P5 — Memory and continuity | Trvalá konverzační i globální paměť s kontinuitou a soukromím. | Rozpracováno | 30 | [P5](roadmap-chapters/P5.md) |
| Personal 1.0.0 | P6 — Secure Support Ticket | Servisní kapsle poskytují diagnostiku bez nepovoleného sdílení dat. | Ověřeno | 11 | [P6](roadmap-chapters/P6.md) |
| Personal 1.0.0 | P7 — Supervised self development | Vlastní vývoj a opravy probíhají pod dohledem a s nezávislou kontrolou. | Rozpracováno | 12 | [P7](roadmap-chapters/P7.md) |
| Personal 1.0.0 | P8 — Owner UX observability and release QA | Uživatelské prostředí, sledování aktivit a ověřování vydání. | Rozpracováno | 30 | [P8](roadmap-chapters/P8.md) |
| Personal 1.0.0 | P9 — Real world configuration matrix | Testovací matice skutečných zařízení, konfigurací a podporovaných režimů. | Ověřeno | 5 | [P9](roadmap-chapters/P9.md) |
| Volitelné tratě | OP1 — Hermes local facade | Hermes zpřístupňuje lokální funkce ověřeným klientům. | Rozpracováno | 25 | [OP1](roadmap-chapters/OP1.md) |
| Volitelné tratě | OP2 — Image generation | Generování obrazů propojuje modely, zadání a bezpečné výstupy. | Implementováno – neověřeno | 6 | [OP2](roadmap-chapters/OP2.md) |
| Volitelné tratě | OP3 — TTS STT audio | Přepis a syntéza řeči včetně hlasů, jazyků a audioknih. | Implementováno – neověřeno | 38 | [OP3](roadmap-chapters/OP3.md) |
| Volitelné tratě | OP4 — Ambient Presence Voice Mesh | Hlasové oslovení, domácí mikrofony a dostupnost bez otevřeného chatu. | Implementováno – neověřeno | 32 | [OP4](roadmap-chapters/OP4.md) |
| Volitelné tratě | OP5 — Repair Capsules | Servisní kapsle oddělují diagnostiku, podporu a bezpečný zásah. | Ověřeno | 8 | [OP5](roadmap-chapters/OP5.md) |
| Volitelné tratě | OP6 — Architecture Self Model | Podrobný samopopis architektury pro orientaci a opravy systému. | Ověřeno | 8 | [OP6](roadmap-chapters/OP6.md) |
| Volitelné tratě | OP7 — Tyr isolated computer control | Tyr ovládá počítač jen přes ověřená rozhraní a schválené akce. | Implementováno – neověřeno | 11 | [OP7](roadmap-chapters/OP7.md) |
| Volitelné tratě | OP8 — Defensive Security Lab | Izolovaná laboratoř pro obranné testy a omezení incidentů. | Ověřeno | 8 | [OP8](roadmap-chapters/OP8.md) |
| Volitelné tratě | OP9 — Research tutoring Strata Trace | Výzkum a učení s vysvětlením zdrojů a adaptací na člověka. | Rozpracováno | 10 | [OP9](roadmap-chapters/OP9.md) |
| Volitelné tratě | OP10 — Unified Cinematic Iconography UIS/CIS | Jednotné skeuomorfické ikony celého Jarvise: existující UI, chat, projekty, modely, zabezpečení, tray a | Rozpracováno | 21 | [OP10](roadmap-chapters/OP10.md) |
| Teams | TR0 — Realm identity and local topology | TeamRealm určuje hranice týmu, členství a místní topologii. | Ověřeno | 4 | [TR0](roadmap-chapters/TR0.md) |
| Teams | TR1 — Principals devices membership | Ověřené identity lidí a zařízení spravují týmové členství. | Ověřeno | 5 | [TR1](roadmap-chapters/TR1.md) |
| Teams | TR2 — Roles capabilities policy | Role, schopnosti a pravidla omezují, kdo smí vykonat konkrétní akci. | Ověřeno | 5 | [TR2](roadmap-chapters/TR2.md) |
| Teams | TR3 — Shared project registry | Sdílený registr projektů drží přidělení a rozsah práce týmu. | Implementováno – neověřeno | 6 | [TR3](roadmap-chapters/TR3.md) |
| Teams | TR4 — Realm event log and offline sync | Týmový deník událostí synchronizuje povolené změny i offline. | Implementováno – neověřeno | 6 | [TR4](roadmap-chapters/TR4.md) |
| Teams | TR5 — Shared Global Memory | Týmová globální paměť sdílí jen informace schválené pro daný realm. | Implementováno – neověřeno | 7 | [TR5](roadmap-chapters/TR5.md) |
| Teams | TR6 — Shared skills pipelines model profiles | Tým sdílí schválené dovednosti, pracovní postupy a modelové profily. | Implementováno – neověřeno | 6 | [TR6](roadmap-chapters/TR6.md) |
| Teams | TR7 — Approvals collaborative workflows | Schvalování a spolupráce vážou každé rozhodnutí na oprávněné osoby. | Implementováno – neověřeno | 6 | [TR7](roadmap-chapters/TR7.md) |
| Teams | TR8 — Customer hosted LAN transport | Zákaznicky provozovaná LAN komunikace drží týmová data pod kontrolou. | Implementováno – neověřeno | 7 | [TR8](roadmap-chapters/TR8.md) |
| Teams | TR9 — Backup recovery admin audit | Správa záloh, obnovy a auditu zůstává u správce týmu. | Implementováno – neověřeno | 8 | [TR9](roadmap-chapters/TR9.md) |
| Teams | TR10 — Offline licensing expiry release | Offline licence, jejich platnost a příprava týmového vydání. | Implementováno – neověřeno | 10 | [TR10](roadmap-chapters/TR10.md) |
| Enterprise | RC0 — Recursive topology foundation | Rekurzivní struktura organizací a podřízených konstelací. | Ověřeno | 6 | [RC0](roadmap-chapters/RC0.md) |
| Enterprise | RC1 — Delegated policy and authority | Delegované pravomoci platí jen v přesně vymezeném podstromu. | Implementováno – neověřeno | 7 | [RC1](roadmap-chapters/RC1.md) |
| Enterprise | RC2 — Recursive memory and data scopes | Paměť a datové rozsahy dědí hranice organizační hierarchie. | Implementováno – neověřeno | 6 | [RC2](roadmap-chapters/RC2.md) |
| Enterprise | RC3 — Hierarchical capability aggregation and scheduling | Hierarchické plánování skládá schopnosti a kapacity podřízených částí. | Implementováno – neověřeno | 7 | [RC3](roadmap-chapters/RC3.md) |
| Enterprise | RC4 — Explicit cross-scope compute artifacts collaboration | Spolupráce napříč hranicemi předává pouze schválené artefakty a výpočty. | Implementováno – neověřeno | 6 | [RC4](roadmap-chapters/RC4.md) |
| Enterprise | RC5 — Offline subtree autonomy | Podřízené konstelace fungují omezeně i při výpadku spojení. | Implementováno – neověřeno | 6 | [RC5](roadmap-chapters/RC5.md) |
| Enterprise | RC6 — Reconciliation hostile partition partial reintegration | Opětovné spojení částí řeší konflikty a neúplné reintegrace. | Implementováno – neověřeno | 7 | [RC6](roadmap-chapters/RC6.md) |
| Enterprise | RC7 — Scale administration operability | Administrace, dohled a provoz při větším počtu týmů a konstelací. | Implementováno – neověřeno | 8 | [RC7](roadmap-chapters/RC7.md) |
| Enterprise | RC8 — Enterprise licensing migration release acceptance | Migrace enterprise licencí, obnova a finální vydávací ověření. | Implementováno – neověřeno | 10 | [RC8](roadmap-chapters/RC8.md) |
| Průřezové capability tratě | B — Browser and AI browser | Prohlížečové akce respektují změny stránky a schválený rozsah. | Ověřeno | 8 | [B](roadmap-chapters/B.md) |
| Průřezové capability tratě | LIC — License liability and EULA | Licence a EULA určují, které komponenty se smějí použít a šířit. | Implementováno – neověřeno | 7 | [LIC](roadmap-chapters/LIC.md) |
| Průřezové capability tratě | AG — Adaptive user guidance | Návodná pomoc se přizpůsobí tomu, kde se uživatel v úloze zasekl. | Implementováno – neověřeno | 9 | [AG](roadmap-chapters/AG.md) |
| Průřezové capability tratě | ASA — Adversarial security audit | Bezpečnostní audit hledá zranitelnosti, chybné hranice a regresní rizika. | Implementováno – neověřeno | 13 | [ASA](roadmap-chapters/ASA.md) |
| Průřezové capability tratě | ECM — Execution continuity and maintenance | Kontinuita vykonávání, údržba a bezpečné pokračování po přerušení. | Implementováno – neověřeno | 15 | [ECM](roadmap-chapters/ECM.md) |
| Průřezové capability tratě | IG — Image generation capability | Samostatná obrazová schopnost hlídá modely, výstupy a jejich provenance. | Implementováno – neověřeno | 6 | [IG](roadmap-chapters/IG.md) |
| Průřezové capability tratě | LM0 — Architecture/source inventory and contract map | Inventář kódu a architektury mapuje vlastníky modulů a jejich kontrakty. | Ověřeno | 7 | [LM0](roadmap-chapters/LM0.md) |
| Průřezové capability tratě | LM1 — Module Host and shared desktop Plugin Service integration | Modulární hostitel propojuje registry schopností a životní cyklus rozšíření. | Rozpracováno | 52 | [LM1](roadmap-chapters/LM1.md) |
| Průřezové capability tratě | LM2 — Observation Bus normalized evidence input and source adapters | Observation Bus sjednocuje vstupy se zdrojem, časem a důvěryhodností. | Ověřeno | 13 | [LM2](roadmap-chapters/LM2.md) |
| Průřezové capability tratě | LM3 — Evidence Fusion and Local World Situation Model | Slučování ověřených pozorování do aktuálního modelu okolní situace. | Ověřeno | 10 | [LM3](roadmap-chapters/LM3.md) |
| Průřezové capability tratě | LM4 — Significance Evaluator and Attention Scheduler | Hodnocení významu událostí určuje omezenou frontu pozornosti. | Ověřeno | 13 | [LM4](roadmap-chapters/LM4.md) |
| Průřezové capability tratě | LM5 — Persistent autonomous loop and bounded self-generated work | Trvalá autonomní smyčka pozoruje, vyhodnocuje a navrhuje omezenou práci. | Implementováno – neověřeno | 25 | [LM5](roadmap-chapters/LM5.md) |
| Průřezové capability tratě | LM6 — Inter-Jarvis Protocol and Capability Federation | Protokol mezi Jarvisy a federace schopností přes hranice identit. | Implementováno – neověřeno | 10 | [LM6](roadmap-chapters/LM6.md) |
| Průřezové capability tratě | LM7 — Federated Situation Projections and Global Memory bridge | Federované pohledy na situaci respektují hranice sdílené paměti. | Implementováno – neověřeno | 10 | [LM7](roadmap-chapters/LM7.md) |
| Průřezové capability tratě | LM8 — Physical sensors machines and robot safety adapters | Senzory, zařízení a roboti mají oddělené bezpečnostní adaptéry. | Implementováno – neověřeno | 10 | [LM8](roadmap-chapters/LM8.md) |
| Průřezové capability tratě | LM9 — Hierarchical Constellation attention delegation and reintegration | Konstelace deleguje pozornost a ověřuje návrat výsledků z podstromů. | Implementováno – neověřeno | 10 | [LM9](roadmap-chapters/LM9.md) |
| Průřezové capability tratě | MS — Model Space 3D | Prostorový 3D pohled na modely, jejich umístění a vazby. | Implementováno – neověřeno | 8 | [MS](roadmap-chapters/MS.md) |
| Průřezové capability tratě | PORT — Platform independence | Přenositelné jádro s oddělenými adaptéry Windows, Linuxu a macOS. | Implementováno – neověřeno | 16 | [PORT](roadmap-chapters/PORT.md) |
| Průřezové capability tratě | VG — Video generation capability | Samostatná schopnost tvorby videa se správou modelů a výstupů. | Implementováno – neověřeno | 8 | [VG](roadmap-chapters/VG.md) |
| Průřezové capability tratě | LN — Language-neutral intent and multilingual interaction | Jazykově nezávislé záměry a vícejazyčný vstup i odpovědi. | Ověřeno | 9 | [LN](roadmap-chapters/LN.md) |
| Průřezové capability tratě | MDOC — Complete versioned documentation available to models | Úplná verzovaná dokumentace s dohledatelnými zdroji pro modely. | Implementováno – neověřeno | 7 | [MDOC](roadmap-chapters/MDOC.md) |
| Průřezové capability tratě | MUI — Model-guided Jarvis UI navigation and visual spotlight | Navigace UI podle typovaného záměru s vizuálním zvýrazněním. | Implementováno – neověřeno | 9 | [MUI](roadmap-chapters/MUI.md) |
| Průřezové capability tratě | SRH — Incident-triggered service recovery and support handoff | Rozpoznání incidentu, servisní obnova a bezpečné předání podpoře. | Ověřeno | 9 | [SRH](roadmap-chapters/SRH.md) |
| Průřezové capability tratě | PAC — Pre-authorized post-task autonomous follow-up | Povolené navazující úkoly pokračují jen v hranicích hostitelské policy. | Implementováno – neověřeno | 14 | [PAC](roadmap-chapters/PAC.md) |
| Průřezové capability tratě | SP — Software protection and economic attack resistance | Ochrana Jarvise proti levnému prolomení, kopírování a RCE, bez omezení interní vývojové edice. | Architektura | 10 | [SP](roadmap-chapters/SP.md) |
| Průřezové capability tratě | CAD — Modelově připravené dialogy v chatu | CAD — Modelově připravené dialogy v chatu. Modelový návrh; implementace a runtime nejsou ověřeny. | Rozpracováno | 22 | [CAD](roadmap-chapters/CAD.md) |
| Průřezové capability tratě | CKT — Autonomní správce stability a údržby | CKT — Autonomní správce stability a údržby. Modelový návrh; implementace a runtime nejsou ověřeny. | Rozpracováno | 7 | [CKT](roadmap-chapters/CKT.md) |
| Průřezové capability tratě | EVD — Diagnostika událostí Windows a řízené opravy | EVD — Diagnostika událostí Windows a řízené opravy. Modelový návrh; implementace a runtime nejsou ověřeny. | Rozpracováno | 10 | [EVD](roadmap-chapters/EVD.md) |
| Průřezové capability tratě | MB — Master Board: sdílený časový plán a koordinace chatů | MB — Centrální nástěnka a Master Chat. Schválený návrh; implementace, runtime a UI nejsou ověřeny. | Architektura | 13 | [MB](roadmap-chapters/MB.md) |
| Průřezové capability tratě | OC — Edice Jarvis Open Core a veřejná hranice WDUi | OC — Edice Jarvis Open Core a veřejná hranice WDUi. Modelový návrh; implementace a runtime nejsou ověřeny. | Architektura | 24 | [OC](roadmap-chapters/OC.md) |
| Průřezové capability tratě | FOR — Bezpečná náhrada a oprava registrovaných funkcí Jarvise | FOR — Bezpečná náhrada a oprava registrovaných funkcí Jarvise. Vlastníkem schválená architektura; | Architektura | 22 | [FOR](roadmap-chapters/FOR.md) |
| Průřezové capability tratě | GCI — Modelová role Jarvise pro GitHub a CI | GCI — Modelová role Jarvise pro GitHub a CI. Vlastníkem schválená architektura; implementace, build a runtime | Architektura | 17 | [GCI](roadmap-chapters/GCI.md) |
| Průřezové capability tratě | G3D — Kreativní 3D generování a parametrické CAD Jarvise | G3D — Kreativní 3D generování a parametrické CAD Jarvise. Vlastníkem schválená architektura; implementace, | Architektura | 15 | [G3D](roadmap-chapters/G3D.md) |
| Průřezové capability tratě | TALC — DCMS-TALC topologická bezeztrátová komprese | TALC — DCMS-TALC topologická bezeztrátová komprese. Vlastníkem schválená architektura; implementace, build a | Architektura | 11 | [TALC](roadmap-chapters/TALC.md) |
| Průřezové capability tratě | MORPHEUS — DCMS-MORPHEUS strukturální faktorizace a adaptivní kvantizace | MORPHEUS — DCMS-MORPHEUS strukturální faktorizace a adaptivní kvantizace. Vlastníkem schválená | Architektura | 13 | [MORPHEUS](roadmap-chapters/MORPHEUS.md) |
| Průřezové capability tratě | SG — DCMS Surface Geometry a geometrie permutací | SG — DCMS Surface Geometry a geometrie permutací. Vlastníkem schválená architektura; implementace, build a | Architektura | 22 | [SG](roadmap-chapters/SG.md) |
| Průřezové capability tratě | PRT — PROTEUS — strukturální profily WDUi pro Jarvise | PRT — PROTEUS — strukturální profily WDUi pro Jarvise. Modelový návrh; implementace a runtime nejsou ověřeny. | Architektura | 16 | [PRT](roadmap-chapters/PRT.md) |
| Průřezové capability tratě | HEP — Hephaistos virtuální síťová a multi-instance QA laboratoř Jarvise | HEP — Hephaistos virtuální síťová a multi-instance QA laboratoř Jarvise. Vlastníkem schválená architektura; | Architektura | 10 | [HEP](roadmap-chapters/HEP.md) |
