# VG — Video generation capability

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** Samostatná schopnost tvorby videa se správou modelů a výstupů.
- **Stav kapitoly:** Implementováno – neověřeno
- **Souhrn:** 8/8 s implementační evidencí · 5 implementováno – neověřeno · 3 ověřeno · Implementováno – neověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 52](../roadmap-pages/roadmap-editions-52.md) · [Zdrojové SVG](../roadmap-editions-52.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole VG: 8. Je to kapitola 74 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| VG0 | Rozlišení zmínky o videu od skutečného příkazu ke generování. | Ověřeno | Intent a regrese mention-vs-command; oblast Průřezové capability tratě; uzel VG; ověření V2; stav Ověřeno. |
| VG1 | Jednotné rozhraní modelů a backendů pro tvorbu videí. | Ověřeno | Abstrakce providera; oblast Průřezové capability tratě; uzel VG; ověření V3; stav Ověřeno. |
| VG2 | Strukturovaný request a přijetí zdrojů. | Ověřeno | Strukturovaný request a přijetí zdrojů; oblast Průřezové capability tratě; uzel VG; ověření V3; stav Ověřeno. |
| VG3 | Artefakt, záchytný bod a provenience. | Implementováno – neověřeno | Artefakt, checkpoint a provenience; oblast Průřezové capability tratě; uzel VG; ověření V4; stav Implementováno – neověřeno. |
| VG4 | Referenční média a časové řízení. | Implementováno – neověřeno | Referenční média a časové řízení; oblast Průřezové capability tratě; uzel VG; ověření V4; stav Implementováno – neověřeno. |
| VG5 | Video QA a opravná smyčka. | Implementováno – neověřeno | Video QA a opravná smyčka; oblast Průřezové capability tratě; uzel VG; ověření V5; stav Implementováno – neověřeno. |
| VG6 | Akceptace videa podle skutečných důkazů a rozsahu povoleného vlastníkem. | Implementováno – neověřeno | Owner-facing workflow; oblast Průřezové capability tratě; uzel VG; ověření V5; stav Implementováno – neověřeno. |
| VG7 | Umístění v Konstelaci a živá akceptace. | Implementováno – neověřeno | Umístění v Konstelaci a živá akceptace; oblast Průřezové capability tratě; uzel VG; ověření V6; stav Implementováno – neověřeno. |
