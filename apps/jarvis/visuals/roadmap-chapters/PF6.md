# PF6 — Capability health degraded and quarantine states

- **Oblast:** Platformní základy
- **Popis uzlu:** Detekce degradace, zdravotní stavy a karanténa vadných schopností.
- **Stav kapitoly:** Ověřeno
- **Souhrn:** 5/5 s implementační evidencí · 0 implementováno – neověřeno · 5 ověřeno · Ověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 3](../roadmap-pages/roadmap-editions-03.md) · [Zdrojové SVG](../roadmap-editions-03.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole PF6: 5. Je to kapitola 7 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| PF6.1 | closed schopnost-stav dostupnosti pravidla, aktuálnost a omezený oprávnění serialization. | Ověřeno | closed capability-health vocabulary, freshness and bounded authority serialization; oblast Platformní základy; uzel PF6; ověření V3; stav Ověřeno. |
| PF6.2 | spolehlivý Ollama poskytovatel-stav dostupnosti napojení over stávající setup-readiness ověřitelné údaje. | Ověřeno | deterministic Ollama provider-health adapter over existing setup-readiness evidence; oblast Platformní základy; uzel PF6; ověření V3; stav Ověřeno. |
| PF6.3 | jen pro čtení aggregate stav dostupnosti přehled s member reasons a quarantine dimension. | Ověřeno | read-only aggregate health projection with member reasons and quarantine dimension; oblast Platformní základy; uzel PF6; ověření V3; stav Ověřeno. |
| PF6.4 | degraded-fallback eligibility zkouška bez selector nebo provedení oprávnění. | Ověřeno | degraded-fallback eligibility fixture without selector or execution authority; oblast Platformní základy; uzel PF6; ověření V3; stav Ověřeno. |
| PF6.5 | orthogonal quarantine-separation zkouška for schopnost stav dostupnosti a artifact trust. | Ověřeno | orthogonal quarantine-separation fixture for capability health and artifact trust; oblast Platformní základy; uzel PF6; ověření V3; stav Ověřeno. |
