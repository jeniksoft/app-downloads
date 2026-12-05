# EVD — Diagnostika událostí Windows a řízené opravy

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** EVD — Diagnostika událostí Windows a řízené opravy. Modelový návrh; implementace a runtime nejsou ověřeny.
- **Stav kapitoly:** Rozpracováno
- **Souhrn:** 4/10 s implementační evidencí · 4 implementováno – neověřeno · 0 ověřeno · Rozpracováno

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

Počet uzlů v kapitole EVD: 10. Je to kapitola 83 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| EVD0 | EVD0 — Source-first inventura existujícího CLI, SecurityActions, windows-ops a Observation ingressu. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Source-first inventura existujícího CLI, SecurityActions, windows-ops a Observation ingressu; oblast Průřezové capability tratě; uzel EVD; ověření Caller/capability evidence; označení již zabudovaných částí; stav Architektura. |
| EVD1 | EVD1 — Host-owned read-only event input pro pouze `System` + `Application`, minimální oprávnění, konfigurace. Implementováno – neověřeno; zbývá: Čerstvý živý capture, read-back denied/missing/empty a přijetí ownerem zůstávají otevřené. | Implementováno – neověřeno | Host-owned read-only event input pro pouze `System` + `Application`, minimální oprávnění, konfigurace; oblast Průřezové capability tratě; uzel EVD; ověření Nativní Windows events bez změny OS; denied/missing/empty správně rozlišeno; stav Implementováno – neověřeno. |
| EVD2 | EVD2 — Bookmark/checkpoint a bounded fallback query, restart/clear/rotation handling. Implementováno – neověřeno; zbývá: Nezávislý živý test restartu, clear/rotation, replay/flood a read-back checkpointu zůstává otevřený. | Implementováno – neověřeno | Bookmark/checkpoint a bounded fallback query, restart/clear/rotation handling; oblast Průřezové capability tratě; uzel EVD; ověření Žádné ztracené/nekonečně replayované změny, flood quota a restart QA; stav Implementováno – neověřeno. |
| EVD3 | EVD3 — Typed EventFact IR, provenance, redakce, channel allowlist a evidence boundary. Implementováno – neověřeno; zbývá: Nezávislý živý read-back důkazů, adversarial runtime capture a přijetí ownerem zůstávají otevřené. | Implementováno – neověřeno | Typed EventFact IR, provenance, redakce, channel allowlist a evidence boundary; oblast Průřezové capability tratě; uzel EVD; ověření Fuzz/prompt injection, credential/PII leak negatives, žádný raw log do LLM; stav Implementováno – neověřeno. |
| EVD4 | EVD4 — Korelace eventů s reálnými service/process/resource signály přes stávající LM2/LM3 a LM5. Implementováno – neověřeno; zbývá: Build a spuštění přímého/agregovaného self-testu, živá korelace EventFact s health read-backem hostitele, nezávislý runtime důkaz, přijetí výsledku Investigate přes Worker a přijetí ownerem zůstávají otevřené; tento řez opravu neprovádí. | Implementováno – neověřeno | Korelace eventů s reálnými service/process/resource signály přes stávající LM2/LM3 a LM5; oblast Průřezové capability tratě; uzel EVD; ověření Historický/falešný signál vede na `NoAction`; opakování správně dedup; stav Implementováno – neověřeno. |
| EVD5 | EVD5 — Přenést jednu potvrzenou read-only situaci do bounded `WorkCandidate` a existující Polaris→Worker admission. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Přenést jednu potvrzenou read-only situaci do bounded `WorkCandidate` a existující Polaris→Worker admission; oblast Průřezové capability tratě; uzel EVD; ověření Pozitivní i denied job, PolicyExecutor/Journal/Aegis source-matched; stav Architektura. |
| EVD6 | EVD6 — První jeden vratný vlastní R1 repair playbook s explicitním scope a rollback. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | První jeden vratný vlastní R1 repair playbook s explicitním scope a rollback; oblast Průřezové capability tratě; uzel EVD; ověření Jediná akce a nezávislé before/after; žádná restart smyčka; stav Architektura. |
| EVD7 | EVD7 — Rozšíření allowlistu na Update/WER/Defender a owner opt-in Security; UI incident panel. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Rozšíření allowlistu na Update/WER/Defender a owner opt-in Security; UI incident panel; oblast Průřezové capability tratě; uzel EVD; ověření Separátní ACL/PII/security scope a dostupnost kanálů; stav Architektura. |
| EVD8 | EVD8 — Konfigurace nízkonákladových intervalů/retence, on-battery/game pressure a host stop/revoke. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Konfigurace nízkonákladových intervalů/retence, on-battery/game pressure a host stop/revoke; oblast Průřezové capability tratě; uzel EVD; ověření Latence, CPU/RAM/disk, sleep/resume, user-impact baseline; stav Architektura. |
| EVD9 | EVD9 — Reálné nativní Windows QA a volitelné CKT5 enrolled endpoint end-to-end. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. | Architektura | Reálné nativní Windows QA a volitelné CKT5 enrolled endpoint end-to-end; oblast Průřezové capability tratě; uzel EVD; ověření Restart/flood/denied/partition, source+binary SHA, owner acceptance; remote only with scoped authorization; stav Architektura. |
