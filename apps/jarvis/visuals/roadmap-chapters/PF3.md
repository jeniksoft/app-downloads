# PF3 — Secrets and credential boundary

- **Oblast:** Platformní základy
- **Popis uzlu:** Přístup k tajemstvím vyžaduje ověřeného vlastníka a souhlas.
- **Stav kapitoly:** Ověřeno
- **Souhrn:** 15/15 s implementační evidencí · 0 implementováno – neověřeno · 15 ověřeno · Ověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 2](../roadmap-pages/roadmap-editions-02.md) · [Zdrojové SVG](../roadmap-editions-02.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole PF3: 15. Je to kapitola 4 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| PF3.1 | kontrola celé cesty práce s přístupovými údaji. | Ověřeno | credential flow audit; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.2 | jednoznačné typy přístupových údajů. | Ověřeno | CredentialRef types; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.3 | bezpečné místní uložení přístupových údajů. | Ověřeno | local protected store adapter; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.4 | nalezení správného účtu i při použití přezdívky. | Ověřeno | exact alias resolution; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.5 | zkouška, že citlivé údaje zůstanou skryté. | Ověřeno | redaction regression; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.6 | zkouška odvolání a bezpečné výměny přístupu. | Ověřeno | revoke rotate fixture; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.7 | kontrola souhlasu před použitím přístupu. | Ověřeno | credential consent assurance; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.8 | bezpečné uložení přístupů k účtu Windows. | Ověřeno | Windows user credential store; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.9 | provedení přístupu jen pro přesně určený účet. | Ověřeno | exact credential executor; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.10 | jasná hranice přihlašování přes Windows. | Ověřeno | Windows login provider boundary; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.11 | šifrované sdílení Jarvise bez odhalení tajemství. | Ověřeno | encrypted Jarvis sharing; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.12 | Bezpečné propojení se správcem hesel v prohlížeči. | Ověřeno | browser password manager bridge; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.13 | bezpečný převod a obnova přístupových údajů. | Ověřeno | credential transfer and recovery; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.14 | registrace přístupu a kontrola, že byl správně načten. | Ověřeno | credential native-host registration and read-back; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
| PF3.15 | broker credentialu PLS2 a předání tajemství pouze procesu hosta. | Ověřeno | PLS2 host credential broker and process-scoped injection; oblast Platformní základy; uzel PF3; ověření V2; stav Ověřeno. |
