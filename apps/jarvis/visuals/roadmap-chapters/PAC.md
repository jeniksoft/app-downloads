# PAC — Pre-authorized post-task autonomous follow-up

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** Povolené navazující úkoly pokračují jen v hranicích hostitelské policy.
- **Stav kapitoly:** Implementováno – neověřeno
- **Souhrn:** 14/14 s implementační evidencí · 10 implementováno – neověřeno · 4 ověřeno · Implementováno – neověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 55](../roadmap-pages/roadmap-editions-55.md) · [Zdrojové SVG](../roadmap-editions-55.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole PAC: 14. Je to kapitola 79 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| PAC0 | kontrola stávajícího LM5/Polaris/PolicyExecutor/majitel confirmation a bezpečné hranice nové úlohy. | Ověřeno | Audit stávajícího LM5/Polaris/PolicyExecutor/owner confirmation a bezpečné hranice nové úlohy; oblast Průřezové capability tratě; uzel PAC; ověření V0; stav Ověřeno. |
| PAC1 | Volitelné majitel pověření, vypínání, revokace, rozsah/budget, chráněná konfigurace a kontrola bez sdílená paměť. | Ověřeno | Volitelné owner pověření, vypínání, revokace, scope/budget, chráněná konfigurace a audit bez Global Memory; oblast Průřezové capability tratě; uzel PAC; ověření V2; stav Ověřeno. |
| PAC2 | Převod nezávisle ověřeného dokončení na jednoznačný návrh další úlohy bez práva ji spustit. | Ověřeno | Převod nezávisle ověřeného dokončení na typovaný návrh další úlohy bez práva ji spustit; oblast Průřezové capability tratě; uzel PAC; ověření V3; stav Ověřeno. |
| PAC3 | Hostitelská kontrola nové úlohy proti mandátu, pravidla, riziku, rozsah a aktuálním schopnost. | Implementováno – neověřeno | Hostitelská kontrola nové úlohy proti mandátu, policy, riziku, scope a aktuálním capability; oblast Průřezové capability tratě; uzel PAC; ověření V4; stav Implementováno – neověřeno. |
| PAC4 | Pravdivý původ autorizace a nový oddělený Polaris cíl/obálka, nikoli falešné uživatelský schválení. | Implementováno – neověřeno | Pravdivý původ autorizace a nový oddělený Polaris goal/envelope, nikoli falešné user schválení; oblast Průřezové capability tratě; uzel PAC; ověření V5; stav Implementováno – neověřeno. |
| PAC5 | Přijetí navazující úlohy do existující Worker cesty, omezení smyček, zdrojů, práce a rozsahu práv. | Implementováno – neověřeno | Přijetí navazující úlohy do existující Worker cesty, omezení smyček, zdrojů, práce a rozsahu práv; oblast Průřezové capability tratě; uzel PAC; ověření V5; stav Implementováno – neověřeno. |
| PAC6 | Skalda/WDUi přepínač, náhled pověření, kontrola zahájení, pause/stop/revoke a dostupná historie. | Implementováno – neověřeno | Skalda/WDUi přepínač, náhled pověření, audit zahájení, pause/stop/revoke a dostupná historie; oblast Průřezové capability tratě; uzel PAC; ověření V5; stav Implementováno – neověřeno. |
| PAC7 | Bezpečná obnova po restartu, změně pověření/pravidla, výpadku modelu a oddělení týmů. | Implementováno – neověřeno | Bezpečná obnova po restartu, změně pověření/policy, výpadku modelu a oddělení týmů; oblast Průřezové capability tratě; uzel PAC; ověření V5; stav Implementováno – neověřeno. |
| PAC8 | Testy proti falešnému souhlasu, eskalaci práv a řetězení navazující práce. | Implementováno – neověřeno | Negativní testy falešného souhlasu a eskalace práv, řetězení, live model+Worker+UI a owner acceptance; oblast Průřezové capability tratě; uzel PAC; ověření V6; stav Implementováno – neověřeno. |
| PAC9 | Nezávislé posouzení očekávaného přínosu, duplicity, rizika a ověřitelného cíle před automatickým přijetím. | Ověřeno | Nezávislé posouzení očekávaného přínosu, duplicity, rizika a ověřitelného cíle před automatickým přijetím; oblast Průřezové capability tratě; uzel PAC; ověření V3; stav Ověřeno. |
| PAC10 | Neměnný výchozí stav, nezávislá kritéria akceptace a důkazový rozpočet před změnou. | Implementováno – neověřeno | Neměnný výchozí stav, nezávislá kritéria akceptace a důkazový rozpočet před změnou; oblast Průřezové capability tratě; uzel PAC; ověření V4; stav Implementováno – neověřeno. |
| PAC11 | Nezávislé vyhodnocení přínosu a skutečných nákladů, včetně neutrálních a odložených výsledků. | Implementováno – neověřeno | Nezávislé vyhodnocení přínosu a skutečných nákladů, včetně neutrálních a odložených výsledků; oblast Průřezové capability tratě; uzel PAC; ověření V5; stav Implementováno – neověřeno. |
| PAC12 | Zastavení další automatické práce při opakovaném nízkém přínosu, duplicitě nebo překročení rozpočtu. | Implementováno – neověřeno | Zastavení další automatické práce při opakovaném nízkém přínosu, duplicitě nebo překročení rozpočtu; oblast Průřezové capability tratě; uzel PAC; ověření V5; stav Implementováno – neověřeno. |
| PAC13 | Přínosy a náklady navazujících úloh, negativní testy a akceptace vlastníkem. | Implementováno – neověřeno | Přehled přínosů a nákladů, negativní testy a živá owner acceptance; oblast Průřezové capability tratě; uzel PAC; ověření V6; stav Implementováno – neověřeno. |
