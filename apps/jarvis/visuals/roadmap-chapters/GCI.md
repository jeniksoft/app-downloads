# GCI — Modelová role Jarvise pro GitHub a CI

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** GCI — Modelová role Jarvise pro GitHub a CI. Vlastníkem schválená architektura; implementace, build a runtime
- **Stav kapitoly:** Architektura
- **Souhrn:** 0/17 s implementační evidencí · 0 implementováno – neověřeno · 0 ověřeno · Architektura

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 62](../roadmap-pages/roadmap-editions-62.md) · [Zdrojové SVG](../roadmap-editions-62.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole GCI: 17. Je to kapitola 87 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| GCI0 | GCI0 — Inventura modelů, Git a CI adaptérů. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: bez předchozího řezu. | Architektura | Inventura modelů, Git a CI adaptérů; oblast Průřezové capability tratě; uzel GCI; ověření V0; stav Architektura. |
| GCI1 | GCI1 — Stabilní ID role a kompatibilita. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI0. | Architektura | Stabilní ID role a kompatibilita; oblast Průřezové capability tratě; uzel GCI; ověření V1; stav Architektura. |
| GCI2 | GCI2 — Capability manifest a benchmarky. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI1. | Architektura | Capability manifest a benchmarky; oblast Průřezové capability tratě; uzel GCI; ověření V1; stav Architektura. |
| GCI3 | GCI3 — Kormidlo routing GitOps úloh. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI2. | Architektura | Kormidlo routing GitOps úloh; oblast Průřezové capability tratě; uzel GCI; ověření V2; stav Architektura. |
| GCI4 | GCI4 — Model Library owner autorizace. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI1, GCI3. | Architektura | Model Library owner autorizace; oblast Průřezové capability tratě; uzel GCI; ověření V3; stav Architektura. |
| GCI5 | GCI5 — GitOps typed action proposals. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI3. | Architektura | GitOps typed action proposals; oblast Průřezové capability tratě; uzel GCI; ověření V2; stav Architektura. |
| GCI6 | GCI6 — Bezpečná read-only GitHub a CI diagnostika. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI5. | Architektura | Bezpečná read-only GitHub a CI diagnostika; oblast Průřezové capability tratě; uzel GCI; ověření V2; stav Architektura. |
| GCI7 | GCI7 — Host identity, scopes a credentials. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI5. | Architektura | Host identity, scopes a credentials; oblast Průřezové capability tratě; uzel GCI; ověření V2; stav Architektura. |
| GCI8 | GCI8 — Local+remote exact-file claims. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI7. | Architektura | Local+remote exact-file claims; oblast Průřezové capability tratě; uzel GCI; ověření V3; stav Architektura. |
| GCI9 | GCI9 — Actions cost/runner preflight. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI7. | Architektura | Actions cost/runner preflight; oblast Průřezové capability tratě; uzel GCI; ověření V3; stav Architektura. |
| GCI10 | GCI10 — Scoped candidate a PR publication. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI8, GCI9. | Architektura | Scoped candidate a PR publication; oblast Průřezové capability tratě; uzel GCI; ověření V3; stav Architektura. |
| GCI11 | GCI11 — CI failure-driven repair loop. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI6, GCI10. | Architektura | CI failure-driven repair loop; oblast Průřezové capability tratě; uzel GCI; ověření V4; stav Architektura. |
| GCI12 | GCI12 — Run/rerun a job evidence. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI9, GCI11. | Architektura | Run/rerun a job evidence; oblast Průřezové capability tratě; uzel GCI; ověření V4; stav Architektura. |
| GCI13 | GCI13 — Protected merge + merge queue. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI10, GCI12. | Architektura | Protected merge + merge queue; oblast Průřezové capability tratě; uzel GCI; ověření V4; stav Architektura. |
| GCI14 | GCI14 — Srovnání modelů a efektivní routování. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI2, GCI6. | Architektura | Srovnání modelů a efektivní routování; oblast Průřezové capability tratě; uzel GCI; ověření V5; stav Architektura. |
| GCI15 | GCI15 — Task Board projekce a specializované UI. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI3, GCI4. | Architektura | Task Board projekce a specializované UI; oblast Průřezové capability tratě; uzel GCI; ověření V5; stav Architektura. |
| GCI16 | GCI16 — End-to-end pilot a release acceptance. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: GCI12, GCI13, GCI14, GCI15. | Architektura | End-to-end pilot a release acceptance; oblast Průřezové capability tratě; uzel GCI; ověření V6; stav Architektura. |
