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
## Jarvis Personal: stav implementace z roadmapy

**796 / 1003 = 79.36 % s implementační evidencí**

Všechny vrcholové i vnořené řezy mají stejnou váhu. Implementační evidence počítá stavy verified, implemented-unverified a release-ready; implemented-unverified není ověření ani release acceptance. Staré vážené evidenční přehledy se nezobrazují.

| Roadmapová skupina | S implementační evidencí / celkem |
| --- | ---: |
| Platformní základy | 55 / 55 |
| Jádro runtime | 64 / 64 |
| Personal 1.0.0 | 144 / 149 |
| Volitelné tratě | 138 / 167 |
| Teams | 70 / 70 |
| Enterprise | 63 / 63 |
| Průřezové capability tratě | 262 / 435 |

Stav: 499 verified, 297 implemented-unverified, 0 release-ready, 5 in-progress, 200 architecture-only, 2 deferred.

Toto číslo NENÍ produkční připravenost, živé QA ani release akceptace. [Detailní snapshot](progress.json) může obsahovat historická QA pole s jinou metodikou.

<!-- JARVIS_IMPLEMENTATION_PROGRESS_END -->

<!-- JARVIS_CAPABILITY_MAP_BEGIN -->
## Capability constellation

![Maunder Jarvis capability constellation](visuals/capability-map.en.svg)

This is a dependency graph of capabilities, not a list of scenario ranges.
Each node shows implementation state, QA state and associated scenario
coverage; arrows point from prerequisites to dependent capabilities.

**Snapshot:** live scenario inventory · source revision `7eff05473f575df2` ·
12 capability nodes

| State | Nodes |
| --- | ---: |
| Tested | 5 |
| Testing | 6 |
| Not Tested | 0 |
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
runtime. It covers **640 scenarios**: **459 PASS**,
181 not run, 0 failed, 0 unknown and
0 impacted by a dependency change. The next scheduler item is
**F450**. A PASS is counted only after route,
result, durable receipt, target-effect/read-back and semantic verification.

Completed scenario IDs in this snapshot: `F00, F01, F02, F03, F04, F05, F06, F07, F08, F09, F10, F11, F12, F13, F14, F15, F16, F17, F18, F19, F20, F21, F22, F23, F24, F25, F26, F27, F28, F29, F30, F31, F32, F33, F34, F35, F36, F37, F38, F39, F40, F41, F42, F43, F44, F45, F46, F47, F48, F49, F50, F51, F52, F53, F54, F55, F56, F57, F58, F59, F60, F61, F62, F63, F64, F65, F66, F67, F68, F69, F70, F71, F72, F73, F74, F75, F76, F77, F78, F79, F80, F81, F82, F83, F84, F85, F86, F87, F88, F89, F90, F91, F92, F93, F94, F95, F96, F97, F98, F99, F100, F101, F102, F103, F104, F105, F106, F107, F108, F109, F110, F111, F112, F113, F114, F115, F116, F117, F118, F119, F120, F121, F122, F123, F124, F125, F126, F127, F128, F129, F130, F131, F132, F133, F134, F135, F136, F137, F138, F139, F140, F141, F142, F143, F144, F145, F146, F147, F148, F149, F150, F151, F152, F153, F154, F155, F156, F157, F158, F159, F160, F161, F162, F163, F164, F165, F166, F167, F168, F169, F170, F171, F172, F173, F174, F175, F176, F177, F178, F179, F180, F181, F182, F183, F184, F185, F186, F187, F188, F189, F190, F191, F192, F193, F194, F195, F196, F197, F198, F199, F200, F201, F202, F203, F204, F205, F206, F207, F208, F209, F210, F211, F212, F213, F214, F215, F216, F217, F218, F219, F220, F221, F222, F223, F224, F225, F226, F227, F228, F229, F230, F231, F232, F233, F234, F235, F236, F237, F238, F239, F240, F241, F242, F243, F244, F245, F246, F247, F248, F249, F250, F251, F252, F253, F254, F255, F256, F257, F258, F259, F260, F261, F262, F263, F264, F265, F266, F267, F268, F269, F270, F271, F272, F273, F274, F275, F276, F277, F278, F279, F280, F281, F282, F283, F284, F285, F286, F287, F288, F289, F290, F291, F292, F293, F294, F295, F296, F297, F298, F299, F300, F301, F302, F303, F304, F305, F306, F307, F308, F309, F310, F311, F312, F313, F314, F315, F316, F317, F318, F319, F320, F321, F322, F323, F324, F325, F326, F327, F328, F329, F330, F331, F332, F333, F334, F335, F336, F337, F338, F339, F340, F341, F342, F343, F344, F345, F346, F347, F348, F349, F350, F351, F352, F353, F354, F355, F356, F357, F358, F359, F360, F361, F362, F363, F364, F365, F366, F367, F368, F369, F370, F371, F372, F373, F374, F375, F376, F377, F378, F379, F380, F381, F382, F383, F384, F385, F386, F387, F388, F389, F390, F391, F392, F393, F394, F395, F396, F397, F398, F399, F400, F401, F402, F403, F404, F405, F406, F407, F408, F409, F410, F411, F412, F413, F414, F415, F416, F417, F418, F419, F420, F421, F422, F423, F424, F425, F426, F427, F428, F429, F430, F431, F432, F433, F434, F435, F436, F437, F438, F439, F440, F441, F442, F443, F444, F445, F446, F447, F448, F449, F480, F481, F482, F483, F484, F485, F486, F487, F488`.

The machine-readable snapshot is [`scenario-status.json`](scenario-status.json),
and the regularly refreshed evidence table is [`scenario-report.md`](scenario-report.md).
It contains only scenario IDs, statuses and ten-scenario blocks; prompts,
evidence paths, workspace paths, model output and host identifiers are excluded.
Source revision: `7eff05473f575df2b94cb50bd0c356df93f54ccec0b36e01fb36aed32436fe26`. Export the snapshot from the
canonical scenario runtime's `public` command before regenerating this map and
report; legacy snapshots without the runtime freshness attestation are
rejected. This is QA progress, not a release-readiness claim.
<!-- JARVIS_SCENARIO_MAP_END -->

<!-- JARVIS_ROADMAP_GRAPHS_BEGIN -->
## Roadmap graphs

The roadmap visuals are part of this repository. The compact graphs are shown
below; the detailed graph index is a separate Markdown page so GitHub can
render the roadmap in bounded pages instead of trying to display one 60,000px
SVG.

![Jarvis roadmap implementation overview](visuals/implementation-overview.svg)

![Jarvis architecture dependency graph](visuals/architecture-map.svg)

![Jarvis architecture chapters](visuals/architecture-chapters.svg)

![Jarvis progress history](visuals/progress-history.svg)

[Detailed roadmap graph index](visuals/roadmap-graphs.md) ·
[Czech graph index](visuals/roadmap-graphs.cs.md).
The roadmap metrics are separate from the single-computer QA PASS count above.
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
