# PORT — Platform independence

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** Přenositelné jádro s oddělenými adaptéry Windows, Linuxu a macOS.
- **Stav kapitoly:** Implementováno – neověřeno
- **Souhrn:** 16/16 s implementační evidencí · 8 implementováno – neověřeno · 8 ověřeno · Implementováno – neověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 51](../roadmap-pages/roadmap-editions-51.md) · [Zdrojové SVG](../roadmap-editions-51.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole PORT: 16. Je to kapitola 73 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| PORT0 | kontrola zdrojových a platformních závislostí vymezující oddělitelnou hranici OS, přenosnou hranici targetu a zbývající platformně vlastněné oblasti. | Ověřeno | Audit zdrojových a platformních závislostí vymezující oddělitelnou hranici OS, přenosnou hranici targetu a zbývající platformně vlastněné oblasti; oblast Průřezové capability tratě; uzel PORT; ověření V0; stav Ověřeno. |
| PORT1 | Přenosný kontrakt schopností pro více operačních systémů a jeho testy. | Ověřeno | Typovaný popis JarvisPlatformCapabilities a deklarace schopností zapojené do přenosného kontraktu a deterministického self-testu; oblast Průřezové capability tratě; uzel PORT; ověření V2; stav Ověřeno. |
| PORT2 | Přenosná cesta Core bez přímých závislostí na Windows, COM, čase, PID a textu. | Ověřeno | Přenosná cesta Core bez přímých závislostí na Windows, COM, čase, PID a textu; sousední hranice OS se stále auditují; oblast Průřezové capability tratě; uzel PORT; ověření V3; stav Ověřeno. |
| PORT3 | Jarvis už prošel sestavením a testem ve Windows; zbývá ověřit, že stejně funguje i na dalších systémech. | Ověřeno | Přenosný CMake target se skutečným Core a deterministickým self-testem; aktuální Windows build prochází, zatímco čerstvá linuxová/windowsová matrix receipt zůstává otevřená; oblast Průřezové capability tratě; uzel PORT; ověření V3; stav Ověřeno. |
| PORT4 | Společný kontrakt životního cyklu služby Windows a Linuxu. | Implementováno – neověřeno | Sdílený JarvisPlatformServiceLifecycleDeclaration propojující existující Windows SCM/Bifrost a linuxové headless host hranice; úplné vyvedení zůstává otevřené; oblast Průřezové capability tratě; uzel PORT; ověření V4; stav Implementováno – neověřeno. |
| PORT5 | Linuxový headless bootstrap, který spustí Core, odešle omezenou událost, vyprázdní a spojí životní cyklus a ověří dokončenou cestu. | Implementováno – neověřeno | Linuxový headless bootstrap, který spustí Core, odešle omezenou událost, vyprázdní a spojí lifecycle a ověří dokončenou cestu; oblast Průřezové capability tratě; uzel PORT; ověření V4; stav Implementováno – neověřeno. |
| PORT6 | Linux životní cyklus, cesty, credentials a lokální IPC adaptéry. | Implementováno – neověřeno | Linux lifecycle, cesty, credentials a lokální IPC adaptéry; oblast Průřezové capability tratě; uzel PORT; ověření V5; stav Implementováno – neověřeno. |
| PORT6.1 | Linuxové cesty. Jarvis bude umět používat stejné schopnosti na různých podporovaných systémech. | Ověřeno | Linuxové cesty; oblast Průřezové capability tratě; uzel PORT; ověření V3; stav Ověřeno. |
| PORT6.2 | Linuxové lokální IPC. | Ověřeno | Linuxové lokální IPC; oblast Průřezové capability tratě; uzel PORT; ověření V3; stav Ověřeno. |
| PORT6.3 | Realizace linuxového životní cyklus. | Implementováno – neověřeno | Realizace linuxového lifecycle; oblast Průřezové capability tratě; uzel PORT; ověření V4; stav Implementováno – neověřeno. |
| PORT6.4 | Linuxový credential adaptér. | Implementováno – neověřeno | Linuxový credential adaptér; oblast Průřezové capability tratě; uzel PORT; ověření V4; stav Implementováno – neověřeno. |
| PORT7 | macOS uživatelský-agent adaptér. | Implementováno – neověřeno | macOS user-agent adaptér; oblast Průřezové capability tratě; uzel PORT; ověření V5; stav Implementováno – neověřeno. |
| PORT7.1 | macOS cesty. Jarvis bude umět používat stejné schopnosti na různých podporovaných systémech. | Ověřeno | macOS cesty; oblast Průřezové capability tratě; uzel PORT; ověření V3; stav Ověřeno. |
| PORT7.2 | macOS uživatelský životní cyklus. | Implementováno – neověřeno | macOS user lifecycle; oblast Průřezové capability tratě; uzel PORT; ověření V4; stav Implementováno – neověřeno. |
| PORT7.3 | macOS launchd šablona. | Ověřeno | macOS launchd šablona; oblast Průřezové capability tratě; uzel PORT; ověření V3; stav Ověřeno. |
| PORT7.4 | macOS credential hranice. | Implementováno – neověřeno | macOS credential hranice; oblast Průřezové capability tratě; uzel PORT; ověření V4; stav Implementováno – neověřeno. |
