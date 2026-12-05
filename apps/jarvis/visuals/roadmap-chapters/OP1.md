# OP1 — Hermes local facade

- **Oblast:** Volitelné tratě
- **Popis uzlu:** Hermes zpřístupňuje lokální funkce ověřeným klientům.
- **Stav kapitoly:** Rozpracováno
- **Souhrn:** 14/25 s implementační evidencí · 1 implementováno – neověřeno · 13 ověřeno · Rozpracováno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 18](../roadmap-pages/roadmap-editions-18.md) · [Zdrojové SVG](../roadmap-editions-18.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole OP1: 25. Je to kapitola 26 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| OP1.1 | pravidla a hranice Hermesu. | Ověřeno | Kontrakt a hranice Hermesu; oblast Volitelné tratě; uzel OP1; ověření V1; stav Ověřeno. |
| OP1.2 | Lokální jen pro čtení brána. | Ověřeno | Lokální read-only brána; oblast Volitelné tratě; uzel OP1; ověření V3; stav Ověřeno. |
| OP1.3 | Omezený jen pro čtení replay chatu a událostí. | Ověřeno | Omezený read-only replay chatu a událostí; oblast Volitelné tratě; uzel OP1; ověření V3; stav Ověřeno. |
| OP1.4 | Cíle, schválení a řízení. | Ověřeno | Cíle, schválení a řízení; oblast Volitelné tratě; uzel OP1; ověření V5; stav Ověřeno. |
| OP1.4.1 | Typované akce navržené modelem s kontrolou pravidel a ověřením výsledku. | Ověřeno | Model-led typované akce s policy branou a read-backem; oblast Volitelné tratě; uzel OP1; ověření V3; stav Ověřeno. |
| OP1.4.2 | Katalog textů rozhraní pro uživatele s řízenými úpravami. | Ověřeno | Externí katalog owner-facing UI textů s ručními a modelově řízenými override; oblast Volitelné tratě; uzel OP1; ověření V3; stav Ověřeno. |
| OP1.5 | Mobilní klient a mini-panel. | Ověřeno | Mobilní klient a mini-panel; oblast Volitelné tratě; uzel OP1; ověření V3; stav Ověřeno. |
| OP1.5.1 | přenositelná jen pro čtení projekce klienta Hermes. | Ověřeno | Provider-free přenositelná read-only projekce klienta Hermes; oblast Volitelné tratě; uzel OP1; ověření V3; stav Ověřeno. |
| OP1.5.2 | Android-native Compose/MVVM klientský shell s ohraničenými stavy párování a session. | Ověřeno | Android-native Compose/MVVM klientský shell s ohraničenými stavy párování a session; oblast Volitelné tratě; uzel OP1; ověření V3; stav Ověřeno. |
| OP1.6.1 | Deterministická veřejně bezpečná hranice pairing payloadu. | Ověřeno | Deterministická veřejně bezpečná hranice pairing payloadu; oblast Volitelné tratě; uzel OP1; ověření V3; stav Ověřeno. |
| OP1.6 | Párovací režim LAN. | Ověřeno | Párovací režim LAN; oblast Volitelné tratě; uzel OP1; ověření V3; stav Ověřeno. |
| OP1.7 | Automatizace podle schopností. | Ověřeno | Automatizace podle schopností; oblast Volitelné tratě; uzel OP1; ověření V3; stav Ověřeno. |
| OP1.8 | Stabilizace pro produkci. | Ověřeno | Stabilizace pro produkci; oblast Volitelné tratě; uzel OP1; ověření V3; stav Ověřeno. |
| OP1.9 | Ratatosk umožní bezpečnou práci na vzdáleném počítači s místní kontrolou oprávnění. | Rozpracováno | Ratatosk: vzdálená práce Jarvise a Codexu; oblast Volitelné tratě; uzel OP1; ověření V5; stav Rozpracováno. |
| OP1.9.1 | Offline importer dekóduje omezené statické QR; DPAPI pro aktuálního uživatele ukládá omezená metadata důvěry a zachová revokaci. Platná nabídka, živé párování, produkční certifikát a transport zůstávají otevřené. | Rozpracováno | QR kamerou nebo ze souboru a oboustranné ověření; oblast Volitelné tratě; uzel OP1; ověření V5; stav Rozpracováno. |
| OP1.9.2 | Spojení funguje přes svět, přímo nebo přes šifrovaný relay. | Architektura | Šifrované propojení Evropa–Japonsko přes direct/relay; oblast Volitelné tratě; uzel OP1; ověření V5; stav Architektura. |
| ↳ OP1.9.2.1 |  | Implementováno – neověřeno | Provider-free hranice přijetí Hermes direct-first cesty; oblast Volitelné tratě; uzel OP1; ověření V4; stav Implementováno – neověřeno. |
| OP1.9.3 | Souborové a procesní akce jen v povoleném projektu s kontrolou výsledku. | Architektura | Vzdálené soubory, příkazy, sestavení a testy; oblast Volitelné tratě; uzel OP1; ověření V5; stav Architektura. |
| OP1.9.4 | Codex i Jarvis používají společné bezpečnostní nástroje. | Architektura | Společné adaptéry pro Codex MCP a Jarvis Core; oblast Volitelné tratě; uzel OP1; ověření V5; stav Architektura. |
| OP1.9.5 | Grafické aplikace se ovládají přes izolovaného Tyra. | Architektura | Vzdálené GUI ovládané přes Tyr/Skadi; oblast Volitelné tratě; uzel OP1; ověření V5; stav Architektura. |
| OP1.9.6 | Výpadek sítě nesmí zopakovat dokončenou mutaci. | Architektura | Obnovení, odolnost a ochrana před dvojím vykonáním; oblast Volitelné tratě; uzel OP1; ověření V5; stav Architektura. |
| OP1.9.7 | Konstelace chrání týmy a ověří spojení na skutečných počítačích. | Architektura | Konstelace, oddělení týmů a živá Windows akceptace; oblast Volitelné tratě; uzel OP1; ověření V6; stav Architektura. |
| OP1.9.8 | Vlastní spárované počítače budou poskytovat vzdálené modely a souběžné nezávislé inference; zatím jen architektura. | Architektura | Osobní inference pool Ratatosku pro vzdálené modely; oblast Volitelné tratě; uzel OP1; ověření V5; stav Architektura. |
| OP1.9.9 | Model může využít VRAM i backendem podporovanou sdílenou paměť, pokud se do aktuálně dostupných domén vejde celá špičková pracovní sada a ověřovací inference správně běží na GPU. Nejprve ověř skutečné GPU výpočty; potom fit celé pracovní sady do aktuálně dostupných, backendem podporovaných domén a korektnost. Výhradní umístění v dedikované VRAM není podmínkou. Sdílená paměť sama GPU výpočty nevypíná ani nedokazuje zásadní zpomalení. Rychlost měř pro konkrétní konfiguraci. Nedostatek dedikované VRAM sám nevyvolá Ratatosk. | Architektura | Kapacitní běh modelu přes kompatibilní GPU VRAM a sdílenou paměť hostitele; oblast Volitelné tratě; uzel OP1; ověření V5; stav Architektura. |
| OP1.9.10 | Jeden velký model bude možné sdílet přes domácí LAN i volitelně přes internet pomocí Iris; WAN jen po výslovném zapnutí, bez zaručené rychlosti a teprve po ověření kompatibility. | Architektura | Sdílení jednoho modelu přes LAN i volitelně internet pomocí Iris; oblast Volitelné tratě; uzel OP1; ověření V6; stav Architektura. |
