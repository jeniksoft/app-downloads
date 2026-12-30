# GitLetopis

* Current version: `1.0.1`
* SHA-256: `51B301AFCE9B05C9263FCCE83C1BDB1BB147BF6CB3296A07F8734913EDDE48ED`
* Setup: [GitLetopisSetup.exe](https://github.com/jeniksoft/app-downloads/raw/main/apps/gitletopis/GitLetopisSetup.exe)
* Public channel: [app-downloads / GitLetopis](https://github.com/jeniksoft/app-downloads/tree/main/apps/gitletopis)

GitLetopis is a Windows WDUi application that creates encrypted, incremental
backups of selected GitHub repositories. It keeps the backup password in
Windows Credential Manager, supports scheduled backups, and can restore a
repository into a selected folder.

## Install

1. Download `GitLetopisSetup.exe` from this folder.
2. Run the setup and follow the Windows installer steps.
3. Start GitLetopis from the Start menu. The first-run guide explains GitHub
   CLI sign-in, repository access, backup location, password, and schedule.

The installer is per-user and does not require administrator rights. GitHub CLI
is the default authentication route; the guide links to the official account
creation and `gh auth login` instructions.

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

## Changes in version 1.0.1

Corrected template-compliant WDUi installer and updater; version 1.0.1.
