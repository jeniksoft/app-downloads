# LM5 — Persistent autonomous loop and bounded self-generated work

- **Oblast:** Průřezové capability tratě
- **Popis uzlu:** Trvalá autonomní smyčka pozoruje, vyhodnocuje a navrhuje omezenou práci.
- **Stav kapitoly:** Implementováno – neověřeno
- **Souhrn:** 25/25 s implementační evidencí · 7 implementováno – neověřeno · 18 ověřeno · Implementováno – neověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 47](../roadmap-pages/roadmap-editions-47.md) · [Zdrojové SVG](../roadmap-editions-47.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole LM5: 25. Je to kapitola 67 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| LM5.1 | záchytný bod-safe typovaná stavová smyčka idle/observe/evaluate/work s čekáním na cognition. | Implementováno – neověřeno | Checkpoint-safe typovaná stavová smyčka idle/observe/evaluate/work s čekáním na cognition; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Implementováno – neověřeno. |
| LM5.2 | Ověřená aktivní situace vytvoří pouze omezený kandidáta záměru práce. | Ověřeno | Ověřená aktivní situace vytvoří pouze bounded kandidáta záměru práce; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Ověřeno. |
| LM5.3 | Přesná vazba omezený kandidáta na aktivní cíl Polaris. | Ověřeno | Přesná vazba bounded kandidáta na aktivní cíl Polaris; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Ověřeno. |
| LM5.4 | Typovaná dostatečnost pravidla, schopnost a nezávislých důkazů. | Ověřeno | Typovaná dostatečnost policy, capability a nezávislých důkazů; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Ověřeno. |
| LM5.5 | Kandidát navazující práce vyžaduje doloženou kompatibilitu a dostatečné podklady. | Ověřeno | bounded self-generated work candidate; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Ověřeno. |
| LM5.6 | Pokračování ve stejné schválené úloze napříč omezenými etapami. | Ověřeno | no-owner-per-patch task-scoped continuation authority fixture; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Ověřeno. |
| LM5.7 | Rozlišení příčin selhání modelu při přechodu mezi etapami pokračování. | Ověřeno | model failure -> new epoch continuity; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Ověřeno. |
| LM5.8 | Pravidla opětovného použití téhož opravného modelu podle příčiny chyby. | Ověřeno | same coder reuse when it is the only legitimate coder; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Ověřeno. |
| LM5.9 | Přehodnocení opravné strategie po doloženém vyčerpání lokálních možností. | Ověřeno | strategy/recontextualize/replan escalation after local repair budget; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Ověřeno. |
| LM5.10 | Dokončení práce se přijímá až po nezávislém ověření výsledku. | Ověřeno | independent verification before completion; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Ověřeno. |
| LM5.11 | Pravdivá oznámení vlastníkovi navázaná na skutečně pozorované události. | Ověřeno | truthful owner notification policy; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Ověřeno. |
| LM5.12 | long-running tray/headless live přijetí. | Implementováno – neověřeno | long-running tray/headless live acceptance; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Implementováno – neověřeno. |
| LM5.13 | Typovaná hodnota interního pokračovacího tahu bez exekuční autority. | Ověřeno | Typovaná hodnota interního pokračovacího tahu bez exekuční autority; oblast Průřezové capability tratě; uzel LM5; ověření V2; stav Ověřeno. |
| LM5.14 | spolehlivý důkaz child oprávnění <= parent task oprávnění. | Ověřeno | Deterministický důkaz child authority <= parent task authority; oblast Průřezové capability tratě; uzel LM5; ověření V3; stav Ověřeno. |
| LM5.15 | Hostitelem sestavený omezený modelový kontext bez syntetické majitel autority. | Ověřeno | Hostitelem sestavený bounded modelový kontext bez syntetické owner autority; oblast Průřezové capability tratě; uzel LM5; ověření V3; stav Ověřeno. |
| LM5.16 | Revalidace continuation akce přes existující PolicyExecutor preconditions. | Ověřeno | Revalidace continuation akce přes existující PolicyExecutor preconditions; oblast Průřezové capability tratě; uzel LM5; ověření V4; stav Ověřeno. |
| LM5.17 | spolehlivý progress/no-progress klasifikátor a omezený loop breaker. | Ověřeno | Deterministický progress/no-progress klasifikátor a bounded loop breaker; oblast Průřezové capability tratě; uzel LM5; ověření V3; stav Ověřeno. |
| LM5.18 | Trvalý continuation záchytný bod a restart-safe rekonstrukce stejného immutable atomu. | Implementováno – neověřeno | Trvalý continuation checkpoint a restart-safe rekonstrukce stejného immutable atomu; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Implementováno – neověřeno. |
| LM5.19 | Typovaná žádost o rozšíření autority s executionAllowed=false do nového majitel/pravidla grant. | Ověřeno | Typovaná žádost o rozšíření autority s executionAllowed=false do nového owner/policy grant; oblast Průřezové capability tratě; uzel LM5; ověření V4; stav Ověřeno. |
| LM5.20 | Více kroků jedné uživatelem schválené úlohy včetně opravy a restartu, bez rozšíření oprávnění. | Ověřeno | Více interních tahů jedné owner-autorizované úlohy přes chybu, opravu, restart a verifikaci bez authority amplification; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Ověřeno. |
| LM5.21 | Existující Core heartbeat/event běh Jarvise probouzí omezený autonomic evaluation bez busy pollingu a bez druhého event loopu. | Ověřeno | Existující Core heartbeat/event runtime probouzí bounded autonomic evaluation bez busy pollingu a bez druhého event loopu; oblast Průřezové capability tratě; uzel LM5; ověření V4; stav Ověřeno. |
| LM5.22 | Deterministicky reflex má přednost před rutinou a modelovým reasoning. | Implementováno – neověřeno | Deterministicky reflex má přednost před rutinou a modelovým reasoning; nedostupná cognition vede k waiting stavu; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Implementováno – neověřeno. |
| LM5.23 | Každá důsledková autonomní akce je svázána s outcome pozorování/verifierem. | Implementováno – neověřeno | Každá důsledková autonomní akce je svázána s outcome observation/verifierem; chybějící read-back zůstává Unknown bez slepého replay; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Implementováno – neověřeno. |
| LM5.24 | přijetí dokazuje Core liveness, interoception, drive/pozornost, R0 reflex a waiting/pokračování při ztrátě cognition modelu. | Implementováno – neověřeno | Provider-free acceptance dokazuje Core liveness, interoception, drive/attention, R0 reflex a waiting/resume při ztrátě cognition modelu; oblast Průřezové capability tratě; uzel LM5; ověření V5; stav Implementováno – neověřeno. |
| LM5.25 | Tray/headless běh Jarvise prokazuje omezený fronta, wake duty cycle, hysteresis, starvation protection, restart/obnova a resource stability. | Implementováno – neověřeno | Tray/headless runtime prokazuje bounded queue, wake duty cycle, hysteresis, starvation protection, restart/recovery a resource stability; oblast Průřezové capability tratě; uzel LM5; ověření V4; stav Implementováno – neověřeno. |
