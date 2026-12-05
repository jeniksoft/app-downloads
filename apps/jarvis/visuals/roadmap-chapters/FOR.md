# FOR — Bezpečná náhrada a oprava registrovaných funkcí Jarvise

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** FOR — Bezpečná náhrada a oprava registrovaných funkcí Jarvise. Vlastníkem schválená architektura;
- **Stav kapitoly:** Architektura
- **Souhrn:** 0/22 s implementační evidencí · 0 implementováno – neověřeno · 0 ověřeno · Architektura

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 61](../roadmap-pages/roadmap-editions-61.md) · [Zdrojové SVG](../roadmap-editions-61.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole FOR: 22. Je to kapitola 86 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| FOR0 | FOR0 — Aktuální inventura funkcí a autorit. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: bez předchozího řezu. | Architektura | Aktuální inventura funkcí a autorit; oblast Průřezové capability tratě; uzel FOR; ověření V0; stav Architektura. |
| FOR1 | FOR1 — ADR: pevný funkční registry. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR0. | Architektura | ADR: pevný funkční registry; oblast Průřezové capability tratě; uzel FOR; ověření V1; stav Architektura. |
| FOR2 | FOR2 — Typované Entry/Egress a Exit/Ingress DTO. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR1. | Architektura | Typované Entry/Egress a Exit/Ingress DTO; oblast Průřezové capability tratě; uzel FOR; ověření V1; stav Architektura. |
| FOR3 | FOR3 — Host dispatcher a bezvedlejšího efektu adaptér. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR2. | Architektura | Host dispatcher a bezvedlejšího efektu adaptér; oblast Průřezové capability tratě; uzel FOR; ověření V2; stav Architektura. |
| FOR4 | FOR4 — Protected Recovery Core non-bypass test. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR1, FOR3. | Architektura | Protected Recovery Core non-bypass test; oblast Průřezové capability tratě; uzel FOR; ověření V2; stav Architektura. |
| FOR5 | FOR5 — Provenance pouze z Jarvis Builderu. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR2, FOR4. | Architektura | Provenance pouze z Jarvis Builderu; oblast Průřezové capability tratě; uzel FOR; ověření V2; stav Architektura. |
| FOR6 | FOR6 — Immutable artefakt a manifest. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR5. | Architektura | Immutable artefakt a manifest; oblast Průřezové capability tratě; uzel FOR; ověření V2; stav Architektura. |
| FOR7 | FOR7 — Monotónní policy intersection. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR2, FOR4, FOR6. | Architektura | Monotónní policy intersection; oblast Průřezové capability tratě; uzel FOR; ověření V2; stav Architektura. |
| FOR8 | FOR8 — Izolovaný out-of-process sandbox. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR3, FOR7. | Architektura | Izolovaný out-of-process sandbox; oblast Průřezové capability tratě; uzel FOR; ověření V3; stav Architektura. |
| FOR9 | FOR9 — Zmrazený akceptační corpus. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR6, FOR7. | Architektura | Zmrazený akceptační corpus; oblast Průřezové capability tratě; uzel FOR; ověření V3; stav Architektura. |
| FOR10 | FOR10 — Atomický entry/exit dispatch. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR8, FOR9. | Architektura | Atomický entry/exit dispatch; oblast Průřezové capability tratě; uzel FOR; ověření V3; stav Architektura. |
| FOR11 | FOR11 — Shadow bez akčního práva. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR10. | Architektura | Shadow bez akčního práva; oblast Průřezové capability tratě; uzel FOR; ověření V3; stav Architektura. |
| FOR12 | FOR12 — Canary a nezávislý audit. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR11. | Architektura | Canary a nezávislý audit; oblast Průřezové capability tratě; uzel FOR; ověření V4; stav Architektura. |
| FOR13 | FOR13 — Durable aktivace a owner review. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR12. | Architektura | Durable aktivace a owner review; oblast Průřezové capability tratě; uzel FOR; ověření V4; stav Architektura. |
| FOR14 | FOR14 — LKG, quarantine a rollback. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR13. | Architektura | LKG, quarantine a rollback; oblast Průřezové capability tratě; uzel FOR; ověření V4; stav Architektura. |
| FOR15 | FOR15 — Offline resume a source confidentiality. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR5, FOR14. | Architektura | Offline resume a source confidentiality; oblast Průřezové capability tratě; uzel FOR; ověření V4; stav Architektura. |
| FOR16 | FOR16 — UI Správce servisních náhrad. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR13, FOR14. | Architektura | UI Správce servisních náhrad; oblast Průřezové capability tratě; uzel FOR; ověření V5; stav Architektura. |
| FOR17 | FOR17 — Bezpečnostní adversarial test matice. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR8, FOR14, FOR15. | Architektura | Bezpečnostní adversarial test matice; oblast Průřezové capability tratě; uzel FOR; ověření V5; stav Architektura. |
| FOR18 | FOR18 — Pilot Hermes read-only. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR12, FOR14, FOR17. | Architektura | Pilot Hermes read-only; oblast Průřezové capability tratě; uzel FOR; ověření V5; stav Architektura. |
| FOR19 | FOR19 — CI a Task Board projekce. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR0. | Architektura | CI a Task Board projekce; oblast Průřezové capability tratě; uzel FOR; ověření V5; stav Architektura. |
| FOR20 | FOR20 — Rozšíření na vybrané opravy a hardening. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR18, FOR19. | Architektura | Rozšíření na vybrané opravy a hardening; oblast Průřezové capability tratě; uzel FOR; ověření V5; stav Architektura. |
| FOR21 | FOR21 — Podepsaná release a živá owner acceptance. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: FOR16, FOR18, FOR20. | Architektura | Podepsaná release a živá owner acceptance; oblast Průřezové capability tratě; uzel FOR; ověření V6; stav Architektura. |
