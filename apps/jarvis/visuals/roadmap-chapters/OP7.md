# OP7 — Tyr isolated computer control

- **Oblast:** Volitelné tratě
- **Popis uzlu:** Tyr ovládá počítač jen přes ověřená rozhraní a schválené akce.
- **Stav kapitoly:** Implementováno – neověřeno
- **Souhrn:** 11/11 s implementační evidencí · 3 implementováno – neověřeno · 8 ověřeno · Implementováno – neověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 25](../roadmap-pages/roadmap-editions-25.md) · [Zdrojové SVG](../roadmap-editions-25.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole OP7: 11. Je to kapitola 32 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| OP7.1 | Základ typovaného protokolu. | Ověřeno | Základ typovaného protokolu; oblast Volitelné tratě; uzel OP7; ověření V2; stav Ověřeno. |
| OP7.2 | Prověření identity a izolace. | Ověřeno | Prověření identity a izolace; oblast Volitelné tratě; uzel OP7; ověření V2; stav Ověřeno. |
| OP7.3 | Prostředník, který při práci vynucuje bezpečnostní pravidla. | Ověřeno | Policy broker; oblast Volitelné tratě; uzel OP7; ověření V2; stav Ověřeno. |
| OP7.4 | Harness sémantických akcí. | Ověřeno | Harness sémantických akcí; oblast Volitelné tratě; uzel OP7; ověření V3; stav Ověřeno. |
| OP7.5 | Izolovaný fallback fyzického vstupu. | Ověřeno | Izolovaný fallback fyzického vstupu; oblast Volitelné tratě; uzel OP7; ověření V3; stav Ověřeno. |
| OP7.6 | Adaptér Codexu. Jarvis bude umět bezpečně pozorovat a ovládat připojené zařízení jen v povolených mezích. | Ověřeno | Adaptér Codexu; oblast Volitelné tratě; uzel OP7; ověření V3; stav Ověřeno. |
| OP7.7 | Adaptér Jarvise. | Ověřeno | Adaptér Jarvise; oblast Volitelné tratě; uzel OP7; ověření V3; stav Ověřeno. |
| OP7.8 | Matice skutečných aplikací. | Implementováno – neověřeno | Matice skutečných aplikací; oblast Volitelné tratě; uzel OP7; ověření V5; stav Implementováno – neověřeno. |
| OP7.9 | Zpevnění pro vydání. | Implementováno – neověřeno | Zpevnění pro vydání; oblast Volitelné tratě; uzel OP7; ověření V6; stav Implementováno – neověřeno. |
| OP7.10 | Obecný Tyr Desktop host input s jedním standing povolením aplikace do odvolání pouze uživatelem. | Ověřeno | Obecný Tyr Desktop host input s jedním standing povolením aplikace do odvolání pouze uživatelem; oblast Volitelné tratě; uzel OP7; ověření V5; stav Ověřeno. |
| OP7.11 | CLI Tyr.exe provádí TCC v jediném procesu; Jarvis poskytuje pouze WorkerJournal endpoint. | Implementováno – neověřeno | CLI Tyr.exe provádí TCC v jediném procesu; Jarvis poskytuje pouze WorkerJournal endpoint; oblast Volitelné tratě; uzel OP7; ověření V3; stav Implementováno – neověřeno. |
