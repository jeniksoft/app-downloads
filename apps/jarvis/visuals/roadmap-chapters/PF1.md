# PF1 — Schémata, persistence a migrace

- **Oblast:** Platformní základy
- **Popis uzlu:** Trvalé uložení, kompatibilita schémat a bezpečné převody dat s návratem.
- **Stav kapitoly:** Ověřeno
- **Souhrn:** 6/6 s implementační evidencí · 0 implementováno – neověřeno · 6 ověřeno · Ověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 1](../roadmap-pages/roadmap-editions-01.md) · [Zdrojové SVG](../roadmap-editions-01.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole PF1: 6. Je to kapitola 2 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| PF1.1 | seznam trvalých dat bez zásahu do uložených hodnot. | Ověřeno | Inventář durable schémat bez mutace; oblast Platformní základy; uzel PF1; ověření V1; stav Ověřeno. |
| PF1.2 | společný obal údajů a zkouška, že se správně načtou. | Ověřeno | Společný UI-free envelope a parser self-test; oblast Platformní základy; uzel PF1; ověření V1; stav Ověřeno. |
| PF1.3 | bezpečný zápis a zkouška po pádu. | Ověřeno | Znovupoužitelný atomický zápis s crash fixture; oblast Platformní základy; uzel PF1; ověření V1; stav Ověřeno. |
| PF1.4 | plán převodu dat bez zásahu do původní verze. | Ověřeno | Čistý plánovač migrace bez mutace dat; oblast Platformní základy; uzel PF1; ověření V1; stav Ověřeno. |
| PF1.5 | zkouška převodu na novou verzi a návratu zpět. | Ověřeno | Migrační fixture old → new → rollback; oblast Platformní základy; uzel PF1; ověření V1; stav Ověřeno. |
| PF1.6 | kontrola, že starší a novější data zůstanou kompatibilní. | Ověřeno | Napojení kompatibility schémat do LKG evidence; oblast Platformní základy; uzel PF1; ověření V1; stav Ověřeno. |
