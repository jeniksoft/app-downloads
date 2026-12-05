# LM3 — Evidence Fusion and Local World Situation Model

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** Slučování ověřených pozorování do aktuálního modelu okolní situace.
- **Stav kapitoly:** Ověřeno
- **Souhrn:** 10/10 s implementační evidencí · 0 implementováno – neověřeno · 10 ověřeno · Ověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 45](../roadmap-pages/roadmap-editions-45.md) · [Zdrojové SVG](../roadmap-editions-45.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole LM3: 10. Je to kapitola 65 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| LM3.1 | váže omezený entity ID, subject ID, uzavřený druh entity a revizi identity na ověřenou pozorování obálka. | Ověřeno | entity/subject identity binding; oblast Průřezové capability tratě; uzel LM3; ověření V2; stav Ověřeno. |
| LM3.2 | validuje digest-pouze kandidáta situace nad identitou. | Ověřeno | situation candidate schema; oblast Průřezové capability tratě; uzel LM3; ověření V2; stav Ověřeno. |
| LM3.3 | validuje nejvýše čtyři digest-pouze linky ověřitelné údaje nad kandidátem a vyžaduje odlišné skupiny nezávislosti. | Ověřeno | evidence link set with independent-source semantics; oblast Průřezové capability tratě; uzel LM3; ověření V2; stav Ověřeno. |
| LM3.4 | odvozuje omezené strukturální score jistota, bucket aktuálnost a třídu consistency nad ověřenými linky z explicitních měření volajícího. | Ověřeno | confidence/freshness/consistency derivation; oblast Průřezové capability tratě; uzel LM3; ověření V2; stav Ověřeno. |
| LM3.5 | klasifikuje explicitně ověřený rozpor nad jako návrh, suspect nebo resolved. | Ověřeno | contradiction handling: candidate/suspect/resolved; oblast Průřezové capability tratě; uzel LM3; ověření V2; stav Ověřeno. |
| LM3.6 | Ověřený rozpor se promítne jen do příslušné konverzace, pracovního prostoru nebo zařízení. | Ověřeno | LocalWorldState bounded projection; oblast Průřezové capability tratě; uzel LM3; ověření V2; stav Ověřeno. |
| LM3.7 | promítá jeden ověřený životní cyklus stav a přechod nad lokálním read-modelem. | Ověřeno | situation lifecycle: candidate/active/aging/resolved/invalidated; oblast Průřezové capability tratě; uzel LM3; ověření V2; stav Ověřeno. |
| LM3.8 | jedno omezené levné nové ověření měření od hostitele nad ověřeným životní cyklus read-modelem. | Ověřeno | cheap revalidation hook; oblast Průřezové capability tratě; uzel LM3; ověření V2; stav Ověřeno. |
| LM3.9 | odděluje ověřenou historickou ověřené údaje od aktuální-stav způsobilosti nad. | Ověřeno | historical truth vs current-state distinction; oblast Průřezové capability tratě; uzel LM3; ověření V2; stav Ověřeno. |
| LM3.10 | Čtecí model situace z ověřených důkazů se zpětnou kontrolou po restartu. | Ověřeno | restart reconstruction from durable evidence without replaying actions; oblast Průřezové capability tratě; uzel LM3; ověření V2; stav Ověřeno. |
