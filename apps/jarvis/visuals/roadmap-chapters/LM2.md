# LM2 — Observation Bus normalized evidence input and source adapters

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** Observation Bus sjednocuje vstupy se zdrojem, časem a důvěryhodností.
- **Stav kapitoly:** Ověřeno
- **Souhrn:** 13/13 s implementační evidencí · 0 implementováno – neověřeno · 13 ověřeno · Ověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 44](../roadmap-pages/roadmap-editions-44.md) · [Zdrojové SVG](../roadmap-editions-44.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole LM2: 13. Je to kapitola 64 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| LM2.1 | pozorování obálka identity/struktura dat. | Ověřeno | Observation envelope identity/schema; oblast Průřezové capability tratě; uzel LM2; ověření V3; stav Ověřeno. |
| LM2.2 | zdroj/provenance/aktuálnost/trust fields. | Ověřeno | source/provenance/freshness/trust fields; oblast Průřezové capability tratě; uzel LM2; ověření V3; stav Ověřeno. |
| LM2.3 | omezený payload/ref pravidla. | Ověřeno | bounded payload/ref policy; oblast Průřezové capability tratě; uzel LM2; ověření V3; stav Ověřeno. |
| LM2.4 | pozorování retention a soukromí pravidla hook. | Ověřeno | observation retention and privacy policy hook; oblast Průřezové capability tratě; uzel LM2; ověření V3; stav Ověřeno. |
| LM2.5 | system telemetry napojení. | Ověřeno | system telemetry adapter; oblast Průřezové capability tratě; uzel LM2; ověření V3; stav Ověřeno. |
| LM2.6 | repository/file change napojení. | Ověřeno | repository/file change adapter; oblast Průřezové capability tratě; uzel LM2; ověření V3; stav Ověřeno. |
| LM2.7 | public web/news pozorování napojení s untrusted-content isolation. | Ověřeno | public web/news observation adapter with untrusted-content isolation; oblast Průřezové capability tratě; uzel LM2; ověření V3; stav Ověřeno. |
| LM2.8 | stávající Ambient Presence sensor/event propojení. | Ověřeno | existing Ambient Presence sensor/event bridge; oblast Průřezové capability tratě; uzel LM2; ověření V3; stav Ověřeno. |
| LM2.9 | peer-Jarvis pozorování ingress placeholder bez spolupráce více Jarvisů oprávnění. | Ověřeno | peer-Jarvis observation ingress placeholder without federation authority; oblast Průřezové capability tratě; uzel LM2; ověření V3; stav Ověřeno. |
| LM2.10 | Omezení četnosti pozorování, odstranění duplicit a bezpečná kapacita fronty. | Ověřeno | deterministic dedup/rate-limit/backpressure; oblast Průřezové capability tratě; uzel LM2; ověření V3; stav Ověřeno. |
| LM2.11 | Trvalé ukládání pozorování jen se schváleným rozsahem a souhlasem vlastníka. | Ověřeno | restart persistence for durable observation classes only; oblast Průřezové capability tratě; uzel LM2; ověření V3; stav Ověřeno. |
| LM2.12 | Rozlišení hlášeného stavu od nezávisle ověřené skutečnosti v diagnostice. | Ověřeno | observation diagnostics and owner-facing source truth; oblast Průřezové capability tratě; uzel LM2; ověření V3; stav Ověřeno. |
| LM2.13 | Převod vnitřního stavu systému na omezená a auditovatelná pozorování. | Ověřeno | self/interoception observation adapter; oblast Průřezové capability tratě; uzel LM2; ověření V3; stav Ověřeno. |
