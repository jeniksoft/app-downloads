# LM4 — Significance Evaluator and Attention Scheduler

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** Hodnocení významu událostí určuje omezenou frontu pozornosti.
- **Stav kapitoly:** Ověřeno
- **Souhrn:** 13/13 s implementační evidencí · 0 implementováno – neověřeno · 13 ověřeno · Ověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 46](../roadmap-pages/roadmap-editions-46.md) · [Zdrojové SVG](../roadmap-editions-46.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole LM4: 13. Je to kapitola 66 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| LM4.1 | posouzení, zda je nová informace důležitá. | Ověřeno | significance input schema; oblast Průřezové capability tratě; uzel LM4; ověření V4; stav Ověřeno. |
| LM4.2 | kontrola, zda je informace vážná, naléhavá, důvěryhodná a aktuální. | Ověřeno | deterministic severity/urgency/confidence/freshness gates; oblast Průřezové capability tratě; uzel LM4; ověření V4; stav Ověřeno. |
| LM4.3 | určení, jak moc informace pomůže majiteli a jeho cíli. | Ověřeno | owner/goal relevance scoring hook; oblast Průřezové capability tratě; uzel LM4; ověření V4; stav Ověřeno. |
| LM4.4 | spravedlivé pořadí, čemu se má Jarvis věnovat. | Ověřeno | attention queue with bounded priority; oblast Průřezové capability tratě; uzel LM4; ověření V4; stav Ověřeno. |
| LM4.5 | poznání, kdy lze bezpečně přerušit právě běžící práci. | Ověřeno | preemption eligibility classifier; oblast Průřezové capability tratě; uzel LM4; ověření V4; stav Ověřeno. |
| LM4.6 | uložení bodu, od kterého lze po přerušení pokračovat. | Ověřeno | checkpoint-before-preempt integration; oblast Průřezové capability tratě; uzel LM4; ověření V4; stav Ověřeno. |
| LM4.7 | bezpečné pokračování v práci po přerušení. | Ověřeno | resume-after-preempt integration; oblast Průřezové capability tratě; uzel LM4; ověření V4; stav Ověřeno. |
| LM4.8 | ochrana čekajících úloh před přehlížením. | Ověřeno | starvation prevention / aging; oblast Průřezové capability tratě; uzel LM4; ověření V4; stav Ověřeno. |
| LM4.9 | oddělení upozornění od pořadí skutečné práce. | Ověřeno | quiet-hours/notification separation from execution priority; oblast Průřezové capability tratě; uzel LM4; ověření V4; stav Ověřeno. |
| LM4.10 | bezpečné zvládnutí kritické situace bez obcházení oprávnění. | Ověřeno | critical-situation fixture without authority bypass; oblast Průřezové capability tratě; uzel LM4; ověření V4; stav Ověřeno. |
| LM4.11 | omezený homeostatický drive jako ověřitelné údaje pozornosti. | Ověřeno | omezený homeostatický drive jako evidence pozornosti; oblast Průřezové capability tratě; uzel LM4; ověření V3; stav Ověřeno. |
| LM4.12 | behavior arbiter s hysteresis, deduplikací a aging. | Ověřeno | behavior arbiter s hysteresis, deduplikací a aging; oblast Průřezové capability tratě; uzel LM4; ověření V4; stav Ověřeno. |
| LM4.13 | klasifikátor způsobilosti reflexu R0/R1/R2. | Ověřeno | klasifikátor způsobilosti reflexu R0/R1/R2; oblast Průřezové capability tratě; uzel LM4; ověření V4; stav Ověřeno. |
