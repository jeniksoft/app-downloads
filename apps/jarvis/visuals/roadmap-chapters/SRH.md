# SRH — Incident-triggered service recovery and support handoff

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** Rozpoznání incidentu, servisní obnova a bezpečné předání podpoře.
- **Stav kapitoly:** Ověřeno
- **Souhrn:** 9/9 s implementační evidencí · 0 implementováno – neověřeno · 9 ověřeno · Ověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 54](../roadmap-pages/roadmap-editions-54.md) · [Zdrojové SVG](../roadmap-editions-54.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole SRH: 9. Je to kapitola 78 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| SRH0 | Inventář existující diagnostiky, Repair Capsules, ticketů a chybových signálů. | Ověřeno | Inventář existující diagnostiky, Repair Capsules, ticketů a chybových signálů; oblast Průřezové capability tratě; uzel SRH; ověření V0; stav Ověřeno. |
| SRH1 | jednoznačný detektor blokujících/opakovaných chyb, digest podpisu, aktuálnost a externí pravidla. | Ověřeno | Typovaný detektor blokujících/opakovaných chyb, digest podpisu, aktuálnost a externí policy; oblast Průřezové capability tratě; uzel SRH; ověření V2; stav Ověřeno. |
| SRH2 | Ověření skutečné dostupnosti kapslí, kompatibility, podpisu, stavu rollbacku a fallbacku. | Ověřeno | Ověření skutečné dostupnosti kapslí, kompatibility, podpisu, stavu rollbacku a fallbacku; oblast Průřezové capability tratě; uzel SRH; ověření V3; stav Ověřeno. |
| SRH3 | Skutečná tlačítka v chatu pro opravy, požadavek na podporu a odložení s host-owned action IDs a přístupností. | Ověřeno | Skutečná tlačítka v chatu pro opravy, ticket a odložení s host-owned action IDs a přístupností; oblast Průřezové capability tratě; uzel SRH; ověření V4; stav Ověřeno. |
| SRH4 | Ownerem potvrzená servisní cesta přes stávající OP5 workflow, beze změny oprávnění. | Ověřeno | Ownerem potvrzená servisní cesta přes stávající OP5 workflow, beze změny oprávnění; oblast Průřezové capability tratě; uzel SRH; ověření V5; stav Ověřeno. |
| SRH5 | Kliknutí připraví chráněný požadavek na podporu draft, nabídne výběr ověřitelné údaje/review a oddělí finální souhlas k odeslání. | Ověřeno | Kliknutí připraví chráněný ticket draft, nabídne výběr evidence/review a oddělí finální souhlas k odeslání; oblast Průřezové capability tratě; uzel SRH; ověření V5; stav Ověřeno. |
| SRH6 | Lokalizovaná hostitelská nouzová nabídka při selhání modelu/sítě s lokálním exportem. | Ověřeno | Lokalizovaná hostitelská nouzová nabídka při selhání modelu/sítě s lokálním exportem; oblast Průřezové capability tratě; uzel SRH; ověření V5; stav Ověřeno. |
| SRH7 | Deduplicitní incident receipts, cooldown, respektování odložení a po restartu bez smyček. | Ověřeno | Deduplicitní incident receipts, cooldown, respektování odložení a po restartu bez smyček; oblast Průřezové capability tratě; uzel SRH; ověření V5; stav Ověřeno. |
| SRH8 | Testy bezpečnosti, servisních tlačítek a kompatibility servisních kapslí. | Ověřeno | Bezpečnostní a regresní matice, reálná UI tlačítka, kompatibilita kapslí a live owner acceptance; oblast Průřezové capability tratě; uzel SRH; ověření V6; stav Ověřeno. |
