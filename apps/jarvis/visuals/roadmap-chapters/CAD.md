# CAD — Modelově připravené dialogy v chatu

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** CAD — Modelově připravené dialogy v chatu. Modelový návrh; implementace a runtime nejsou ověřeny.
- **Stav kapitoly:** Rozpracováno
- **Souhrn:** 1/22 s implementační evidencí · 1 implementováno – neověřeno · 0 ověřeno · Rozpracováno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 56](../roadmap-pages/roadmap-editions-56.md) · [Zdrojové SVG](../roadmap-editions-56.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole CAD: 22. Je to kapitola 81 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| CAD0 | CAD0 — Audit a hranice zdrojů. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Inventura zdrojů je připnutá k revizi caffc5530be7db2e92252d3028beabde2ca8d129; stav aplikace za běhu není ověřen. | Architektura | Audit a hranice zdrojů; oblast Průřezové capability tratě; uzel CAD; ověření Seznam skutečných callsite; žádný nepodložený runtime claim.; stav Architektura. |
| CAD1 | CAD1 — Katalog schopností. Implementováno – neověřeno; zbývá: Ověřit hostitelem potvrzený snapshot v reálném dialogovém/modelovém call-site a následně doložit čistý source-matched build, nezávislý runtime, model/provider, vykreslení a produktové QA včetně přijetí ownerem. Aktuální prompt call-site ponechává všechny schopnosti ve stavu Unknown; dialogový binding ani uživatelská akce ověřeny nejsou. | Implementováno – neověřeno | Katalog schopností; oblast Průřezové capability tratě; uzel CAD; ověření Unknown, disabled a revoked capability nemají executable binding.; stav Implementováno – neověřeno. |
| CAD2 | CAD2 — JSON Schema proposal. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Záznam uvádí kontrolu schématu verze 2020-12 a pěti testovacích případů (5/5); stav aplikace za běhu není ověřen. | Architektura | JSON Schema proposal; oblast Průřezové capability tratě; uzel CAD; ověření Draft 2020-12 validace a adversariální fixtures.; stav Architektura. |
| CAD3 | CAD3 — Deterministický validátor. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Deterministický validátor; oblast Průřezové capability tratě; uzel CAD; ověření Malformed, duplicate, excessive a unregistered always reject.; stav Architektura. |
| CAD4 | CAD4 — Malé modely a šablony. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Malé modely a šablony; oblast Průřezové capability tratě; uzel CAD; ověření Cohort malých modelů; žádné odvozování autority z textu.; stav Architektura. |
| CAD5 | CAD5 — Host binding. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Host binding; oblast Průřezové capability tratě; uzel CAD; ověření Model-emitted IDs nejsou tokeny; stale/revoked binding disabled.; stav Architektura. |
| CAD6 | CAD6 — Transcript RichContentSlot. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Transcript RichContentSlot; oblast Průřezové capability tratě; uzel CAD; ověření Old messages stable; partial streaming and restart render inert.; stav Architektura. |
| CAD7 | CAD7 — WDUi formulář. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | WDUi formulář; oblast Průřezové capability tratě; uzel CAD; ověření Keyboard, DPI, high-contrast, accessibility, resize.; stav Architektura. |
| CAD8 | CAD8 — Lokální editace hodnot. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Lokální editace hodnot; oblast Průřezové capability tratě; uzel CAD; ověření Změny formuláře nikdy nespustí nástroj ani síť.; stav Architektura. |
| CAD9 | CAD9 — Uživatelská invokace. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Uživatelská invokace; oblast Průřezové capability tratě; uzel CAD; ověření Model, replay a syntetický background event nesmí spustit akci.; stav Architektura. |
| CAD10 | CAD10 — Trusted review. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Trusted review; oblast Průřezové capability tratě; uzel CAD; ověření Changed target/scope/values or unavailable desktop fail closed.; stav Architektura. |
| CAD11 | CAD11 — První read-only akce. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | První read-only akce; oblast Průřezové capability tratě; uzel CAD; ověření True click and read-back; zero jobs before click.; stav Architektura. |
| CAD12 | CAD12 — První vratná akce. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | První vratná akce; oblast Průřezové capability tratě; uzel CAD; ověření Negative permission, no replay, cancel, source-matched after-state.; stav Architektura. |
| CAD13 | CAD13 — Externí aplikace. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Externí aplikace; oblast Průřezové capability tratě; uzel CAD; ověření Uninstalled/changed-version/missing auth never silently executed.; stav Architektura. |
| CAD14 | CAD14 — Windows/Tyr. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Windows/Tyr; oblast Průřezové capability tratě; uzel CAD; ověření Foreign PID/HWND, wrong desktop, focus change fail closed.; stav Architektura. |
| CAD15 | CAD15 — Konstelace a remote. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Konstelace a remote; oblast Průřezové capability tratě; uzel CAD; ověření Partition, revoked peer, changed endpoint or stale lease no mutation.; stav Architektura. |
| CAD16 | CAD16 — Bezpečnostní akce. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Bezpečnostní akce; oblast Průřezové capability tratě; uzel CAD; ověření No escalation by model text, tampering and false positive require deny/review.; stav Architektura. |
| CAD17 | CAD17 — Ruční průvodce. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Ruční průvodce; oblast Průřezové capability tratě; uzel CAD; ověření Unsupported capability never receives executable action.; stav Architektura. |
| CAD18 | CAD18 — Restart, cancel, idempotence. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Restart, cancel, idempotence; oblast Průřezové capability tratě; uzel CAD; ověření Double click, crash, replay and uncertain outcome do not repeat effects.; stav Architektura. |
| CAD19 | CAD19 — Přístupnost a platformy. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Přístupnost a platformy; oblast Průřezové capability tratě; uzel CAD; ověření Tab order, high DPI, locale and multi-chat/client isolation.; stav Architektura. |
| CAD20 | CAD20 — Adverzariální QA. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Adverzariální QA; oblast Průřezové capability tratě; uzel CAD; ověření Negative tests and weak-model regression are reproducible.; stav Architektura. |
| CAD21 | CAD21 — Produkční a owner QA. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Produkční a owner QA; oblast Průřezové capability tratě; uzel CAD; ověření Windows native QA, UIA, restart, logs, provenance, owner acceptance.; stav Architektura. |
