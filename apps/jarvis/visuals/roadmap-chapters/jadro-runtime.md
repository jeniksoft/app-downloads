# Kapitola 2: Jádro runtime

- **Popis kapitoly:** Kapitola obsahuje 7 uzlů a 64 řezů kanonické roadmapy.
- **Souhrn kapitoly:** 64/64 s implementační evidencí · 31 implementováno – neověřeno · 33 ověřeno
- **Uzlů:** 7
- **Řezů:** 64

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 4](../roadmap-pages/roadmap-editions-04.md) · [Zdrojové SVG](../roadmap-editions-04.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Toto je kapitola 2 z 7; každý uzel má vlastní graf se všemi svými řezy.

| Uzel | Popis | Stav | Řezy | Graf |
| --- | --- | --- | ---: | --- |
| C0 | Polaris udržuje vlastnictví cíle a jeho trvalou identitu přes restart. | Implementováno – neověřeno | 7 | [Zobrazit graf](../roadmap-node-graphs/C0.svg) |
| C1 | Ariadna, Hydra, Norn, Nanity a Mimir koordinují vykonávání a obnovu úloh. | Implementováno – neověřeno | 10 | [Zobrazit graf](../roadmap-node-graphs/C1.svg) |
| C2 | Kormidlo porovnává modely, měří výsledky a volí vhodné nasazení. | Ověřeno | 8 | [Zobrazit graf](../roadmap-node-graphs/C2.svg) |
| C3 | Typovaný executor vynucuje rozsah a původ povolených úprav. | Ověřeno | 10 | [Zobrazit graf](../roadmap-node-graphs/C3.svg) |
| C4 | Pulse a Saga zobrazují pravdivý průběh, zásahy a výsledky práce. | Ověřeno | 8 | [Zobrazit graf](../roadmap-node-graphs/C4.svg) |
| C5 | Aegis nezávisle ověřuje důkazy a odděluje provedení od přijetí. | Implementováno – neověřeno | 14 | [Zobrazit graf](../roadmap-node-graphs/C5.svg) |
| C6 | CoreService a Bifrost zajišťují oddělené procesy a ověřenou identitu IPC. | Ověřeno | 7 | [Zobrazit graf](../roadmap-node-graphs/C6.svg) |

## Uzel C0 — Polaris durable owner goal authority

- **Popis uzlu:** Polaris udržuje vlastnictví cíle a jeho trvalou identitu přes restart.
- **Stav uzlu:** Implementováno – neověřeno
- **Souhrn uzlu:** 7/7 s implementační evidencí · 7 implementováno – neověřeno · 0 ověřeno · Implementováno – neověřeno
- **Počet řezů:** 7

![Graf uzlu C0 — Polaris durable owner goal authority](../roadmap-node-graphs/C0.svg)

[Otevřít samostatný SVG graf uzlu](../roadmap-node-graphs/C0.svg)

## Uzel C1 — Ariadna Hydra Norn Nanity Mimir execution control plane

- **Popis uzlu:** Ariadna, Hydra, Norn, Nanity a Mimir koordinují vykonávání a obnovu úloh.
- **Stav uzlu:** Implementováno – neověřeno
- **Souhrn uzlu:** 10/10 s implementační evidencí · 10 implementováno – neověřeno · 0 ověřeno · Implementováno – neověřeno
- **Počet řezů:** 10

![Graf uzlu C1 — Ariadna Hydra Norn Nanity Mimir execution control plane](../roadmap-node-graphs/C1.svg)

[Otevřít samostatný SVG graf uzlu](../roadmap-node-graphs/C1.svg)

## Uzel C2 — Kormidlo benchmark Work Report and deployment decision

- **Popis uzlu:** Kormidlo porovnává modely, měří výsledky a volí vhodné nasazení.
- **Stav uzlu:** Ověřeno
- **Souhrn uzlu:** 8/8 s implementační evidencí · 0 implementováno – neověřeno · 8 ověřeno · Ověřeno
- **Počet řezů:** 8

![Graf uzlu C2 — Kormidlo benchmark Work Report and deployment decision](../roadmap-node-graphs/C2.svg)

[Otevřít samostatný SVG graf uzlu](../roadmap-node-graphs/C2.svg)

## Uzel C3 — Typed executor scope source authority and structured edit boundary

- **Popis uzlu:** Typovaný executor vynucuje rozsah a původ povolených úprav.
- **Stav uzlu:** Ověřeno
- **Souhrn uzlu:** 10/10 s implementační evidencí · 0 implementováno – neověřeno · 10 ověřeno · Ověřeno
- **Počet řezů:** 10

![Graf uzlu C3 — Typed executor scope source authority and structured edit boundary](../roadmap-node-graphs/C3.svg)

[Otevřít samostatný SVG graf uzlu](../roadmap-node-graphs/C3.svg)

## Uzel C4 — Pulse and Saga truthful owner observability

- **Popis uzlu:** Pulse a Saga zobrazují pravdivý průběh, zásahy a výsledky práce.
- **Stav uzlu:** Ověřeno
- **Souhrn uzlu:** 8/8 s implementační evidencí · 0 implementováno – neověřeno · 8 ověřeno · Ověřeno
- **Počet řezů:** 8

![Graf uzlu C4 — Pulse and Saga truthful owner observability](../roadmap-node-graphs/C4.svg)

[Otevřít samostatný SVG graf uzlu](../roadmap-node-graphs/C4.svg)

## Uzel C5 — Independent Aegis verification and acceptance authority

- **Popis uzlu:** Aegis nezávisle ověřuje důkazy a odděluje provedení od přijetí.
- **Stav uzlu:** Implementováno – neověřeno
- **Souhrn uzlu:** 14/14 s implementační evidencí · 14 implementováno – neověřeno · 0 ověřeno · Implementováno – neověřeno
- **Počet řezů:** 14

![Graf uzlu C5 — Independent Aegis verification and acceptance authority](../roadmap-node-graphs/C5.svg)

[Otevřít samostatný SVG graf uzlu](../roadmap-node-graphs/C5.svg)

## Uzel C6 — CoreService Bifrost and typed same-user process boundary

- **Popis uzlu:** CoreService a Bifrost zajišťují oddělené procesy a ověřenou identitu IPC.
- **Stav uzlu:** Ověřeno
- **Souhrn uzlu:** 7/7 s implementační evidencí · 0 implementováno – neověřeno · 7 ověřeno · Ověřeno
- **Počet řezů:** 7

![Graf uzlu C6 — CoreService Bifrost and typed same-user process boundary](../roadmap-node-graphs/C6.svg)

[Otevřít samostatný SVG graf uzlu](../roadmap-node-graphs/C6.svg)
