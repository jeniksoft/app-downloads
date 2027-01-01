# GitLetopis

* Current version: `1.0.5`
* SHA-256: `4406775BD5DEF8E04C1DA7091483F9E1A460E12E7A70C52C531B58ADFEEC374F`
* Setup: [GitLetopisSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/gitletopis/GitLetopisSetup.exe)
* Public channel: [app-downloads / GitLetopis](https://github.com/jeniksoft/app-downloads/tree/main/apps/gitletopis)

GitLetopis is a Windows WDUi application that creates encrypted, incremental
backups of selected GitHub repositories. It keeps the backup password in
Windows Credential Manager, supports scheduled backups, and can restore a
repository into a selected folder.

## Install

1. Download `GitLetopisSetup.exe` from this folder.
2. Run the setup and follow the Windows installer steps.
3. Confirm the Windows administrator prompt. The installer places GitLetopis in
   `C:\Program Files\Jeniksoft\GitLetopis` and creates a `Jeniksoft` Start-menu
   entry. On a new installation you can choose whether GitLetopis starts when
   setup finishes.
4. Start GitLetopis from the Start menu. The first-run guide explains GitHub
   CLI sign-in, repository access, backup location, password, and schedule.

The installer is per-machine and requests administrator rights because it uses
`Program Files`. Existing per-user installations are migrated to the new
location during setup. GitHub CLI is the default authentication route; the
guide links to the official account creation and `gh auth login` instructions.

## Updates and integrity

GitLetopis checks the public update manifest periodically and from its main
menu or tray command. The WDUi update dialog shows the release history,
download progress, and SHA-256 verification before starting a new setup.

The published setup and update metadata are listed in the repository checksum
file. Compare the SHA-256 value before running an installer downloaded outside
GitHub.

## Privacy and safety

The public download channel contains only the installer, documentation,
update metadata, and checksums. Repository contents and backup passwords are
not published here. Backups remain encrypted with the password chosen by the
user.

For source, issue tracking, and the complete development history, use the
GitLetopis project repository rather than this public download channel.

## Changes in version 1.0.5

The new home screen separates accounts and backup plans. Plan settings use a toggle and apply changes explicitly. Corrects the window frame, guide and installer registration.

