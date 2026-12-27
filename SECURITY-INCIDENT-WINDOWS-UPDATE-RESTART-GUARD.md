# Security incident: Windows Update Restart Guard

**Status: previous build withdrawn. Replacement build 1.0.145 is the only
listed build after a focused source review and local Microsoft Defender scan.**

The replacement setup has SHA-256
`523D32BCF0E0CFC6E701C42A3401C1CF1E8553C4AF9EF6098AFFCD598F9C3A09`.
The scan reported no threats for the new EXE, setup wrapper and MSI. This is
evidence for those exact artifacts, not an absolute guarantee for every
machine or security product.

On 27 December 2026 Windows Security reported the installed
`WindowsUpdateRestartGuard.exe` as a **serious Trojan-style threat** and
successfully restored/quarantined the affected items. The visible report had
category **Trojan horse**, ThreatID **2147814523**, and the generic message
that the program performs commands given by an attacker. The report did not
identify a specific malware family, so this notice does not claim that the
application was proven malicious or safe.

The affected installation included the executable under
`C:\Program Files\WindowsUpdateRestartGuard\` and shortcuts in Start Menu and
Startup. The old implementation also contained behavior that overlaps common
malware heuristics:

- a fresh install could create a Startup shortcut and run in the background;
- setup/repair wrote machine-wide Windows Update policy values;
- the optional continuous-protection mode launched an elevated setup and
  created a hidden `schtasks` task running as `SYSTEM` with highest privileges;
- the updater downloaded a setup and could launch it silently through UAC.

These actions were intended as Restart Guard features, but they combine
persistence, elevation, scheduled execution, and system-policy changes. That
combination is sufficient to explain a Defender behavioral classification even
without an identified malware family. The exact Defender signature and the
underlying cause remain **unknown**.

## What users should do

1. Do not download or run an older Restart Guard setup, and do not restore it
   from Defender quarantine or add a Defender exclusion.
2. If it is installed, uninstall it from Windows Settings → Apps → Installed
   apps, then run a full Microsoft Defender scan.
3. Check Startup apps and Task Scheduler for the names
   `Windows Update Restart Guard` and
   `WindowsUpdateRestartGuard-ContinuousProtectionMonitor`. Remove only entries
   that are confirmed to belong to this withdrawn application; do not delete
   unrelated Windows Update tasks.
4. If Windows Update policies were changed, review them through Windows Update
   settings or your organization’s Group Policy. Do not blindly delete policy
   keys on a managed computer.
5. If you have evidence of a separate compromise, preserve the Defender event
   details and contact Microsoft support or your security administrator.

The source and local build artifacts are retained for audit. The old ADPR
publication was cancelled; the public ADPU entry points to the replacement
build and this notice. Automatic in-app update downloads remain disabled in
the security rewrite until a separately reviewed manifest/update flow is
approved.

Removing these files from GitHub does not erase historical Git objects and
cannot guarantee that GitHub will take no further account action. It removes
the active download links and documents the incident for anyone finding an old
copy.
