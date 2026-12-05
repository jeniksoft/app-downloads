# OP4 — Ambient Presence Voice Mesh

- **Oblast:** Volitelné tratě
- **Popis uzlu:** Hlasové oslovení, domácí mikrofony a dostupnost bez otevřeného chatu.
- **Stav kapitoly:** Implementováno – neověřeno
- **Souhrn:** 32/32 s implementační evidencí · 2 implementováno – neověřeno · 30 ověřeno · Implementováno – neověřeno

[Zpět na index kapitol](../roadmap-chapters.md) · [Čitelný grafický náhled strany 22](../roadmap-pages/roadmap-editions-22.md) · [Zdrojové SVG](../roadmap-editions-22.svg)

## Legenda stavů

| Značka | Stav | Význam |
| --- | --- | --- |
| ✅ | Ověřeno | Ověřený stav; zelená fajfka znamená, že řez splnil ověřovací bránu. |
| 📄 | Implementováno – neověřeno | Kanonický stav řezu je Implementováno – neověřeno; ověřovací brána ještě není uzavřená. |
| 🕒 | Rozpracováno | Práce pokračuje; oranžové hodiny označují rozpracovaný stav. |
| ❔ | Architektura | Kanonický stav řezu je Architektura; implementace ještě není deklarovaná. |
| ❌ | Blokováno | Stav je odmítnutý nebo blokovaný; červený kříž není úspěch. |

## Uzly kapitoly

Počet uzlů v kapitole OP4: 32. Je to kapitola 29 z 93.

| Uzel | Popis | Stav | Technický podklad |
| --- | --- | --- | --- |
| OP4.1 | Core host před přihlášením a ownerem schválený hlasový tray adaptér s jazykově profilovanými wake variantami, lokální hranicí enrollmentu z nahrávek uživatele a. | Ověřeno | Core host před přihlášením a ownerem schválený hlasový tray adaptér s jazykově profilovanými wake variantami, lokální hranicí enrollmentu z nahrávek uživatele a automatickým lokálním STT provisioningem; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.2 | jednoznačný handoff credential/login záměru bez tajných údajů. | Ověřeno | Typovaný handoff credential/login záměru bez tajných údajů; oblast Volitelné tratě; uzel OP4; ověření V2; stav Ověřeno. |
| OP4.3 | Adaptér fyzického a biometrického zajištění pro důsledkové hlasové akce. | Ověřeno | Adaptér fyzického a biometrického zajištění pro důsledkové hlasové akce; oblast Volitelné tratě; uzel OP4; ověření V4; stav Ověřeno. |
| OP4.4 | paměťová kapsle interních zdrojových fragmentů s kompresí a autentizací AES-GCM. | Ověřeno | Provider-free paměťová kapsle interních zdrojových fragmentů s kompresí a autentizací AES-GCM; scope uživatelského GitHub projektu zůstává oddělený a persistovaný NCrypt/ACL vault je otevřený; oblast Volitelné tratě; uzel OP4; ověření V4; stav Ověřeno. |
| OP4.4.1 | NCrypt broker pro machine-scoped neexportovatelný RSA-OAEP-SHA256 decrypt-pouze wrap s chráněným DACL pouze pro SYSTEM. | Ověřeno | NCrypt broker pro machine-scoped neexportovatelný RSA-OAEP-SHA256 decrypt-only wrap s chráněným DACL pouze pro SYSTEM; persistovaný source vault a vydání Core capability zůstávají otevřené; oblast Volitelné tratě; uzel OP4; ověření V4; stav Ověřeno. |
| OP4.5 | Okamžité spolehlivé potvrzení oslovení a jednoznačný lokální AIMP executor pojmenovaného playlistu. | Ověřeno | Okamžité deterministické potvrzení oslovení a typovaný lokální AIMP executor pojmenovaného playlistu; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.6 | Parita hlasu s UI přes existující prompt cestu a omezený důležitá lokální audio oznámení. | Ověřeno | Parita hlasu s UI přes existující prompt cestu a bounded důležitá lokální audio oznámení; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.6.1 | Omezené zesílení capture v ownerově relaci s obnovením při cizím klientovi. | Ověřeno | Omezené zesílení capture v ownerově relaci s obnovením při cizím klientovi; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.6.2 | Ohraničená WASAPI loopback reference s lokálním potlačením ozvěny a RNNoise/nativním potlačením hluku před lokálním STT. | Ověřeno | Ohraničená WASAPI loopback reference s lokálním potlačením ozvěny a RNNoise/nativním potlačením hluku před lokálním STT; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.6.3 | Schopnostmi řízené routování lokálních modelů s NVIDIA CUDA, AMD/Intel Vulkan, deterministickým CPU fallbackem pro neznámé výrobce a 70procentním admission backpressure. | Ověřeno | Schopnostmi řízené routování lokálních modelů s NVIDIA CUDA, AMD/Intel Vulkan, deterministickým CPU fallbackem pro neznámé výrobce a 70procentním admission backpressure; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.7 | Kanonické Core Intent API. | Ověřeno | Kanonické Core Intent API; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.8 | adaptér na Core API. | Ověřeno | UI adaptér na Core API; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.8.1 | UI i headless CLI nyní sdílejí vstupní cestu do Core, Intent Preview, frontu Workera i PolicyExecutor. Živé porovnání klientských výsledků zůstává otevřené. | Ověřeno | Sjednocený vstup UI a headless CLI do Core s typovaným zpětným odečtem; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.9 | Hlasový adaptér na Core API. | Ověřeno | Hlasový adaptér na Core API; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.10 | Trvalý root vlastněný službou a omezený na majitele. | Ověřeno | Trvalý root vlastněný službou a omezený na ownera; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.10.1 | Brána executable Core služby pro lokální stroj. | Ověřeno | Brána executable Core služby pro lokální stroj; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.10.2 | Explicitní aktualizace a návrat zpět lokálního obrazu Core služby. | Ověřeno | Explicitní aktualizace a rollback lokálního obrazu Core služby; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.10.3 | Hranice lokálního obrazu Core služby pro každý zdroj. | Ověřeno | Hranice lokálního obrazu Core služby pro každý zdroj; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.11 | Transakční migrace stavu enrolled majitele z LOCALAPPDATA do rootu vlastněného službou. | Ověřeno | Transakční migrace stavu enrolled ownera z LOCALAPPDATA do rootu vlastněného službou; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.12 | Živá akceptace cold-boot před přihlášením. | Implementováno – neověřeno | Živá akceptace cold-boot před přihlášením; oblast Volitelné tratě; uzel OP4; ověření V3; stav Implementováno – neověřeno. |
| OP4.12.1 | rozhodovací hranice připravenosti Core služby pro boot. | Ověřeno | Provider-free rozhodovací hranice připravenosti Core služby pro boot; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.13 | Minimalizace oprávnění Core služby. | Ověřeno | Minimalizace oprávnění Core služby; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.14 | Voice-pouze hranice předpřihlašovacího Windows UI přes Voice Access pro podporované jazyky nebo ověřenou lokální secure-desktop cestu. | Implementováno – neověřeno | Voice-only hranice předpřihlašovacího Windows UI přes Voice Access pro podporované jazyky nebo ověřenou lokální secure-desktop cestu; oblast Volitelné tratě; uzel OP4; ověření V4; stav Implementováno – neověřeno. |
| OP4.14.1 | Podepsaná lokální česká secure-desktop STT hranice Credential Provideru bez mikrofonu v Session 0 a bez credential handoffu do Core. | Ověřeno | Podepsaná lokální česká secure-desktop STT hranice Credential Provideru bez mikrofonu v Session 0 a bez credential handoffu do Core; oblast Volitelné tratě; uzel OP4; ověření V4; stav Ověřeno. |
| OP4.14.2 | spolehlivý český předpřihlašovací poradce bez generativního modelu, autority intentu a Core handoffu. | Ověřeno | Deterministický český předpřihlašovací poradce bez generativního modelu, autority intentu a Core handoffu; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.14.3 | Jednorázová obnova původního stavu session po ověřeném neplánovaném výpadku se sealed credential referencí vlastněnou providerem. | Ověřeno | Jednorázová obnova původního stavu session po ověřeném neplánovaném výpadku se sealed credential referencí vlastněnou providerem; oblast Volitelné tratě; uzel OP4; ověření V4; stav Ověřeno. |
| OP4.7.1 | Ohraničené znovupřipojení Core služby a idempotentní opakování typovaného intentu. | Ověřeno | Ohraničené znovupřipojení Core služby a idempotentní opakování typovaného intentu; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.7.2 | Corem vlastněné ohraničené vykonání Conversation/Query přes existující životní cyklus Workeru a PolicyExecutoru. | Ověřeno | Corem vlastněné ohraničené vykonání Conversation/Query přes existující životní cyklus Workeru a PolicyExecutoru; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.7.3 | Zpětné ověření dokončení práce Workera přímo přes Core. | Ověřeno | Corem vlastněný read-back dokončení vykonání existujícího Workera; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.7.4 | Trvalá fronta vykonávání Core s bezpečnou obnovou přerušených úloh. | Ověřeno | Corem vlastněný trvalý execution inbox a replay mezery po pádu přes existujícího Workera; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.7.5 | Trvalý záznam koncových výsledků a jejich zpětné ověření po restartu. | Ověřeno | Corem vlastněný trvalý journal terminálních výsledků a přesný read-back po restartu; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
| OP4.7.6 | Trvalý most identity pokračování mezi Core a WorkerJournalem. | Ověřeno | Trvalý most identity resume mezi Core a WorkerJournalem; oblast Volitelné tratě; uzel OP4; ověření V3; stav Ověřeno. |
