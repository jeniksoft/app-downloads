# OC — Edice Jarvis Open Core a veřejná hranice WDUi

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** OC — Edice Jarvis Open Core a veřejná hranice WDUi. Modelový návrh; implementace a runtime nejsou ověřeny.
- **Stav kapitoly:** Architektura
- **Souhrn:** 0/24 s implementační evidencí · 0 implementováno – neověřeno · 0 ověřeno · Architektura

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 60](../roadmap-pages/roadmap-editions-60.md) · [Zdrojové SVG](../roadmap-editions-60.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole OC: 24. Je to kapitola 85 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| OC0.1 | OC0.1 — Hranice edic a jedna autorita Core. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: bez předchozího řezu. | Architektura | Hranice edic a jedna autorita Core; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC0.2 | OC0.2 — Matice release a právních bran. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC0.1. | Architektura | Matice release a právních bran; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC0.3 | OC0.3 — Kontrakt kompatibility a komunikace. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC0.1. | Architektura | Kontrakt kompatibility a komunikace; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC1.1 | OC1.1 — Allowlist původu po souborech. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC0.2. | Architektura | Allowlist původu po souborech; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC1.2 | OC1.2 — Uzavření závislostí, assetů a značek. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC1.1. | Architektura | Uzavření závislostí, assetů a značek; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC1.3 | OC1.3 — Kontrola úniku secretů a historie. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC1.1. | Architektura | Kontrola úniku secretů a historie; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC2.1 | OC2.1 — Hranice čistého exportu WDUi. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC1.1, OC1.3. | Architektura | Hranice čistého exportu WDUi; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC2.2 | OC2.2 — Reprodukovatelné sestavení veřejného SDK. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC1.2, OC2.1. | Architektura | Reprodukovatelné sestavení veřejného SDK; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC2.3 | OC2.3 — Kompatibilita controls, skinů a nastavení. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC2.1, OC2.2. | Architektura | Kompatibilita controls, skinů a nastavení; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC3.1 | OC3.1 — Veřejný zdroj a CI Personal. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC1.3, OC2.2. | Architektura | Veřejný zdroj a CI Personal; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC3.2 | OC3.2 — Core API bez paywallu. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC0.1, OC2.2. | Architektura | Core API bez paywallu; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC3.3 | OC3.3 — Veřejné release a leakage CI. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC3.1, OC3.2. | Architektura | Veřejné release a leakage CI; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC4.1 | OC4.1 — Soukromý Module Host Team/Enterprise. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC0.1, OC3.2. | Architektura | Soukromý Module Host Team/Enterprise; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC4.2 | OC4.2 — Offline entitlement vázaný na Realm. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC0.2, OC4.1. | Architektura | Offline entitlement vázaný na Realm; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC4.3 | OC4.3 — Brány capabilities a Realm disclosure. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC3.2, OC4.1. | Architektura | Brány capabilities a Realm disclosure; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC5.1 | OC5.1 — Aktivace edice a downgrade. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC3.2, OC4.3. | Architektura | Aktivace edice a downgrade; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC5.2 | OC5.2 — Expirace, revokace a air-gap obnova. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC4.2, OC5.1. | Architektura | Expirace, revokace a air-gap obnova; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC5.3 | OC5.3 — Fixture neplatných balíků a kompatibility. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC4.2, OC5.2. | Architektura | Fixture neplatných balíků a kompatibility; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC6.1 | OC6.1 — Příspěvky a trademark policy. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC1.2, OC2.1. | Architektura | Příspěvky a trademark policy; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC6.2 | OC6.2 — Podpisy, SBOM a vulnerability lifecycle. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC1.2, OC3.3. | Architektura | Podpisy, SBOM a vulnerability lifecycle; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC6.3 | OC6.3 — HolderCo/OpCo, MDRL a právní revize. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC0.2, OC6.1. | Architektura | HolderCo/OpCo, MDRL a právní revize; oblast Průřezové capability tratě; uzel OC; ověření V1; stav Architektura. |
| OC7.1 | OC7.1 — Offline build na dvou strojích. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC2.2, OC3.1, OC6.2. | Architektura | Offline build na dvou strojích; oblast Průřezové capability tratě; uzel OC; ověření V5; stav Architektura. |
| OC7.2 | OC7.2 — Adversariální bezpečnostní a UI matice. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC4.3, OC5.3, OC7.1. | Architektura | Adversariální bezpečnostní a UI matice; oblast Průřezové capability tratě; uzel OC; ověření V5; stav Architektura. |
| OC7.3 | OC7.3 — Akceptace ownerem, bezpečností a právníky. Pouze architektonický plán; runtime a produktové QA nejsou ověřeny. Závislosti: OC7.1, OC7.2, OC6.3. | Architektura | Akceptace ownerem, bezpečností a právníky; oblast Průřezové capability tratě; uzel OC; ověření V6; stav Architektura. |
