# G3D — Kreativní 3D generování a parametrické CAD Jarvise

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** G3D — Kreativní 3D generování a parametrické CAD Jarvise. Vlastníkem schválená architektura; implementace,
- **Stav kapitoly:** Architektura
- **Souhrn:** 0/15 s implementační evidencí · 0 implementováno – neověřeno · 0 ověřeno · Architektura

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 63](../roadmap-pages/roadmap-editions-63.md) · [Zdrojové SVG](../roadmap-editions-63.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole G3D: 15. Je to kapitola 88 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| G3D0 | G3D0 — Audit zdrojů a ADR. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: bez předchozího řezu. | Architektura | Audit zdrojů a ADR; oblast Průřezové capability tratě; uzel G3D; ověření source hashes, callsite map, collision map and Unknown list; stav Architektura. |
| G3D1 | G3D1 — Role pools a migrace. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D0. | Architektura | Role pools a migrace; oblast Průřezové capability tratě; uzel G3D; ověření roundtrip, unknown-ID denial and revoke tests; stav Architektura. |
| G3D2 | G3D2 — Capability a artifactní schema. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D1. | Architektura | Capability a artifactní schema; oblast Průřezové capability tratě; uzel G3D; ověření canonical identity, version and runner/format rejection; P2.3 v1 unchanged; stav Architektura. |
| G3D3 | G3D3 — Admission, licence, náklad a sandbox. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D0, G3D2. | Architektura | Admission, licence, náklad a sandbox; oblast Průřezové capability tratě; uzel G3D; ověření EU licence, generated-code and budget negative tests; stav Architektura. |
| G3D4 | G3D4 — Generated3DArtifactV1. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D2, G3D3. | Architektura | Generated3DArtifactV1; oblast Průřezové capability tratě; uzel G3D; ověření corrupt input, external ref, bomb, unit and tamper rejection; stav Architektura. |
| G3D5 | G3D5 — Validátory meshů. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D4. | Architektura | Validátory meshů; oblast Průřezové capability tratě; uzel G3D; ověření finite geometry, indices, UV, bones, bounds and conditional watertightness; stav Architektura. |
| G3D6 | G3D6 — Lokální image-to-mesh pilot. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D3, G3D4, G3D5. | Architektura | Lokální image-to-mesh pilot; oblast Průřezové capability tratě; uzel G3D; ověření real measured GPU result or bounded unsupported outcome; stav Architektura. |
| G3D7 | G3D7 — Koncept, text, UV a PBR. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D6. | Architektura | Koncept, text, UV a PBR; oblast Průřezové capability tratě; uzel G3D; ověření approved reference and asset checks without unapproved API; stav Architektura. |
| G3D8 | G3D8 — Sandboxovaný CAD B-Rep. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D3, G3D4. | Architektura | Sandboxovaný CAD B-Rep; oblast Průřezové capability tratě; uzel G3D; ověření reproducible real STEP solid with no network or host filesystem; stav Architektura. |
| G3D9 | G3D9 — CAD rozměry a sestavy. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D8. | Architektura | CAD rozměry a sestavy; oblast Průřezové capability tratě; uzel G3D; ověření tolerance, reopen/rebuild, boolean and interference tests; stav Architektura. |
| G3D10 | G3D10 — Scéna, rigging a assembly. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D5, G3D7, G3D9. | Architektura | Scéna, rigging a assembly; oblast Průřezové capability tratě; uzel G3D; ověření finite DAG/transforms, weights and joint constraints; stav Architektura. |
| G3D11 | G3D11 — RCH/WDUi preview a export. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D4, G3D5, G3D8. | Architektura | RCH/WDUi preview a export; oblast Průřezové capability tratě; uzel G3D; ověření render/fallback, consent/receipt and accessibility; stav Architektura. |
| G3D12 | G3D12 — Benchmark a model ladder. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D6, G3D9. | Architektura | Benchmark a model ladder; oblast Průřezové capability tratě; uzel G3D; ověření quality, CAD exactness, latency, VRAM, cost and negative results; stav Architektura. |
| G3D13 | G3D13 — Volitelný provider a Compute Broker. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D12. | Architektura | Volitelný provider a Compute Broker; oblast Průřezové capability tratě; uzel G3D; ověření privacy, territory, retention, ACL, cancel and measured cost; stav Architektura. |
| G3D14 | G3D14 — E2E hardening a owner acceptance. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: G3D11, G3D12, G3D13. | Architektura | E2E hardening a owner acceptance; oblast Průřezové capability tratě; uzel G3D; ověření verified install/CI/restart and no duplicate job or release; stav Architektura. |
