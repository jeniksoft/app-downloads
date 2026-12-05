# MORPHEUS — DCMS-MORPHEUS strukturální faktorizace a adaptivní kvantizace

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** MORPHEUS — DCMS-MORPHEUS strukturální faktorizace a adaptivní kvantizace. Vlastníkem schválená
- **Stav kapitoly:** Architektura
- **Souhrn:** 0/13 s implementační evidencí · 0 implementováno – neověřeno · 0 ověřeno · Architektura

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 65](../roadmap-pages/roadmap-editions-65.md) · [Zdrojové SVG](../roadmap-editions-65.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole MORPHEUS: 13. Je to kapitola 90 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| MOR-0 | MOR-0 — Inventář FP16/BF16 a legálního artefaktu. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: bez předchozího řezu. | Architektura | Inventář FP16/BF16 a legálního artefaktu; oblast Průřezové capability tratě; uzel MORPHEUS; ověření Exact source identity, bounded resources, independent controls and a receipt are required; keep this slice NOT_RUN until measured.; stav Architektura. |
| MOR-1 | MOR-1 — Mapa citlivosti vrstev a tensorů. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: MOR-0. | Architektura | Mapa citlivosti vrstev a tensorů; oblast Průřezové capability tratě; uzel MORPHEUS; ověření Exact source identity, bounded resources, independent controls and a receipt are required; keep this slice NOT_RUN until measured.; stav Architektura. |
| MOR-2 | MOR-2 — SVD a aktivacemi řízené nízkorankové baseline. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: MOR-1. | Architektura | SVD a aktivacemi řízené nízkorankové baseline; oblast Průřezové capability tratě; uzel MORPHEUS; ověření Exact source identity, bounded resources, independent controls and a receipt are required; keep this slice NOT_RUN until measured.; stav Architektura. |
| MOR-3 | MOR-3 — Baseline Tucker, Tensor Train a Tensor Ring. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: MOR-2. | Architektura | Baseline Tucker, Tensor Train a Tensor Ring; oblast Průřezové capability tratě; uzel MORPHEUS; ověření Exact source identity, bounded resources, independent controls and a receipt are required; keep this slice NOT_RUN until measured.; stav Architektura. |
| MOR-4 | MOR-4 — Sdílené faktory a báze mezi vrstvami. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: MOR-3. | Architektura | Sdílené faktory a báze mezi vrstvami; oblast Průřezové capability tratě; uzel MORPHEUS; ověření Exact source identity, bounded resources, independent controls and a receipt are required; keep this slice NOT_RUN until measured.; stav Architektura. |
| MOR-5 | MOR-5 — Strukturální kandidáti attention a MLP. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: MOR-1. | Architektura | Strukturální kandidáti attention a MLP; oblast Průřezové capability tratě; uzel MORPHEUS; ověření Exact source identity, bounded resources, independent controls and a receipt are required; keep this slice NOT_RUN until measured.; stav Architektura. |
| MOR-6 | MOR-6 — Přesná rezidua a korekční faktory. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: MOR-2, MOR-3. | Architektura | Přesná rezidua a korekční faktory; oblast Průřezové capability tratě; uzel MORPHEUS; ověření Exact source identity, bounded resources, independent controls and a receipt are required; keep this slice NOT_RUN until measured.; stav Architektura. |
| MOR-7 | MOR-7 — Proveditelnost operátoru z kompaktních FP16 faktorů. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: MOR-6. | Architektura | Proveditelnost operátoru z kompaktních FP16 faktorů; oblast Průřezové capability tratě; uzel MORPHEUS; ověření Exact source identity, bounded resources, independent controls and a receipt are required; keep this slice NOT_RUN until measured.; stav Architektura. |
| MOR-8 | MOR-8 — Adaptivní kvantizace faktorů Q8/Q6/Q5/Q4. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: MOR-7. | Architektura | Adaptivní kvantizace faktorů Q8/Q6/Q5/Q4; oblast Průřezové capability tratě; uzel MORPHEUS; ověření Exact source identity, bounded resources, independent controls and a receipt are required; keep this slice NOT_RUN until measured.; stav Architektura. |
| MOR-9 | MOR-9 — Sekvenční versus společně optimalizovaná komprese. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: MOR-8. | Architektura | Sekvenční versus společně optimalizovaná komprese; oblast Průřezové capability tratě; uzel MORPHEUS; ověření Exact source identity, bounded resources, independent controls and a receipt are required; keep this slice NOT_RUN until measured.; stav Architektura. |
| MOR-10 | MOR-10 — Srovnané kontroly kvality, paměti a latence. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: MOR-9. | Architektura | Srovnané kontroly kvality, paměti a latence; oblast Průřezové capability tratě; uzel MORPHEUS; ověření Exact source identity, bounded resources, independent controls and a receipt are required; keep this slice NOT_RUN until measured.; stav Architektura. |
| MOR-11 | MOR-11 — Přenositelnost a negativní strukturální případy. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: MOR-10. | Architektura | Přenositelnost a negativní strukturální případy; oblast Průřezové capability tratě; uzel MORPHEUS; ověření Exact source identity, bounded resources, independent controls and a receipt are required; keep this slice NOT_RUN until measured.; stav Architektura. |
| MOR-12 | MOR-12 — Měřené Pareto rozhodnutí a kompatibilita s TALC. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: MOR-10, MOR-11. | Architektura | Měřené Pareto rozhodnutí a kompatibilita s TALC; oblast Průřezové capability tratě; uzel MORPHEUS; ověření Exact source identity, bounded resources, independent controls and a receipt are required; keep this slice NOT_RUN until measured.; stav Architektura. |
