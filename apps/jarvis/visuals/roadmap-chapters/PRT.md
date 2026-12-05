# PRT — PROTEUS — strukturální profily WDUi pro Jarvise

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** PRT — PROTEUS — strukturální profily WDUi pro Jarvise. Modelový návrh; implementace a runtime nejsou ověřeny.
- **Stav kapitoly:** Architektura
- **Souhrn:** 0/16 s implementační evidencí · 0 implementováno – neověřeno · 0 ověřeno · Architektura

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 67](../roadmap-pages/roadmap-editions-67.md) · [Zdrojové SVG](../roadmap-editions-67.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole PRT: 16. Je to kapitola 92 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| PRT-00 | PRT-00 — Zdrojový inventář a rozhodovací záznam. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Zdrojový inventář a rozhodovací záznam; oblast Průřezové capability tratě; uzel PRT; ověření Inventory receipt lists every source family, owner, status, dependency and evidence boundary; drift test fails on an unregistered capability or second control tree.; stav Architektura. |
| PRT-01 | PRT-01 — Typová registr funkcí, příkazů a nastavení. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Typová registr funkcí, příkazů a nastavení; oblast Průřezové capability tratě; uzel PRT; ověření Schema and resolver reject unknown IDs, authority changes, invalid versions and missing fallback while preserving a common safe route.; stav Architektura. |
| PRT-02 | PRT-02 — Verzovaný deklarativní profilový manifest. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Verzovaný deklarativní profilový manifest; oblast Průřezové capability tratě; uzel PRT; ověření Manifest validator is deterministic, schema-versioned and rejects code, URL, DLL, script, shader and unbounded geometry payloads.; stav Architektura. |
| PRT-03 | PRT-03 — Composer profilu nad jediným WDUi stromem. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Composer profilu nad jediným WDUi stromem; oblast Průřezové capability tratě; uzel PRT; ověření The same typed control tree is used by all profiles; focus, UIA, input, clipping, skin and lifecycle remain WDUi-owned.; stav Architektura. |
| PRT-04 | PRT-04 — Transakční hot-switch a migrace stavu. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Transakční hot-switch a migrace stavu; oblast Průřezové capability tratě; uzel PRT; ověření Prepare/validate/commit/rollback is atomic and emits a digest-bound receipt with independent read-back.; stav Architektura. |
| PRT-05 | PRT-05 — Referenční profily Hestia a Echo. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Referenční profily Hestia a Echo; oblast Průřezové capability tratě; uzel PRT; ověření Both profiles expose every authorized function through distinct navigation without changing authority.; stav Architektura. |
| PRT-06 | PRT-06 — Provozní profily Hephaestus a Olympus. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Provozní profily Hephaestus a Olympus; oblast Průřezové capability tratě; uzel PRT; ověření Docking, panes, dashboard and configuration surfaces reuse WDUi docking/virtualization and existing Master Board data contracts.; stav Architektura. |
| PRT-07 | PRT-07 — Pracovní prostory Athena, Daedalus a Ariadne. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Pracovní prostory Athena, Daedalus a Ariadne; oblast Průřezové capability tratě; uzel PRT; ověření Canvas nodes, knowledge links and wizard steps are typed surfaces; workflow admission still uses Core/PolicyExecutor/Worker.; stav Architektura. |
| PRT-08 | PRT-08 — Zařízení profilu Hermes a Helios. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Zařízení profilu Hermes a Helios; oblast Průřezové capability tratě; uzel PRT; ověření Device adapters only project typed state; microphone, voice and remote input status is visible and revocable.; stav Architektura. |
| PRT-09 | PRT-09 — Prostorový profil Aether a GPU fallback. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Prostorový profil Aether a GPU fallback; oblast Průřezové capability tratě; uzel PRT; ověření Scene data remains typed and host-owned; GPU/device loss produces a static poster or 2D semantic tree without action loss.; stav Architektura. |
| PRT-10 | PRT-10 — WYSIWYG editor profilů. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | WYSIWYG editor profilů; oblast Průřezové capability tratě; uzel PRT; ověření Preview is isolated from live effects; commit is explicit, validated and reversible.; stav Architektura. |
| PRT-11 | PRT-11 — Dědičnost, hybridní profily a varianty. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Dědičnost, hybridní profily a varianty; oblast Průřezové capability tratě; uzel PRT; ověření Composition is cycle-free, digestable and never widens scope, permissions or settings ownership.; stav Architektura. |
| PRT-12 | PRT-12 — AI návrhy profilů a hostitelské review. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | AI návrhy profilů a hostitelské review; oblast Průřezové capability tratě; uzel PRT; ověření Model output is untrusted data and cannot create bindings, credentials, policy grants or hidden actions.; stav Architektura. |
| PRT-13 | PRT-13 — Komunitní balíčky a vývojářské SDK. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Komunitní balíčky a vývojářské SDK; oblast Průřezové capability tratě; uzel PRT; ověření Import is sandboxed data validation; publication remains a separate legal/release gate and private source stays private.; stav Architektura. |
| PRT-14 | PRT-14 — AWDUi a budoucí platformní adaptéry. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | AWDUi a budoucí platformní adaptéry; oblast Průřezové capability tratě; uzel PRT; ověření Platform adapters declare applicability, supported controls, fallback and native lifecycle/accessibility semantics.; stav Architektura. |
| PRT-15 | PRT-15 — Riziková QA matice profilů a přijetí ownerem. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Riziková QA matice profilů a přijetí ownerem; oblast Průřezové capability tratě; uzel PRT; ověření Every claimed PASS carries route, result, durable event/receipt, target effect, read-back and semantic check; unknown or not-run gates stay open.; stav Architektura. |
