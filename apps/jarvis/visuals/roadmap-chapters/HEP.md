# HEP — Hephaistos virtuální síťová a multi-instance QA laboratoř Jarvise

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** HEP — Hephaistos virtuální síťová a multi-instance QA laboratoř Jarvise. Vlastníkem schválená architektura;
- **Stav kapitoly:** Architektura
- **Souhrn:** 0/10 s implementační evidencí · 0 implementováno – neověřeno · 0 ověřeno · Architektura

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 68](../roadmap-pages/roadmap-editions-68.md) · [Zdrojové SVG](../roadmap-editions-68.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole HEP: 10. Je to kapitola 93 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| HEP0 | HEP0 — Inventura existující QA infrastruktury. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: bez předchozího řezu. | Architektura | Inventura existující QA infrastruktury; oblast Průřezové capability tratě; uzel HEP; ověření V0; stav Architektura. |
| HEP1 | HEP1 — L1 procesní a modelové mock uzly. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: HEP0. | Architektura | L1 procesní a modelové mock uzly; oblast Průřezové capability tratě; uzel HEP; ověření V1; stav Architektura. |
| HEP2 | HEP2 — L1 fault engine a síťové profily. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: HEP1. | Architektura | L1 fault engine a síťové profily; oblast Průřezové capability tratě; uzel HEP; ověření V1; stav Architektura. |
| HEP3 | HEP3 — Topology registry a headless lifecycle. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: HEP0, HEP1, HEP2. | Architektura | Topology registry a headless lifecycle; oblast Průřezové capability tratě; uzel HEP; ověření V1; stav Architektura. |
| HEP4 | HEP4 — Integrační matice Jarvis komponent. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: HEP3. | Architektura | Integrační matice Jarvis komponent; oblast Průřezové capability tratě; uzel HEP; ověření V2; stav Architektura. |
| HEP5 | HEP5 — Regresní, zátěžové a dlouhodobé běhy. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: HEP4. | Architektura | Regresní, zátěžové a dlouhodobé běhy; oblast Průřezové capability tratě; uzel HEP; ověření V2; stav Architektura. |
| HEP6 | HEP6 — L2 adaptér Windows VM. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: HEP3, HEP4, HEP5. | Architektura | L2 adaptér Windows VM; oblast Průřezové capability tratě; uzel HEP; ověření V3; stav Architektura. |
| HEP7 | HEP7 — Adaptéry GNS3 NetEm Toxiproxy. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: HEP2, HEP6. | Architektura | Adaptéry GNS3 NetEm Toxiproxy; oblast Průřezové capability tratě; uzel HEP; ověření V3; stav Architektura. |
| HEP8 | HEP8 — Editor topologie a live fault control. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: HEP4, HEP7. | Architektura | Editor topologie a live fault control; oblast Průřezové capability tratě; uzel HEP; ověření V4; stav Architektura. |
| HEP9 | HEP9 — L3 fyzická validace a cross-project packaging. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: HEP6, HEP7, HEP8. | Architektura | L3 fyzická validace a cross-project packaging; oblast Průřezové capability tratě; uzel HEP; ověření V5; stav Architektura. |
