# MUI — Model-guided Jarvis UI navigation and visual spotlight

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** Navigace UI podle typovaného záměru s vizuálním zvýrazněním.
- **Stav kapitoly:** Implementováno – neověřeno
- **Souhrn:** 9/9 s implementační evidencí · 1 implementováno – neověřeno · 8 ověřeno · Implementováno – neověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 54](../roadmap-pages/roadmap-editions-54.md) · [Zdrojové SVG](../roadmap-editions-54.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole MUI: 9. Je to kapitola 77 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| MUI0 | Inventář všech oken, dialogů, ovládacích prvků, menu, pluginů a Skalda overlay. | Ověřeno | Inventář všech oken, dialogů, ovládacích prvků, menu, pluginů a Skalda overlay; oblast Průřezové capability tratě; uzel MUI; ověření V0; stav Ověřeno. |
| MUI1 | Stabilní ID oken a prvků, aktuální stav, dostupnost, revize, hierarchie, accessibility a bounds. | Ověřeno | Stabilní ID oken a prvků, aktuální stav, dostupnost, revize, hierarchie, accessibility a bounds; oblast Průřezové capability tratě; uzel MUI; ověření V2; stav Ověřeno. |
| MUI2 | Typované bezpečné open/focus/reveal pro všechna Jarvis okna a dialogy s host-owned pravidla. | Ověřeno | Typované bezpečné open/focus/reveal pro všechna Jarvis okna a dialogy s host-owned policy; oblast Průřezové capability tratě; uzel MUI; ověření V3; stav Ověřeno. |
| MUI3 | Přesné neblokující zvýraznění libovolného prvku podle skutečné geometrie, DPI, theme a accessibility. | Ověřeno | Přesné neblokující zvýraznění libovolného prvku podle skutečné geometrie, DPI, theme a accessibility; oblast Průřezové capability tratě; uzel MUI; ověření V3; stav Ověřeno. |
| MUI4 | Model navrhne validovaný krokový průvodce s odkazy na dokumentaci, kontrolou stavu a cílem kroku. | Ověřeno | Model navrhne validovaný krokový průvodce s odkazy na dokumentaci, kontrolou stavu a cílem kroku; oblast Průřezové capability tratě; uzel MUI; ověření V4; stav Ověřeno. |
| MUI5 | Další/zpět/pauza/přeskočit/konec, pozorování uživatelských kroků, revalidace a zotavení při změně UI. | Ověřeno | Další/zpět/pauza/přeskočit/konec, pozorování uživatelských kroků, revalidace a zotavení při změně UI; oblast Průřezové capability tratě; uzel MUI; ověření V5; stav Ověřeno. |
| MUI6 | Registrace budoucích a vlastních prvků Skaldy/pluginů, více jazyků, hlas a klávesnice. | Ověřeno | Registrace budoucích a vlastních prvků Skaldy/pluginů, více jazyků, hlas a klávesnice; oblast Průřezové capability tratě; uzel MUI; ověření V5; stav Ověřeno. |
| MUI7 | Fail-closed testy Unknown prvků, prompt injection, cizího okna/tenanta, modálního zámku a neschválených akcí. | Ověřeno | Fail-closed testy Unknown prvků, prompt injection, cizího okna/tenanta, modálního zámku a neschválených akcí; oblast Průřezové capability tratě; uzel MUI; ověření V5; stav Ověřeno. |
| MUI8 | Živé ověření dialogů, zvýraznění ovládání, průvodce, storna a restartu. | Implementováno – neověřeno | Živě ověřené otevření každého typu dialogu, spotlight, vícekrokový průvodce, cancel/restart/relayout a owner acceptance; oblast Průřezové capability tratě; uzel MUI; ověření V6; stav Implementováno – neověřeno. |
