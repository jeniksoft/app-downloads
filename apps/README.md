# Applications

> **Security notice:** The previous Windows Update Restart Guard build was
> withdrawn after a Windows Defender threat detection. Build `1.0.145` is a
> policy-neutral security rewrite. See the [incident notice](../SECURITY-INCIDENT-WINDOWS-UPDATE-RESTART-GUARD.md).

Each application has its own directory:

```text
apps/<app-id>/
```

An application directory contains a public setup or SDK package, a description, usage instructions and any relevant release notes. Product source code and LLM/model weights do not belong here; explicitly marked example sources inside an SDK package are the only possible exception.

## Language

GitHub does not choose a README based on the operating-system or browser language. This directory uses English as the default and provides a complete Czech index.

| Scope | English (default) | Čeština |
| --- | --- | --- |
| Applications index | This page | [Český index](README.cs.md) |
| Jarvis | [English default](jarvis/README.md) | [Český report](jarvis/README.cs.md) |

## Downloads

| Application | Version | Setup / Package | Documentation | SHA-256 |
| --- | --- | --- | --- | --- |
| GitLetopis | 1.0.4 | [GitLetopisSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/gitletopis/GitLetopisSetup.exe) | [Description and guide](gitletopis/README.md) | [`9202DE2E...BEA689F7`](../checksums/SHA256SUMS.txt) |
| Codex VeraCrypt Startup Mount | 1.0.223 | [VeraCryptStartupMountSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/veracrypt-startup-mount/VeraCryptStartupMountSetup.exe) | [Description and guide](veracrypt-startup-mount/README.md) | [`00CA6121...1E8635E4`](../checksums/SHA256SUMS.txt) |
| Strategic Nexus Companion | 0.16.0 | [StrategicNexusCompanionSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/strategic-nexus-companion/StrategicNexusCompanionSetup.exe) | [Description and guide](strategic-nexus-companion/README.md) | [`5AC5E5AB...239C8EB0`](../checksums/SHA256SUMS.txt) |
| Windows Update Restart Guard | 1.0.149 | [WindowsUpdateRestartGuardSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/windows-update-restart-guard/WindowsUpdateRestartGuardSetup.exe) | [Security incident and guide](windows-update-restart-guard/README.md) | [`2A8BE4DC...738E5DAC`](../checksums/SHA256SUMS.txt) |
| WDUi Framework SDK | 1.0.0 | [WduiFrameworkSource-1.0.0.zip](https://github.com/jeniksoft/app-downloads/raw/main/apps/wdui-framework/WduiFrameworkSource-1.0.0.zip) | [Description and guide](wdui-framework/README.md) | [`04EE1C56...35E6526F`](../checksums/SHA256SUMS.txt) |
| WDUi Durable App Template | 1.0.41 | [WduiDurableAppTemplateSource-1.0.41.zip](https://github.com/jeniksoft/app-downloads/raw/main/apps/wdui-durable-app-template/WduiDurableAppTemplateSource-1.0.41.zip) | [Description and guide](wdui-durable-app-template/README.md) | [`5A948BF6...060A061B`](../checksums/SHA256SUMS.txt) |

The tables shorten SHA-256 values for readability. The full hash is in the application's `update.json` and `checksums/SHA256SUMS.txt`.

## In Development

`Jarvis` is the internal codename of a project under development, not the final product name. The target is a free **Personal 1.0.0** edition, which will be published under a different name. The current status is in the [Jarvis English report](jarvis/README.md); the [Czech report](jarvis/README.cs.md) is also available.

`Planetopia` is the internal name of a new plugin version under development for Unreal Engine 5.8. The current public report contains a Czech section and an English fallback at [Planetopia – development report](planetopia/README.md). It is not a public download or a claim that the product is finished.
