# CKT — Autonomní správce stability a údržby

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** CKT — Autonomní správce stability a údržby. Modelový návrh; implementace a runtime nejsou ověřeny.
- **Stav kapitoly:** Rozpracováno
- **Souhrn:** 1/7 s implementační evidencí · 1 implementováno – neověřeno · 0 ověřeno · Rozpracováno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 58](../roadmap-pages/roadmap-editions-58.md) · [Zdrojové SVG](../roadmap-editions-58.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole CKT: 7. Je to kapitola 82 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| CKT0 | CKT0 — inventář. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | inventář; oblast Průřezové capability tratě; uzel CKT; ověření Source SHA, konkrétní symboly/call sites, seznam `Unknown`; žádný vymyšlený průchod; stav Architektura. |
| CKT1 | CKT1 — skutečný monitor. Implementováno – neověřeno; zbývá: Živý sběr Windows událostí, nezávislý read-back ledgeru, přijetí přes Observation Bus/Worker, runtime matice restart/flood/denied a přijetí ownerem zůstávají otevřené. | Implementováno – neověřeno | skutečný monitor; oblast Průřezové capability tratě; uzel CKT; ověření Skutečné OS/Worker události, bounded bookmark/subscription/polling, fresh/stale/denied/empty/dedup/flood/restart/log-clear test, privacy scope, bez I/O v čistém evaluátoru; stav Implementováno – neověřeno. |
| CKT2 | CKT2 — autonomní admission. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | autonomní admission; oblast Průřezové capability tratě; uzel CKT; ověření Jedna reálná událost i false positive, jeden přijatý a zamítnutý job, přesná identity lineage, PolicyExecutor decision, WorkerJournal/Aegis independent read-back; restart bez duplicit; stav Architektura. |
| CKT3 | CKT3 — stabilizační R0/R1. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | stabilizační R0/R1; oblast Průřezové capability tratě; uzel CKT; ověření Simulovaný pád jedné vlastní služby vs již opravená/chybná událost, repeated failure, no-action, low-resource, cancel, cooldown, rollback a before/after QA; stav Architektura. |
| CKT4 | CKT4 — ochrana. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | ochrana; oblast Průřezové capability tratě; uzel CKT; ověření Mock incident, falešný poplach, abuse/privilege test, evidence persistence, revoke a nezávislá post-action verifikace; stav Architektura. |
| CKT5 | CKT5 — připojené systémy. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | připojené systémy; oblast Průřezové capability tratě; uzel CKT; ověření Offline/partition, stale credentials, cross-host scope, idempotence, recovery a explicitní owner stop; stav Architektura. |
| CKT6 | CKT6 — proaktivní zlepšení. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | proaktivní zlepšení; oblast Průřezové capability tratě; uzel CKT; ověření Skutečný samostatný následný goal, necyklické pokračování, nákladové limity, duplicitní/škodlivá práce zastavena, živý owner audit; stav Architektura. |
