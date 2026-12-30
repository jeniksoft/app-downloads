# Jeniksoft App Downloads

Public download area for selected Jeniksoft Windows applications and utilities.

> **Security notice:** The previous Windows Update Restart Guard build was
> withdrawn after a Windows Defender threat detection. Build `1.0.145` is a
> policy-neutral security rewrite; read the [incident notice](SECURITY-INCIDENT-WINDOWS-UPDATE-RESTART-GUARD.md)
> before downloading it or searching for an older copy.

This repository is for finished installers, SDK packages, application descriptions, user documentation and checksums. It does not contain product source code or LLM/model weights; explicitly marked example sources inside an SDK package are the only possible exception.

## Language

GitHub's repository README renderer does not select a file from the operating-system or browser language. The default README is therefore English, with a complete Czech version available next to it.

| Scope | English (default) | Čeština |
| --- | --- | --- |
| Repository | This page | [Česká verze](README.cs.md) |
| Applications index | [English index](apps/README.md) | [Český index](apps/README.cs.md) |
| Jarvis | [English default](apps/jarvis/README.md) | [Český report](apps/jarvis/README.cs.md) |

<p>
<a href="README.cs.md">🇨🇿 <strong>Otevřít českou verzi</strong></a>
&nbsp;&nbsp;
<a href="apps/jarvis/README.cs.md">🇨🇿 <strong>Český Jarvis report</strong></a>
</p>

If GitHub Pages is enabled for this repository, the optional [language-aware landing page](https://jeniksoft.github.io/app-downloads/) uses the browser's language preference to offer Czech to Czech-language browsers and English to everyone else. The direct `github.com` repository page still uses the English default.

## Downloads

| Application | Version | Setup / Package | Documentation | SHA-256 |
| --- | --- | --- | --- | --- |
| GitLetopis | 1.0.4 | [GitLetopisSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/gitletopis/GitLetopisSetup.exe) | [Description and guide](apps/gitletopis/README.md) | [`9202DE2E...BEA689F7`](checksums/SHA256SUMS.txt) |
| Codex VeraCrypt Startup Mount | 1.0.223 | [VeraCryptStartupMountSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/veracrypt-startup-mount/VeraCryptStartupMountSetup.exe) | [Description and guide](apps/veracrypt-startup-mount/README.md) | [`00CA6121...1E8635E4`](checksums/SHA256SUMS.txt) |
| Strategic Nexus Companion | 0.16.0 | [StrategicNexusCompanionSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/strategic-nexus-companion/StrategicNexusCompanionSetup.exe) | [Description and guide](apps/strategic-nexus-companion/README.md) | [`5AC5E5AB...239C8EB0`](checksums/SHA256SUMS.txt) |
| Windows Update Restart Guard | 1.0.149 | [WindowsUpdateRestartGuardSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/windows-update-restart-guard/WindowsUpdateRestartGuardSetup.exe) | [Security incident and guide](apps/windows-update-restart-guard/README.md) | [`2A8BE4DC...738E5DAC`](checksums/SHA256SUMS.txt) |
| WDUi Framework SDK | 1.0.0 | [WduiFrameworkSource-1.0.0.zip](https://github.com/jeniksoft/app-downloads/raw/main/apps/wdui-framework/WduiFrameworkSource-1.0.0.zip) | [Description and guide](apps/wdui-framework/README.md) | [`04EE1C56...35E6526F`](checksums/SHA256SUMS.txt) |
| WDUi Durable App Template | 1.0.41 | [WduiDurableAppTemplateSource-1.0.41.zip](https://github.com/jeniksoft/app-downloads/raw/main/apps/wdui-durable-app-template/WduiDurableAppTemplateSource-1.0.41.zip) | [Description and guide](apps/wdui-durable-app-template/README.md) | [`5A948BF6...060A061B`](checksums/SHA256SUMS.txt) |

The setup links in the table point directly to GitHub's raw download endpoint so that clicking them downloads the installer instead of opening the binary file page.

The tables shorten SHA-256 values for readability. The full hash is always available in `update.json` and [checksums/SHA256SUMS.txt](checksums/SHA256SUMS.txt).

## In Development

**Project codename: Jarvis** is the internal name of a product under development. The codename is not the final product name. The target is a free **Personal 1.0.0** edition, which will be published under a different name when it is ready.

Earlier public development and beta builds were removed from the current download channel. The current public progress report is the [Jarvis English report](apps/jarvis/README.md); the [Czech version](apps/jarvis/README.cs.md) is also available.

**Planetopia** is the internal name of a new plugin version under development for Unreal Engine 5.8. The current public report is Czech-led and includes an English fallback at [Planetopia – development report](apps/planetopia/README.md). It is not an installer or a finished release.

## Update Manifest

Every application that supports in-app update checks must have an `update.json` file in its application directory. The manifest is a public contract for the application and its users and must describe exactly the latest published setup.

Required fields:

* `app_id` - stable application identifier
* `name` - user-facing application name
* `version` - published setup version
* `release_url` - GitHub release or version page
* `setup_url` - direct link to the `*Setup.exe`
* `sha256` - SHA-256 of the published setup
* `changes_cs` - brief description of the changes in Czech
* `changes_en` - brief description of the changes in English
* `history` - list of versions and changes so that an application can show all relevant changes since the installed version when versions were skipped

The optional `changes` field may contain general fallback text. The `history` field uses objects with `version`, `changes_cs`, `changes_en` and optional `changes`. Change notes should be short, user-facing and suitable for a tooltip or update dialog in the application; when a user skips several versions, the application should show cumulative notes for all newer versions.

## Installation

1. Open the application folder from the table above.
2. Download the `*Setup.exe` file.
3. Run the setup in Windows.
4. Later, uninstall the application through Windows Settings > Apps > Installed apps.

## Developer Tools

A helper script for registering existing Python, PyTorch/DirectML, Gradle, JDK, Ollama, Android SDK, VeraCrypt CLI, ZeroTier CLI and other developer tools in the user-level `PATH` is available in [tools/python-pytorch](tools/python-pytorch/README.md). The script does not install software or require administrator rights; it supports a dry run before making persistent changes.

## Security and Trust

Installers are ordinary Windows EXE files. If they are not yet signed with a certificate that has an established reputation, Windows SmartScreen or antivirus software may display a warning. To verify integrity, compare the SHA-256 value with [checksums/SHA256SUMS.txt](checksums/SHA256SUMS.txt).

## What Belongs Here

The repository may contain:

* `*Setup.exe` files for public download
* short application descriptions
* user documentation
* changelogs or release notes
* SHA-256 checksums

The repository must not contain:

* product source code except explicitly marked examples inside SDK packages
* LLM/model weights or other large model packages
* private working notes
* local configuration
* debug builds and intermediate output
* internal scripts that users do not need

## Structure

```text
apps/
  <app-id>/
    README.md
    update.json
    <AppName>Setup.exe
checksums/
  SHA256SUMS.txt
```
