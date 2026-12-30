# Jeniksoft App Downloads

Veřejné místo ke stažení vybraných Windows aplikací a utilit od Jeniksoft.

> **Bezpečnostní oznámení:** Předchozí build Windows Update Restart Guardu byl
> po detekci hrozby programem Windows Defender stažen. Build `1.0.145` je
> policy-neutrální bezpečnostní přepis. Před stažením nebo hledáním starší
> kopie si přečti [oznámení o incidentu](SECURITY-INCIDENT-WINDOWS-UPDATE-RESTART-GUARD.md).

Toto repo je určené pro hotové instalační balíčky, SDK balíky, popis aplikací, uživatelskou dokumentaci a kontrolní součty. Neobsahuje produktové zdrojové kódy ani LLM/model weights; výjimkou mohou být explicitně označené ukázkové zdroje uvnitř SDK balíku.

## Jazyk / Language

GitHub neumí serverově vybrat soubor podle jazyka operačního systému nebo prohlížeče. Výchozí README je proto anglicky a vedle něj je k dispozici úplná česká verze.

| Oblast | English (default) | Čeština |
| --- | --- | --- |
| Repozitář | [English README](README.md) | Tato stránka |
| Index aplikací | [English index](apps/README.md) | [Český index](apps/README.cs.md) |
| Jarvis | [Anglický výchozí report](apps/jarvis/README.md) | [Český report](apps/jarvis/README.cs.md) |

<p>
<a href="README.md">🇬🇧 <strong>Open English default</strong></a>
&nbsp;&nbsp;
<a href="apps/jarvis/README.cs.md">🇨🇿 <strong>Český Jarvis report</strong></a>
</p>

Pokud se zapne GitHub Pages, volitelná [jazyková vstupní stránka](https://jeniksoft.github.io/app-downloads/) použije jazyk prohlížeče a nabídne češtinu českému prohlížeči a angličtinu ostatním. Přímá stránka repozitáře na `github.com` ale stále používá anglické výchozí README.

## Ke Stažení

| Aplikace | Verze | Setup / Balík | Dokumentace | SHA-256 |
| --- | --- | --- | --- | --- |
| GitLetopis | 1.0.4 | [GitLetopisSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/gitletopis/GitLetopisSetup.exe) | [Popis a návod](apps/gitletopis/README.md) | [`9202DE2E...BEA689F7`](checksums/SHA256SUMS.txt) |
| Codex VeraCrypt Startup Mount | 1.0.223 | [VeraCryptStartupMountSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/veracrypt-startup-mount/VeraCryptStartupMountSetup.exe) | [Popis a návod](apps/veracrypt-startup-mount/README.md) | [`00CA6121...1E8635E4`](checksums/SHA256SUMS.txt) |
| Strategic Nexus Companion | 0.16.0 | [StrategicNexusCompanionSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/strategic-nexus-companion/StrategicNexusCompanionSetup.exe) | [Popis a návod](apps/strategic-nexus-companion/README.md) | [`5AC5E5AB...239C8EB0`](checksums/SHA256SUMS.txt) |
| Windows Update Restart Guard | 1.0.149 | [WindowsUpdateRestartGuardSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/windows-update-restart-guard/WindowsUpdateRestartGuardSetup.exe) | [Incident a návod](apps/windows-update-restart-guard/README.md) | [`2A8BE4DC...738E5DAC`](checksums/SHA256SUMS.txt) |
| WDUi Framework SDK | 1.0.0 | [WduiFrameworkSource-1.0.0.zip](https://github.com/jeniksoft/app-downloads/raw/main/apps/wdui-framework/WduiFrameworkSource-1.0.0.zip) | [Popis a návod](apps/wdui-framework/README.md) | [`04EE1C56...35E6526F`](checksums/SHA256SUMS.txt) |
| WDUi Durable App Template | 1.0.41 | [WduiDurableAppTemplateSource-1.0.41.zip](https://github.com/jeniksoft/app-downloads/raw/main/apps/wdui-durable-app-template/WduiDurableAppTemplateSource-1.0.41.zip) | [Popis a návod](apps/wdui-durable-app-template/README.md) | [`5A948BF6...060A061B`](checksums/SHA256SUMS.txt) |

Setup odkazy v tabulce vedou přímo na GitHub raw download endpoint, aby kliknutí stáhlo instalační EXE místo otevření stránky binárního souboru.

Tabulky zkracují SHA-256 kvůli čitelnosti. Plný hash je vždy v `update.json` a [checksums/SHA256SUMS.txt](checksums/SHA256SUMS.txt).

## Ve Vývoji

**Project codename: Jarvis** je interní označení připravovaného produktu. Codename není finální produktový název. Cílem je bezplatná edice **Personal 1.0.0**, která bude po dokončení zveřejněna pod jiným názvem.

Dřívější veřejné vývojové a beta buildy byly z aktuálního download kanálu odstraněny. Aktuální veřejný progress report je na stránce [Project codename: Jarvis – čeština](apps/jarvis/README.cs.md); k dispozici je také [English default](apps/jarvis/README.md).

**Planetopia** je interní označení nové verze pluginu ve vývoji pro Unreal Engine 5.8. Aktuální veřejný, česky vedený report s anglickým fallbackem je na stránce [Planetopia – vývojový report](apps/planetopia/README.md). Nejde o instalační balíček ani o hotové vydání.

## Update Manifest

Každá aplikace, která umí kontrolu aktualizací přímo v aplikaci, musí mít ve své složce `update.json`. Manifest je veřejný kontrakt pro aplikaci i uživatele a musí popisovat přesně poslední publikovaný setup.

Povinná pole:

* `app_id` - stabilní identifikátor aplikace
* `name` - uživatelský název aplikace
* `version` - publikovaná verze setupu
* `release_url` - GitHub release nebo stránka verze
* `setup_url` - přímý odkaz na `*Setup.exe`
* `sha256` - SHA-256 publikovaného setupu
* `changes_cs` - stručně, co se v této verzi změnilo, česky
* `changes_en` - stručně, co se v této verzi změnilo, anglicky
* `history` - seznam verzí se změnami, aby aplikace při přeskočení verzí ukázala všechny relevantní změny od nainstalované verze

Volitelné pole `changes` může obsahovat obecný fallback text. Pole `history` používá objekty s `version`, `changes_cs`, `changes_en` a volitelným `changes`. Změny mají být krátké, uživatelské a vhodné pro zobrazení v tooltipu nebo update dialogu přímo v aplikaci; pokud uživatel přeskočí více verzí, aplikace má zobrazit kumulativní poznámky pro všechny novější verze.

## Instalace

1. Otevři složku aplikace v tabulce výše.
2. Stáhni soubor `*Setup.exe`.
3. Spusť setup ve Windows.
4. Aplikaci můžeš později odebrat přes Windows Nastavení > Aplikace > Nainstalované aplikace.

## Vývojářské nástroje

Pomocný skript pro registraci existujících instalací Pythonu, PyTorch/DirectML, Gradle, JDK, Ollama, Android SDK, VeraCrypt CLI, ZeroTier CLI a dalších vývojářských nástrojů do uživatelského `PATH` je v [tools/python-pytorch](tools/python-pytorch/README.md). Skript neinstaluje software ani nevyžaduje administrátorská práva; před trvalým použitím podporuje dry-run.

## Bezpečnost A Důvěryhodnost

Instalátory jsou běžné Windows EXE soubory. Pokud ještě nejsou podepsané certifikátem s reputací, Windows SmartScreen nebo antivirus můžou zobrazit varování. Pro kontrolu integrity porovnej SHA-256 se souborem [checksums/SHA256SUMS.txt](checksums/SHA256SUMS.txt).

## Co Sem Patří

Do repa patří:

* `*Setup.exe` pro veřejné stažení
* krátký popis aplikace
* uživatelská dokumentace
* changelog nebo poznámky k verzi
* SHA-256 kontrolní součty

Do repa nepatří:

* produktové zdrojové kódy mimo výslovně označené ukázky ve SDK balících
* LLM/model weights nebo jiné velké modelové balíky
* privátní pracovní poznámky
* lokální konfigurace
* debug buildy a mezivýstupy
* interní skripty, které nejsou potřebné pro uživatele

## Struktura

```text
apps/
  <app-id>/
    README.md
    update.json
    <AppName>Setup.exe
checksums/
  SHA256SUMS.txt
```

