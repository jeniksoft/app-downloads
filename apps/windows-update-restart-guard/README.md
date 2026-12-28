# Windows Update Restart Guard 1.0.145

## Bezpečnostní oznámení

Toto je bezpečnostní přepis po incidentu Windows Defenderu z 27. 12. 2026.
Předchozí build byl stažen kvůli detekci **Vážné / Trojský kůň**, ThreatID
`2147814523`. Důvodem klasifikace byla kombinace Startup persistence, změn
Windows Update policy, elevace a skrytého `SYSTEM` tasku v předchozí verzi.

Podrobnosti jsou na hlavní stránce repozitáře v [oznámení o incidentu](../../SECURITY-INCIDENT-WINDOWS-UPDATE-RESTART-GUARD.md).

## Co je v tomto buildu jiné

Build `1.0.145` je policy-neutrální bezpečnostní přepis:

* nezapisuje machine-wide Windows Update policy;
* nevytváří `schtasks` task ani nepoužívá `runas`/tichou elevaci;
* Startup je při nové instalaci vypnutý a zapíná se pouze volbou uživatele;
* automatická kontrola a instalace aktualizací jsou dočasně vypnuté;
* používá pouze lokální Windows shutdown block reason.

Lokální Microsoft Defender scan EXE, Setup i MSI dokončil bez detekce. To je
důkaz výsledku tohoto konkrétního scanu, nikoli absolutní garance pro každý
počítač nebo bezpečnostní produkt.

## Stažení

* Setup: [WindowsUpdateRestartGuardSetup.exe](https://raw.githubusercontent.com/jeniksoft/app-downloads/main/apps/windows-update-restart-guard/WindowsUpdateRestartGuardSetup.exe)
* SHA-256: `F45B36E4DF8A6069262891C3C6481467D2CAC5CFB7FF26897723ABE796C90B64`
* Manifest: [update.json](update.json)

## Instalace a odinstalace

1. Stáhni setup a porovnej SHA-256 s hodnotou výše.
2. Spusť setup a ponech výchozí volby, nebo výslovně zvol Startup.
3. Odinstalaci proveď přes Windows Nastavení → Aplikace → Nainstalované aplikace.

Ani tato aplikace nenahrazuje Windows Security, Group Policy ani správu počítače.
