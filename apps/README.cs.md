# Aplikace

> **Bezpečnostní oznámení:** Předchozí build Windows Update Restart Guardu byl
> stažen po detekci hrozby programem Windows Defender. Build `1.0.145` je
> policy-neutrální bezpečnostní přepis. Viz [oznámení o incidentu](../SECURITY-INCIDENT-WINDOWS-UPDATE-RESTART-GUARD.md).

Každá aplikace má vlastní složku:

```text
apps/<app-id>/
```

Složka aplikace obsahuje veřejný setup nebo SDK balík, popis, návod k použití a případné poznámky k verzi. Produktové zdrojové kódy ani LLM/model weights sem nepatří; výjimkou mohou být explicitně označené ukázkové zdroje uvnitř SDK balíku.

## Jazyk / Language

GitHub nevybírá README podle jazyka operačního systému nebo prohlížeče. Tento adresář má anglický výchozí index a úplný český index.

| Oblast | English (default) | Čeština |
| --- | --- | --- |
| Index aplikací | [English index](README.md) | Tato stránka |
| Jarvis | [Anglický výchozí report](jarvis/README.md) | [Český report](jarvis/README.cs.md) |

## Ke Stažení

| Aplikace | Verze | Setup / Balík | Dokumentace | SHA-256 |
| --- | --- | --- | --- | --- |
| Codex VeraCrypt Startup Mount | 1.0.214 | [VeraCryptStartupMountSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/veracrypt-startup-mount/VeraCryptStartupMountSetup.exe) | [Popis a návod](veracrypt-startup-mount/README.md) | [`CE58E09C...BA01C2A2`](../checksums/SHA256SUMS.txt) |
| Strategic Nexus Companion | 0.16.0 | [StrategicNexusCompanionSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/strategic-nexus-companion/StrategicNexusCompanionSetup.exe) | [Popis a návod](strategic-nexus-companion/README.md) | [`5AC5E5AB...239C8EB0`](../checksums/SHA256SUMS.txt) |
| Windows Update Restart Guard | 1.0.145 | [WindowsUpdateRestartGuardSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/windows-update-restart-guard/WindowsUpdateRestartGuardSetup.exe) | [Incident a návod](windows-update-restart-guard/README.md) | [`F45B36E4...6C90B64`](../checksums/SHA256SUMS.txt) |
| WDUi Framework SDK | 1.0.0 | [WduiFrameworkSource-1.0.0.zip](https://github.com/jeniksoft/app-downloads/raw/main/apps/wdui-framework/WduiFrameworkSource-1.0.0.zip) | [Popis a návod](wdui-framework/README.md) | [`814544D2...501ECD6E`](../checksums/SHA256SUMS.txt) |
| WDUi Durable App Template | 1.0.41 | [WduiDurableAppTemplateSource-1.0.41.zip](https://github.com/jeniksoft/app-downloads/raw/main/apps/wdui-durable-app-template/WduiDurableAppTemplateSource-1.0.41.zip) | [Popis a návod](wdui-durable-app-template/README.md) | [`36CE6AE0...FBF387E9`](../checksums/SHA256SUMS.txt) |

Tabulky zkracují SHA-256 kvůli čitelnosti. Plný hash je v app `update.json` a `checksums/SHA256SUMS.txt`.

## Ve Vývoji

`Jarvis` je interní codename připravovaného projektu, nikoli finální produktový název. Cílem je bezplatná verze **Personal 1.0.0**, která bude zveřejněna pod jiným názvem. Aktuální stav je na stránce [Project codename: Jarvis](jarvis/README.cs.md).

`Planetopia` je interní označení nové verze pluginu ve vývoji pro Unreal Engine 5.8. Aktuální veřejný report s českou částí a anglickým fallbackem je na stránce [Planetopia – vývojový report](planetopia/README.md). Nejde o veřejný download ani o prohlášení, že je produkt hotový.
