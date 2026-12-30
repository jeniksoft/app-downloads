# Windows Update Restart Guard

* Verze: `1.0.149`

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

* Setup: [WindowsUpdateRestartGuardSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/windows-update-restart-guard/WindowsUpdateRestartGuardSetup.exe)
* SHA-256: `2A8BE4DCDF89884C3121179A38F5EC265767B78AD71D29988F6A9ED8738E5DAC`
* Manifest: [update.json](update.json)

## Instalace a odinstalace

1. Stáhni setup a porovnej SHA-256 s hodnotou výše.
2. Spusť setup a ponech výchozí volby, nebo výslovně zvol Startup.
3. Odinstalaci proveď přes Windows Nastavení → Aplikace → Nainstalované aplikace.

Ani tato aplikace nenahrazuje Windows Security, Group Policy ani správu počítače.

## Změny verze 1.0.146

Sjednocen update dialog s Codex Task Boardem: kontrola aktualizace zobrazuje stav stahování, ověřuje stažený balíček a bezpečně hlásí výsledek.

## Změny verze 1.0.147

Sjednoceny update ikony s Task Boardem a presunuty do stejneho praveho dolniho rohu; aktualizacni akce ma plny klikaci obal a build kontroluje shodu assetu.

## Změny verze 1.0.147

Sjednoceny update ikony s Task Boardem a presunuty do stejneho praveho dolniho rohu; aktualizacni akce ma plny klikaci obal a build kontroluje shodu assetu.

## Změny verze 1.0.148

Opraven ramecek setupu podle WDUi a znovu zapnuta overena aktualizace; smoke test overuje manifest, stazeni a SHA-256.

## Změny verze 1.0.149

Opravené rámečky setupu a oznamovacích dialogů: WDUi chrome i popupy používají stejnou geometrii bez posunu kontur.

## Změny verze 1.0.149

Sjednocená barevná paleta tlačítek titulku podle Restart Guardu; opravený setup a bezpečnější update tok.

