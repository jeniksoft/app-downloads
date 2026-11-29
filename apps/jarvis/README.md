# Project codename: Jarvis

**Language:** **English (default)** · [Čeština](README.cs.md)

<p><a href="README.cs.md">🇨🇿 <strong>Otevřít český README</strong></a></p>

**Jarvis is an internal project codename, not the final product name.**

The target is a free **Personal 1.0.0** edition. When it is ready for public
release, it will be published under a different product name.

There is currently no public installer available. Earlier development and beta
builds were removed from the download channel because they did not meet the
target quality and scope for version 1.0.0.

## Feedback

Jarvis is a publicly tracked development project:

- [🐞 Report a bug](https://github.com/jeniksoft/app-downloads/issues/new?template=bug_report.yml)
- [💡 Suggest an improvement](https://github.com/jeniksoft/app-downloads/issues/new?template=feature_request.yml)
- [💬 Start a discussion](https://github.com/jeniksoft/app-downloads/discussions)

Do not post passwords, tokens, personal data or complete private logs. Attach
only cleaned and necessary information.

## Age restriction (18+)

Jarvis is intended exclusively for adults aged 18 and over. If you are under
18, do not use Jarvis.

<!-- JARVIS_IMPLEMENTATION_PROGRESS_BEGIN -->
## Jarvis Personal: implementation roadmap status

**796 / 951 = 83.70% with implementation evidence**

Implementation evidence counts `verified`, `implemented-unverified` and
`release-ready` slices. `implemented-unverified` is not verification or release
acceptance. Retired weighted progress views are not displayed here.

| Roadmap group | With implementation evidence / total |
| --- | ---: |
| Platform foundations | 55 / 55 |
| Runtime core | 64 / 64 |
| Personal 1.0.0 | 144 / 149 |
| Optional tracks | 138 / 166 |
| Teams | 70 / 70 |
| Enterprise | 63 / 63 |
| Cross-cutting capability tracks | 262 / 384 |

Status: 499 verified, 297 implemented-unverified, 0 release-ready,
4 in-progress, 149 architecture-only, 2 deferred.

This number is **not** production readiness, live QA or release acceptance.
The [detailed snapshot](progress.json) may contain older QA fields using a
different methodology.
<!-- JARVIS_IMPLEMENTATION_PROGRESS_END -->

<!-- JARVIS_SPEECH_ROLES_BEGIN -->
## Speech model roles

The Model Library exposes separate `TTS` (text-to-speech) and `STT`
(speech-to-text) roles. They are independent authorization modes for local and
cloud identities; a cloud candidate additionally needs an independent
`Cloud` grant. Local models remain user-managed and are not interchangeable
with a cloud provider.

This is a catalog and authorization boundary, not proof of live voice
operation. A live TTS -> audio endpoint/loopback -> STT path counts only after
the actual effect, durable audio receipt, read-back and semantic quality are
verified. A cloud PASS never substitutes for a separate local-model pass.
<!-- JARVIS_SPEECH_ROLES_END -->

<!-- JARVIS_CAPABILITY_MAP_BEGIN -->
## Capability constellation

![Maunder Jarvis capability constellation](visuals/capability-map.en.svg)

This is a dependency graph of capabilities, not a list of scenario ranges.
Each node shows implementation state, QA state and associated scenario
coverage; arrows point from prerequisites to dependent capabilities.

**Snapshot:** live scenario inventory · source revision `e350e38a0813fb6f` ·
12 capability nodes

| State | Nodes |
| --- | ---: |
| Tested | 2 |
| Testing | 5 |
| Not Tested | 4 |
| Not Implemented | 1 |

`TESTED` means evidence-bound PASS, not release acceptance. `TESTING` means
that part of the capability is evidenced or currently being verified.
`NOT_TESTED` has no current QA evidence. `NOT_IMPLEMENTED` remains
architecture-only. The graph intentionally includes future dependencies.

### Updating without GitHub Actions

Refresh the map locally from the scenario runtime. From this repository, run
one command with a local CPM checkout and its sanitised scenario ledger:

```powershell
python tools/update_jarvis_capability_map.py --cpm-root Z:\Codex\CPM --state Z:\Codex\CPM\qa\scenario-state.json
python tools/generate_jarvis_capability_map.py --check
```

The bridge transfers only machine-readable inventory: no prompts, secrets or
raw model output. The generator is deterministic and changes only
`capability-status.json`, both language SVG maps and the marked README
sections. There is no workflow, paid runner or network call; publish changes
through a normal protected PR.
<!-- JARVIS_CAPABILITY_MAP_END -->

<!-- JARVIS_SCENARIO_MAP_BEGIN -->
## Single-computer QA scenario map

![Jarvis single-computer scenario status map](visuals/scenario-map.en.svg)

This map is the public, sanitised projection of the deterministic scenario
runtime. It covers **640 scenarios**: **105 PASS**,
535 not run, 0 failed, 0 unknown and
0 impacted by a dependency change. The next scheduler item is
**F96**. A PASS is counted only after route,
result, durable receipt, target-effect/read-back and semantic verification.

Completed scenario IDs in this snapshot: `F00, F01, F02, F03, F04, F05, F06, F07, F08, F09, F10, F11, F12, F13, F14, F15, F16, F17, F18, F19, F20, F21, F22, F23, F24, F25, F26, F27, F28, F29, F30, F31, F32, F33, F34, F35, F36, F37, F38, F39, F40, F41, F42, F43, F44, F45, F46, F47, F48, F49, F50, F51, F52, F53, F54, F55, F56, F57, F58, F59, F60, F61, F62, F63, F64, F65, F66, F67, F68, F69, F70, F71, F72, F73, F74, F75, F76, F77, F78, F79, F80, F81, F82, F83, F84, F85, F86, F87, F88, F89, F90, F91, F92, F93, F94, F95, F480, F481, F482, F483, F484, F485, F486, F487, F488`.

The machine-readable snapshot is [`scenario-status.json`](scenario-status.json).
It contains only scenario IDs, statuses and ten-scenario blocks; prompts,
evidence paths, workspace paths, model output and host identifiers are excluded.
Source revision: `4cef17d677e65af453499755b1b0819b1104c4dda8d8950d113745fe275e45f0`. This is QA progress, not a
release-readiness claim.
<!-- JARVIS_SCENARIO_MAP_END -->

<!-- JARVIS_ROADMAP_GRAPHS_BEGIN -->
## Roadmap graphs

The complete roadmap visuals live in a [separate English graph page](ROADMAP_GRAPHS.md),
so this README stays compact and each graph can be opened separately on mobile.
A [Czech graph page](ROADMAP_GRAPHS.cs.md) is available as well.

Direct sources: [implementation overview](visuals/implementation-overview.svg) ·
[architecture dependencies](visuals/architecture-map.svg) ·
[architecture chapters](visuals/architecture-chapters.svg) ·
[progress history](visuals/progress-history.svg) ·
[milestone evidence](visuals/milestone-evidence.svg) ·
[roadmap and edition history](visuals/roadmap-editions.svg).

Roadmap metrics are separate from the single-computer QA PASS count above.
<!-- JARVIS_ROADMAP_GRAPHS_END -->

## What is being prepared

Personal 1.0.0 is intended to be a local-first personal Windows agent. It may
use local models, models on a LAN or a provider selected by the user; it must
not require a mandatory Jeniksoft inference cloud or Jeniksoft token payments.

Current work focuses on reliability, recovery, action safety, evidence and
source handling, memory, support/reproduction, supervised self-development,
installation/rollback and validation on real computers.

## Availability

No public release date has been set. Version 1.0.0 will be published only
after the release gates are satisfied; implementation count alone is not a
release claim.
