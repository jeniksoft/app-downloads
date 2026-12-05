# MB — Master Board: sdílený časový plán a koordinace chatů

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** MB — Centrální nástěnka a Master Chat. Schválený návrh; implementace, runtime a UI nejsou ověřeny.
- **Stav kapitoly:** Architektura
- **Souhrn:** 0/13 s implementační evidencí · 0 implementováno – neověřeno · 0 ověřeno · Architektura

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 59](../roadmap-pages/roadmap-editions-59.md) · [Zdrojové SVG](../roadmap-editions-59.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole MB: 13. Je to kapitola 84 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| MB0 | MB0 — Audit existujících autorit a architektonické ADR. Pouze návrh architecture-only; runtime a produktové QA nejsou ověřeny. | Architektura | Audit existujících autorit a architektonické ADR; oblast Průřezové capability tratě; uzel MB; ověření Source-matched callsite inventory, ADR a seznam Unknown; žádná nová fronta.; stav Architektura. |
| MB1 | MB1 — Typované boardy, identity a data model. Pouze návrh architecture-only; runtime a produktové QA nejsou ověřeny. | Architektura | Typované boardy, identity a data model; oblast Průřezové capability tratě; uzel MB; ověření Schema validace bounds, identity, ID/realm mismatch, timezone a zamítnutí nedůvěryhodných polí.; stav Architektura. |
| MB2 | MB2 — Perzistence, transakční event log a recovery. Pouze návrh architecture-only; runtime a produktové QA nejsou ověřeny. | Architektura | Perzistence, transakční event log a recovery; oblast Průřezové capability tratě; uzel MB; ověření Crash, duplicate, concurrency, restart, corruption, rollback a lost-ack bez dvojích účinků.; stav Architektura. |
| MB3 | MB3 — Oprávnění a bezpečnostní enforcement. Pouze návrh architecture-only; runtime a produktové QA nejsou ověřeny. | Architektura | Oprávnění a bezpečnostní enforcement; oblast Průřezové capability tratě; uzel MB; ověření Adversarial security matrix v security contract, žádný forged owner consent ani cross-realm leak.; stav Architektura. |
| MB4 | MB4 — Deltové subscription a token-efficient context. Pouze návrh architecture-only; runtime a produktové QA nejsou ověřeny. | Architektura | Deltové subscription a token-efficient context; oblast Průřezové capability tratě; uzel MB; ověření Srovnat event log a projekci, gap resync, unauthorized read/search/export odmítnut.; stav Architektura. |
| MB5 | MB5 — Kalendářní parser a časová osa. Pouze návrh architecture-only; runtime a produktové QA nejsou ověřeny. | Architektura | Kalendářní parser a časová osa; oblast Průřezové capability tratě; uzel MB; ověření DST fold/gap, překryvy, invalid interval, canonical UTC instant a owner read-back.; stav Architektura. |
| MB6 | MB6 — Deterministické plánování a závislosti. Pouze návrh architecture-only; runtime a produktové QA nejsou ověřeny. | Architektura | Deterministické plánování a závislosti; oblast Průřezové capability tratě; uzel MB; ověření Neautorizovaný časový plán nesmí spustit job; dependencies/priority/retry/stop policy test.; stav Architektura. |
| MB7 | MB7 — Peer chat koordinace a požadavky. Pouze návrh architecture-only; runtime a produktové QA nejsou ověřeny. | Architektura | Peer chat koordinace a požadavky; oblast Průřezové capability tratě; uzel MB; ověření Izolace peer identities/parent-lineage, source evidence, denied request bez eskalace.; stav Architektura. |
| MB8 | MB8 — Integrace Task Board, CPM, ADPU a Memory. Pouze návrh architecture-only; runtime a produktové QA nejsou ověřeny. | Architektura | Integrace Task Board, CPM, ADPU a Memory; oblast Průřezové capability tratě; uzel MB; ověření Parity source/version, unverified done not promoted, redaction a export ACL.; stav Architektura. |
| MB9 | MB9 — Notifikace, připomínky a denní digest. Pouze návrh architecture-only; runtime a produktové QA nejsou ověřeny. | Architektura | Notifikace, připomínky a denní digest; oblast Průřezové capability tratě; uzel MB; ověření Exactly-once-like dedup receipt, správné potlačení v tichém režimu, ochrana lockscreen.; stav Architektura. |
| MB10 | MB10 — Master Chat a hierarchické WDUi/AWDUi. Pouze návrh architecture-only; runtime a produktové QA nejsou ověřeny. | Architektura | Master Chat a hierarchické WDUi/AWDUi; oblast Průřezové capability tratě; uzel MB; ověření Přístupná UI parita proti Core snapshot, autorizované editace a bezpečný offline fallback.; stav Architektura. |
| MB11 | MB11 — Více zařízení/realm, odolnost a migrace. Pouze návrh architecture-only; runtime a produktové QA nejsou ověřeny. | Architektura | Více zařízení/realm, odolnost a migrace; oblast Průřezové capability tratě; uzel MB; ověření Partition/reorder/replay, multiuser isolation, stale grant a neznámý stav fail closed.; stav Architektura. |
| MB12 | MB12 — E2E regresní a produktová akceptace. Pouze návrh architecture-only; runtime a produktové QA nejsou ověřeny. | Architektura | E2E regresní a produktová akceptace; oblast Průřezové capability tratě; uzel MB; ověření Perf/token rozpočet, security matrix, build, skutečný Windows UI read-back a schválení ownerem.; stav Architektura. |
