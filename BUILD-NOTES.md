# OpenYAMM 3.20 local integration (2026-12-14)

The Windows workflow will build v3.19 and v3.20 together over the confirmed 3.11 #61 update baseline,
`minotaur-3.11-5e6d306ea3c9-61-1` (source `5e6d306ea3c9dca420ba72beae8188bc9f0aa346`).
It targets upstream `027e4fee6176a3f58e596b5297f38b9097e20568` and adds the `upstream320` group and release
scenarios. The scenario job retains the v209 fixture. The Windows build will record the packaged commit and
the delta from #61 in `BUILD-REVISION.txt`. The current confirmed Windows install remains #61.
Linux built all three targets and passed the 24 groups and 117 scenario runs, including Medusa school-link.
[Integration record](docs/research/openyamm-3.20-integration.md)

Windows run #62 (`49251981509`, source `ffb2aaff4dcc`) built `minotaur-3.20-ffb2aaff4dcc-62-1` over #61, and
every job passed: preflight, desktop content, program and tests, packages and scenarios, and the PowerShell 5.1
updater tests. The ZIP has 5 916 300 777 bytes, SHA-256
`62da55b0f4c94c5fce1f65f0910dae1e37a52c091148e650dd4554fed44e2047`, with 142 changed packs. On 2026-12-14 the
author installed #62 on Windows 11. Choosing the Medusa ruleset on the continent screen closed the game with
`Missing menu element: ContinentSelectionEnrothButton`. The start cards had used the per-continent elements that
OpenYAMM 3.2 replaced with a card template. Headless new games skip that screen, so 3.2 to 3.20 shipped the fault.
The cards now use the template, and a test lays them out. The author chose a small update over the installed #62:
its run baseline, unchanged, is in `packaging/minotaur/bases/` and is the `latest-baseline`. #61 stays the
confirmed base until a build with the fix passes the author's check.

Windows run #63 (`49304489643`, source `f3c1a72440af`) built `minotaur-3.20-f3c1a72440af-63-1` over #62, and
every job passed. Its ZIP has 29 055 004 bytes, SHA-256
`99ff2539a50e817819246099036097c12928b8255184031eda898986801a4765`. It changes only the program: 0 changed
packs and 418 reused. On 2026-12-14 the author installed #63 over #62 on Windows 11. A new Medusa game starts in
the School of Magic, and older saves load. #63 is the confirmed installed base for the next Windows update. Its run
baseline is in `packaging/minotaur/bases/`, unchanged, and is the `latest-baseline`. To reach #63 from #61,
install the #62 update and then the #63 update.

# OpenYAMM 3.19 local integration (2026-12-14)

The port integrates OpenYAMM `21b6089382eca628b6e27180fb06f25ca37a0161`.
The Windows workflow uses the confirmed 3.11 #61 baseline,
`minotaur-3.11-5e6d306ea3c9-61-1`. Its scenario job checks out the v209 fixture and reruns the save migration
and a Rise of Baa scenario against the packaged game. The game writes `OYMINO1/v231`.
Linux built the game and both test targets and passed the 31 workflow scenarios in 631 steps.
The Linux verification and pending Windows checks are recorded in the integration report.
[Integration record](docs/research/openyamm-3.19-integration.md)

# OpenYAMM 3.11 local integration (2026-12-08)

The port integrates OpenYAMM `9b027ef1ae709a21023b3deee168dfbe0208ab6c`. The Windows workflow targets
the confirmed 3.8 #59 baseline, `minotaur-3.8-4d8e1fb9dec9-59-1`, source
`4d8e1fb9dec97b8eef4b2b76ef95533a8e30c4fa`. It will record the packaged commit and changes since #59
in `BUILD-REVISION.txt`. Linux built the game and both test targets. All 21 test groups, 29 workflow scenarios,
seven changed upstream scenarios, five named-mod and co-op scenarios and the 94-map Roguelike pool passed.
The writer emits `OYMINO1/v209`.
[Integration record and Linux checks](docs/research/openyamm-3.11-integration.md)

Windows run #61 (`47978447755`, source `5e6d306ea3c9`) built `minotaur-3.11-5e6d306ea3c9-61-1` over #59:
preflight, desktop content, program and tests, and the PowerShell 5.1 updater tests passed, and the packaging job
uploaded the ZIP (2 212 488 243 bytes, SHA-256 `ef6cb3e61e6bc99fe967df0aa10a045f74d04ecda497654baf121411cfdaa9ab`)
and its baseline. Its last step, playing the packaged game, stopped on `rulesets/roguelike_v207_save.yml` because
the workflow did not check out the new v207 fixture; `d278cb73a` adds it. On 2026-12-08 the author installed #61
on Windows 11 and found no visible errors. #61 is the confirmed installed base for the next Windows update
(`packaging/minotaur/latest-baseline.json`; the base file is the run's metadata baseline, unchanged).
`minotaur-release-3.11.yml` publishes the unchanged CI ZIP in two parts with `Join-MinotaurUpdate.cmd`,
`SHA256SUMS.txt`, the update report and the baseline as the latest release before the artifact expires on
2026-12-15.

# OpenYAMM 3.10 local integration (2026-12-04)

The port integrates OpenYAMM `3dc0fbe80f6b41d787cfdac1cc8ff7c078355021`. The Windows 3.10 update targets
the confirmed 3.8 #59 baseline, version `minotaur-3.8-4d8e1fb9dec9-59-1`, source
`4d8e1fb9dec97b8eef4b2b76ef95533a8e30c4fa`. The author installed and checked #59 over #57 on Windows 11
on 2026-12-04. Since #59 the port integrates OpenYAMM 3.9 and 3.10, including Xeen voices and collision fixes,
updated MM6–MM8 models, Hesper weather and map updates, and co-op fixes. The workflow will record the
packaged commit SHA and the changed files since #59 in `BUILD-REVISION.txt`.
Linux built the game and both test targets after the co-op actor record fix
`5c2c3e9f17129276caaeb60c630fc5ae139c014e`. All 20 test groups, 28 workflow scenarios, 10 changed upstream
scenarios and the 94-map Roguelike pool passed. The writer emits `OYMINO1/v207`. On 2026-12-08 the author
installed Windows build #60 on Windows 11: it starts and loads without visible errors. #60 was not made a base;
the 3.11 build #61 replaced it.
[Linux preflight and integration record](docs/research/openyamm-3.10-integration.md)

# OpenYAMM 3.8 integration and Windows test ZIP (2026-12-02)

Windows run [#59](https://github.com/Plane-PPP/openyamm/actions/runs/46895862428), attempt 1, built source
`4d8e1fb9dec97b8eef4b2b76ef95533a8e30c4fa`. The update base is Windows 3.6 #57, source
`d24d7fc60ce6988a3d624333c7547a33e13ad20d`, version `minotaur-3.6-d24d7fc60ce6-57-1`. The installer applies it to
exactly #57 (not over #58). Since #57 this build integrates OpenYAMM 3.7 and 3.8, the decoration-row fix of #58, the
portrait picker's layout and the indoor bake series (`[video] directional_lightmaps`, off by default).
[Changes since #57](https://github.com/Plane-PPP/openyamm/compare/d24d7fc60ce6988a3d624333c7547a33e13ad20d...4d8e1fb9dec97b8eef4b2b76ef95533a8e30c4fa) ·
[Integration and local preflight](https://github.com/Plane-PPP/openyamm/blob/4d8e1fb9dec97b8eef4b2b76ef95533a8e30c4fa/docs/research/openyamm-3.8-integration.md)

Local preflight repeated the #57 procedure (18 CI groups, 28 release scenarios, the 94-map Roguelike pool, the
`OYMINO1/v207` writer, packaging, base #57) and the bake series' own tests and GLES shaders. GitHub ran exactly one
`workflow_dispatch` on this SHA; all five jobs passed.

[Download Windows x64 update #59](https://github.com/Plane-PPP/openyamm/actions/runs/46895862428/artifacts/15624090568)
until 2026-12-09 15:16 UTC. The ZIP contains 33 changed packs and reuses 360. Size 1,475,854,208 bytes (one part).
SHA-256 `5079df16559b86c0b21088efeb98900fdbfd945818151e1d87c6ac740f02ea65`, as the GitHub artifact digest.

On this machine, after the port was accepted, Map Studio's windowed game of the same tree showed the portrait picker as
the research branch's reference frame, and the Medusa slice 0.8-baked-light loaded its city and undercroft bakes
with and without `directional_lightmaps`. On 2026-12-04 the author installed #59 over #57 on Windows 11 and
confirmed the portrait picker and its OK button. #59 is the confirmed installed base for the next Windows update
(`packaging/minotaur/latest-baseline.json`). The prepared `minotaur-release-3.8.yml` publishes the unchanged
CI ZIP as one release asset with `SHA256SUMS.txt`, the update report and the baseline. Its notes ask players to
check the ZIP's SHA-256 before unpacking.

# OpenYAMM 3.6 integration and Windows test ZIP (2026-11-30)

Windows run [#57](https://github.com/Plane-PPP/openyamm/actions/runs/46370215906), attempt 1, built source
`d24d7fc60ce6988a3d624333c7547a33e13ad20d`. The update base is Windows 3.4 #55, source
`f889707944cee688d702bac066287b6dd0339b5d`, version `minotaur-3.4-f889707944ce-55-1`. Since #55 this build
integrates OpenYAMM 3.5 and 3.6, retains legacy Minotaur saves and adds Hesper to the desktop content and installer.
The co-op quest pouch preserves the upstream guest safeguards and Minotaur stack operations. The New Sorpigal
test uses the CMake source root on Windows.
[Changes since #55](https://github.com/Plane-PPP/openyamm/compare/f889707944cee688d702bac066287b6dd0339b5d...d24d7fc60ce6988a3d624333c7547a33e13ad20d) ·
[Integration and local preflight](https://github.com/Plane-PPP/openyamm/blob/d24d7fc60ce6988a3d624333c7547a33e13ad20d/docs/research/openyamm-3.6-integration.md)

Local preflight repeated the #55 procedure, including 16 CI groups, 28 release scenarios, the 94-map Roguelike pool,
the `OYMINO1/v207` save writer, and packaging checks. GitHub ran exactly one `workflow_dispatch` on this SHA.
All five jobs passed, including the Windows PowerShell 5.1 installer tests, all 16 Windows groups, and 28 scenarios.

[Download Windows x64 update #57](https://github.com/Plane-PPP/openyamm/actions/runs/46370215906/artifacts/15357253108)
until 2026-12-07 08:08 UTC. The ZIP contains 98 changed packs and reuses 288. Size 3,354,098,197 bytes. SHA-256
`5c59028ac5ca4c22e782fc357bf458a9c5d14f66e39a657506eae91fbb5bbb72`. The GitHub artifact digest and size match the
builder's report. Range reads verified the ZIP directory, manifest, baseline and installer files.

On 2026-12-01 the user installed #57 over #55 on Windows 11: old saves and the Medusa school level load. The first
unpacking reported CRC errors in the `hesper.models.*` packs because the aria2c download had not finished (an
`.aria2` file lay beside the ZIP); the completed download installed cleanly. #57 became the confirmed installed
base for #59. `minotaur-release-3.6.yml` publishes the unchanged ZIP in two parts with
`Join-MinotaurUpdate.cmd`, and the release notes ask for the SHA-256 check before unpacking.

# OpenYAMM 3.5 integration and Windows test ZIP (2026-11-29)

Windows run [#56](https://github.com/Plane-PPP/openyamm/actions/runs/46285383688) built source
`7034af0d2bec227e6a6bbe9ee493c7b718f30b0e`. Its update base is Windows 3.4 #55, source
`f889707944cee688d702bac066287b6dd0339b5d`, version `minotaur-3.4-f889707944ce-55-1`. Since #55, this build
integrates OpenYAMM 3.5 (`77fa3d8287a4fbfaa22649e7e4574d24f14cf647`), preserves legacy Minotaur saves,
and adds the 3.5 test group and a frozen 3.4 save fixture to the Windows checks.
[Changes since #55](https://github.com/Plane-PPP/openyamm/compare/f889707944cee688d702bac066287b6dd0339b5d...7034af0d2bec227e6a6bbe9ee493c7b718f30b0e) ·
[Local integration](docs/research/openyamm-3.5-integration.md)

Preflight, the offline installer tests, the program and shader build, ZIP packaging and all 28 packaged-game
scenarios passed. The run is marked `failure` because the New Sorpigal terrain mask test resolved `assets_dev`
from a relative `__FILE__` path in the Windows build. The remaining 960 cases in that unit selection passed.
[Windows test job](https://github.com/Plane-PPP/openyamm/actions/runs/46285383688/job/141416911994)

[Test ZIP](https://github.com/Plane-PPP/openyamm/actions/runs/46285383688/artifacts/15322416909) contains 19 changed
packs and reuses 305. Size 860,345,221 bytes, SHA-256
`3228fb3aab472b11f10a27bbebaba5ce2659e9bcb01f084b48138c4296b5b53c`. The artifact digest and size match the
builder's report. Range reads verified the ZIP directory, manifest, baseline and installer files. Manual Windows 11
installation remains pending. #55 remains the confirmed Windows base.

# OpenYAMM 3.4 integration — local port (2026-11-26)

Integration branch `integration/minotaur-v3.4-20261126`, upstream v3.4
`91540f225bc7f07dc5ba03262e53b076b1cf60d4`. The Minotaur workflow identifies the new release and checks
the v3.2 save fixture. The installed 3.2 build #54 is the selected update base. The Windows build and package
for 3.4 remain pending. [Local integration and verification](docs/research/openyamm-3.4-integration.md).

# OpenYAMM 3.2 integration — local port (2026-11-24)

Source branch `integration/minotaur-v3.2-20261124`, upstream v3.2 `2539b76596c815be1edd86c703e2a6c98cd6d918`.
The workflow checks out the new Xeen world and validates its update packs. It retains the existing selected
update base. [Local checks and integration details](docs/research/openyamm-3.2-integration.md).

Windows: run [#54](https://github.com/Plane-PPP/openyamm/actions/runs/45329059011) from `9e3596663bd6c03a7990c028c1c12ca1eed554ff`
passed every job; `Minotaur-Update-minotaur-3.2-9e3596663bd6-54-1.zip` (2 322 561 079 bytes, over patch #53) was
installed and checked by the user 2026-11-24. It is the update base now (`packaging/minotaur/bases/`), and
`.github/workflows/minotaur-release-3.2.yml` publishes it and #53 as releases (the 3.2 ZIP in two parts: release
assets must be under 2 GiB).

# OpenYAMM 2.7 integration + Roguelike v2 — verified Windows update over patch #51 (2026-11-18)

Windows executable source: `f4dd6d0f33b506f6d757f866aab90bd7d7c76317`.
Branch: `integration/minotaur-v2.7-20261117`; official target v2.7 `71235186061e3e9c307cd09d242877433b924f39`.
[CI run 44256532900 (#53)](https://github.com/Plane-PPP/openyamm/actions/runs/44256532900), 07:08-08:11 UTC: preflight,
offline installer tests, desktop content, the program with all 12 Windows test groups and the package with all 24
scenarios passed; the whole workflow succeeded. Later documentation-only commits do not change the packaged executable
source SHA.
Version: `minotaur-2.7-f4dd6d0f33b5-53-1`.
[Download the update ZIP](https://github.com/Plane-PPP/openyamm/actions/runs/44256532900/artifacts/14409626776):
444,754,939 bytes, SHA256 `2caa93fd6819aea52f4604c417d428ec4d45a018cb986710b11e9d9940d1f089`, expires
2026-11-25 08:07 UTC (Actions retention). It applies only to `minotaur-2.4-51ec30f41533-51-1`: 12 changed content packs
(418,516,203 bytes) are shipped, 283 are reused from the installation.

Previous confirmed build: patch #51 `minotaur-2.4-51ec30f41533-51-1`, source `51ec30f41533c30683635697bbdbf71ba7887488`,
[run 44083463333](https://github.com/Plane-PPP/openyamm/actions/runs/44083463333), installed and played by the user.
It is the update base: `packaging/minotaur/bases/minotaur-2.4-51ec30f41533-51-1.json` is that run's metadata artifact
as downloaded. The package's changed files against 51ec30f4 are appended to its own BUILD-NOTES.md by the Windows job.

Windows test groups (cases): gameplay 294, world 7, medusa-importer 49, updater 17, upstream-ai 155, upstream-indoor 20,
roguelike 47, mm9 187, upstream24 431, upstream27 42, native-ui 28, maw24 347 — all passed, including the cases whose
resources the sparse Linux checkout lacks. Scenarios of the package: the 15 release scenarios, MM9 shop after a world
switch, Medusa's start, the four Roguelike scenarios (run to victory, v184 and #51 saves, three worlds), the standard
exit dialog, the MM8 plane gateway and the MAW potion turn. Run #52 (44255438450) was cancelled before compiling: the
Windows compile fix below came after it.

Compared with #51: the official 2.7 merge (2.5-2.7: HUD draw list, Chinese, remappable solo bar, Manathirst, potion
upkeep orders, named mods, scene overlays, the loot filter, Map Studio and the shared `core/`, MAW pouches, the
ground-item spotter, turn-based hazards), keeping Minotaur, Medusa, the portrait importer and Roguelike. Save writer
OYMINO1/v194 = upstream schema 193; 2.7's MAW talent migrations are deferred for mod saves and skipped for a Roguelike
run; a frozen fixture of the #51 writer. Roguelike v2: 94 MM6-MM9 dungeons drawn by stage (route [1, 2, 3, 4], kept in
the save; a #51 run keeps its route), a lone guardian at x2 hit points, corpses present on arrival not counted, a map
with nothing to fight opens its way. The camp sells the brewable bottle 220; #51's bottles 1765 become 220 on load. The
Piercing Arrows card plays as 2.7's Chaining Arrows (2.7 removed the piercing flight). CI: `/core/` and
`/third_party/cgltf/` checked out, as upstream 2.7; one line of upstream's `core/compile/EditorDocument.cpp` made to
compile on Windows (the unit tests link it; upstream builds neither on Windows).

Linux checks: [integration record](docs/research/openyamm-2.7-integration.md); before the run a MinGW-w64 syntax
check of the 712 units the Windows job compiles found no other Windows-only error. No installation, screen or
playthrough check on Windows yet; no release, tag, main merge or baseline promotion.

# OpenYAMM 2.4 integration — verified Windows x64 ZIP (2026-11-15)

Windows executable source: `b54edf462b4ec4da50452926497399211df7c50b`.
Branch: `integration/minotaur-v2.4-20261115`; official target `f052579667e2233d6318d9855dce29097e8ca9ef`.
[Final CI](https://github.com/Plane-PPP/openyamm/actions/runs/43735792016): program, both test targets,
all11 selected Windows test groups, offline installer tests, full package/resource verification and all18
installed-packs scenarios passed. The entire workflow succeeded.
Later documentation-only commits on this branch do not change the packaged executable source SHA.
Version: `minotaur-2.4-b54edf462b4e-48-1`.
[Download full Windows x64 ZIP](https://github.com/Plane-PPP/openyamm/actions/runs/43735792016/artifacts/14171981107):
10,351,504,677bytes, expires2026-11-22 17:08:34UTC (Actions retention).
SHA256: `885279ef27d96eb6d3c7b961a5b326b180b5fcbbd30796125ffbfec255219918`.
The294 content packs are reused unchanged from verified run43720418061/source763f7701;
the executable is newly built from b54edf46. No local10GB download is claimed.

Previous confirmed complete Windows source: `da1bb1624580ceb7caa3626d637c020727f5aa46`,
[successful2.3 run43598461895](https://github.com/Plane-PPP/openyamm/actions/runs/43598461895),
package `minotaur-2.3-da1bb1624580-46-1`. Actions API confirmed its success and exact head SHA;
the specific installation used by the player was not hashed.
Compared with that package: full official2.4 merge (MAW solo/talents/action bar, UI/input/spell/item/combat
fixes), all Minotaur/Medusa/importer/Roguelike features retained; save writer184->official183 with explicit
old mod180->179 migration and two genuine old-writer fixtures; minimal departure-dialog/Camp ownership fix;
MAW solo extra targets retain the existing one-Lethal-Strike-roll-per-action rule. No new game design.
Additional changes are regression tests, fixture settings, portable NTFS asset assertions and11 CI groups.

Linux game/unit/runtime targets built under safe-heavy-run/jobs4; focused328cases/52,719assertions,
MAW330/49,583 and native UI28/2,903 passed (profiles overlap). Sixteen headless scenarios/302steps passed.
Windows4vCPU/jobs4, sampled whole-runner peak7.06GiB, no resource guard stop. The cached second build took
225.03s for the program and115.22s for test targets. No full-suite or manual/GPU/playthrough claim.

[Full integration, conflict, save, P0 and verification report](docs/research/openyamm-2.4-integration.md).
[Fable handoff](docs/research/roguelike-first-playtest-2026-11-15/03-fable-handoff.md).
Use a separate full installation and copies of old saves/custom imports; save into a new slot.
No public release, tag, main merge, updater publication or automatic baseline promotion.
Historical notes below describe their own checkpoints, not this delivery.

# Roguelike skeleton /2.3 — local Linux verification, no Windows package

Verified base530d75a3b65cf7b2b7e0c4020cdd936fcc7fb66b, branch integration/minotaur-v2.3-20261113.
Skeleton branch integration/minotaur-v2.3-roguelike-20261113:8run tests/599assertions and original48step scenario passed.
Combined selected unit277/50364 and native26/3328passed; safe-heavy-run jobs4, no Vulkan build.
Source and limits: docs/research/minotaur-2.3-roguelike.md. Previous1.21 remains the actual published Windows package.

# OpenYAMM2.3 / Minotaur — integration in progress, no new Windows build

Base54efa0e975420b7544837244ec5d465923cf1dc4; official target f4a6b8032759a218505532b2600ac56b6d80c7af.
Isolated integration/minotaur-v2.3-20261113 worktree; pending merge, no new source commit yet.
Medusa content pinned347fb2185a29dfd3d2eca47e61f2a13e476cf65b; importer excludes TEST ONLY72200416.
Save OYMINO1/v180 maps to179, previous155 to154. Genuine frozen155 captured before merge.
Linux game and both test targets built. Focused unit269cases/49,765assertions and native26/3,328passed.
Independent copies of dependencies; native safe-heavy-run profile16/18GiB/jobs4.
This host's SDL is configured for headless checks as in its previous build; desktop visuals remain unverified.
No Windows CI, package or publication started; previous verified1.21 remains the actual released package.
Current status and exact results: INTEGRATION-STATUS.md and docs/research/minotaur-2.3-integration.md.

# Persistent Minotaur 1.21 Release — 2026-11-07

The already tested ZIP was promoted unchanged to [GitHub Releases](https://github.com/Plane-PPP/openyamm/releases/tag/minotaur-1.21-c9949bbc7301-28-1).
Full ZIP SHA-256 was rechecked on the publication runner; all four uploaded assets were digest-verified before publication.
Publication run42335135110 succeeded. Executable source remains c9949bbc; supported base remains1.20-c80ebaa9634d-25-1.
No rebuild, balance/save change or Medusa release modification. The Releases ZIP has no Actions retention expiry.
[Direct download](https://github.com/Plane-PPP/openyamm/releases/download/minotaur-1.21-c9949bbc7301-28-1/Minotaur-Update-minotaur-1.21-c9949bbc7301-28-1.zip) and [verification/install guide](docs/research/windows-1.21-build.md).

# Verified Windows 1.21 ZIP — 2026-11-06

Source c9949bbc7301240adda39e1503ff2985729d470b; official c24a0aaa6bb6f7956c84beed1bd44c88e62453c4.
Run42215979271 succeeded; package minotaur-1.21-c9949bbc7301-28-1.
Exact update base: minotaur-1.20-c80ebaa9634d-25-1. Actual next baseline captured only after successful CI.
Windows/Linux gameplay258cases/49,851assertions, native7/163, AI147/2204 and indoor18/1097 passed.
Updater15cases:145assertions on Windows,146on Linux. Actual Windows installer17/17; package and monitor checks passed.
ZIP1,932,865,419bytes (1.80GiB),53changed/113reused packs (3.69GiB reused).
Windows4vCPU/15.995GiB/jobs4: job45m48s, peakwhole-runner8.244GiB; program15m56.8s, testsbuild14m04.9s.
[ZIP, checksum, actual verification scope and install/rollback](docs/research/windows-1.21-build.md).
[Semantic merge/save compatibility/Medusa isolation](docs/research/openyamm-1.21-integration.md).
Private campaign, GPU/aspect ratios and Android visuals need manual checks; no full-suite claim.

## Earlier integration checkpoints

# OpenYAMM1.21 integration — checks underway (2026-11-06)

Pre-merge HEAD0c172ed04667abbb504df54dd37a8f9056cdd206; official target
c24a0aaa6bb6f7956c84beed1bd44c88e62453c4. Baseline minotaur-1.20-c80ebaa9634d-25-1.
Save155/official154; frozen previous writer143 fixture. Native stack geometry/balance retained.
New creation sheet exposes innate LS; offline patch backs up saves/settings and retains old executable/packs.
[Integration matrix, save scope and installation](docs/research/openyamm-1.21-integration.md).
Linux unit258/258 (49,851assertions),runtime7/7 (163assertions) passed; save fixtures132/140/143 roundtrip.
Protected mainbuild565.679s,4.682GiBpeak,3.761CPUcores on average,swap0,memoryPSI0,OOM0.
Windows artifact and exact source SHA will be recorded after actual successful CI; manual playthrough pending.

# Current1.20 integration

Official v1.20:1add1d374848648887c08707199921335b4ba440. Native definition-sized stacks, safe old-layout repair.
Local compilation/tests exclusively safe-heavy-run jobs4 at16/18GiB +1GiB swap; no OOM/limit change.
Linux and Windows189 unit cases/48,755 assertions;7 native cases/159 assertions passed.
Successful Windows run41192833570,source c80ebaa9634d23faa9f389d662fcd03daa482326.
[Windows ZIP254.81MiB, installation and resource metrics](docs/research/windows-1.20-build.md).
[Audit, save compatibility and visual limits](docs/research/openyamm-1.20-stack-geometry.md).

# UI & Inventory Hotfix on1.18 — Windows ZIP packaged

Update base: minotaur-1.18-c0ccf0a877bc-23-1. Names/stack compatibility, bounded icons, bottle stacks,
transactional brewing, compact stat tooltips and HP alignment implemented. No new upstream merge/save fields.
169 selected unit cases /39,730 assertions and4 native cases /123 assertions passed through safe-heavy-run.
Windows CI40912044729 passed the same selection; package minotaur-1.18-fc2c74c256c9-24-1.
[ZIP, checksums, resource report and installation](docs/research/windows-ui-inventory-hotfix-build.md).
Manual campaign-save/visual testing remains pending.
[Investigation and checklist](docs/research/ui-inventory-hotfix.md).

# OpenYAMM1.18 / Minotaur — Windows ZIP packaged (2026-10-29)

Official base4ab07ed519a66feab24599d69bc0ae19971250e2; update baseline remains
minotaur-1.14-c991da37a2de-20-1. Merge, reagent stacks and numeric inspection supplements implemented.
156 selected Linux cases /36,020 assertions plus3 native Lethal Strike cases /58 assertions passed.
Native game, unit and runtime targets compile under safe-heavy-run/jobs4, no swap/PSI/OOM events.
Windows workflow retains adaptive runner parallelism, adds the new tests and emits minotaur-1.18 versions.
[Successful Windows run40863165794](https://github.com/Plane-PPP/openyamm/actions/runs/40863165794), source
c0ccf0a877bc74fca0aa84a1594ed099d318cbdd. Windows:156 cases /36,020 assertions plus3 native cases /58 assertions.
[Minotaur-Update-minotaur-1.18-c0ccf0a877bc-23-1.zip](https://github.com/Plane-PPP/openyamm/actions/runs/40863165794/artifacts/12894798568)
is143,681,237 bytes (137.03MiB); SHA-256211612350913e54b36d93a016cf6ba0fb57c82afdba138077390ab475b4ac667.
9 changed packs,123 reused (5.27GiB). Windows runner4vCPU/15.99GiB, jobs4; observed RAM peak7.855GiB,
minimum available8.140GiB. Program18m39s, unit/runtime compilation16m36s, Windows job47m59s.
All monitored phases completed with exit0; installer/package/monitor checks passed. No manual retest claimed.
[Full build report and installation](docs/research/windows-1.18-build.md).
[Implementation, compatibility and installation](docs/minotaur-1.18.md).

## Windows gameplay fixes ZIP — 2026-10-27

Implemented / Automatically tested on Windows / Packaged; manual gameplay pending.
Source `c991da37a2de3b6c74a5ed838e38537fb6a5cc2b`.
[Successful Actions run](https://github.com/Plane-PPP/openyamm/actions/runs/40541424092).
[Download ZIP](https://github.com/Plane-PPP/openyamm/actions/runs/40541424092/artifacts/12753968279):
`Minotaur-Update-minotaur-1.14-c991da37a2de-20-1.zip` (22,234,588 bytes).
Base `minotaur-1.14-0b4fc6589a50-19-1`; target `minotaur-1.14-c991da37a2de-20-1`.
SHA256 `de2984f9ea537bdb719bd9524dd2aeaa624db58fad172be70960ca294110f14b`.
No changed resource packs; 132 packs / 5,777,255,868 bytes reused.

Alchemy equipment bonuses, Levitate lava/water protection and Mind Resistance duration included.
No Minotaur balance or save schema changes. 81 selected Windows cases / 32,164 assertions passed;
installer, package-validation and native resource-monitoring checks passed.
Actual GitHub Windows runner: 4 vCPU / ~16 GiB, jobs=4. Peak whole-runner RAM 7.404 GiB,
minimum available 8.591 GiB; compilation CPU means 91.44% / 98.75%, peak 100%.
Game compilation 19m40s; unit compilation 15m47s; Windows job total 50m34s.
All monitored commands exited 0; no guard stop/retry. No local Ubuntu compilation or jobs=8 experiment.
[Full measurements and test instructions](docs/research/windows-gameplay-fixes-build.md).
Back up saves; extract the ZIP and run Apply-MinotaurUpdate.cmd for the existing 1.14 mod install.

## 2026-10-27 — earlier local validation, no Windows package at that stage

Implemented / Automatically tested locally; not packaged: Alchemy equipment bonuses, Levitate environmental protection and Mind Resistance duration.
The restored Linux unit build passed under safe-heavy-run, jobs=4: 260.385 s, peak 4.09 GiB, no swap,
pressure or limit events. 81 selected cases / 32,164 assertions passed. Toolchain is now persistent under
`/home/plane/.local/share/openyamm-toolchain`; no system packages installed and no build data removed.
[Investigation and validation](docs/research/2026-10-27-gameplay-fixes.md).
The last released Windows ZIP and packaging baseline are unchanged. These fixes are not yet manually tested.

# OpenYAMM 1.14 / Minotaur v0.4 + Luck — Windows ZIP packaged

New official1.14 appeared during1.13 validation; exact1.14 now supersedes that unpublished
intermediate port. The update still targets installed `minotaur-1.10-b7e80f0583df-14-1`.
Installer root detection fixed; Minotaur balance retained. New save OYMINO1/v132 maps to
schema131; production mod95 still explicitly maps to94. [Compatibility](docs/research/openyamm-1.14-compatibility.md).
Windows build/tests and ZIP publication succeeded; manual gameplay pending. Earlier1.13 entries below are history.

## Windows 1.14 — Packaged / manual retest pending

[Successful run40325494796](https://github.com/Plane-PPP/openyamm/actions/runs/40325494796), source `0b4fc6589a5003142c2a0a1d3dd82da6d5542d43`.
[Download ZIP patch](https://github.com/Plane-PPP/openyamm/actions/runs/40325494796/artifacts/12654334120): **910,392,473 bytes (910.4 MB)**.
Base `minotaur-1.10-b7e80f0583df-14-1` → `minotaur-1.14-0b4fc6589a50-19-1`.
Changed23 resource packs (888,146,682 bytes); reused109 packs (4,889,109,186 bytes).
The delta includes updated shared icons/models/world items, core/maps and the new ruleset pack.
84.17% less download than the previous5,751,530,172-byte full1.10 archive; no new full1.14 archive was built.
SHA256: `8bc8d0182468ee147f4d50090653156b3e99e0f4b100cc62c4c0ee42c70c4407`.

Automatically tested on Windows:29 selected gameplay cases /30,791 assertions;17 updater tests,
including10 actual PowerShell5.1 filesystem scenarios; full/thin validator regressions.
Native x64 game/launcher, shaders, all resource hashes and embedded teacher/Stats resources verified.
This is selected coverage; MM9 data is outside this package and its Bloodaxe quest is excluded.
The user's actual save and manual gameplay/installation of this1.14 patch remain untested.
Back up saves, run the **new patch folder's** Apply-MinotaurUpdate.cmd and save into a new slot.
Installer supports both nested extraction and scripts placed directly in the game root.
The next build defaults to this newly confirmed baseline; old baselines remain available.

# OpenYAMM 1.13 / Minotaur v0.4 + Luck — integration, Windows checks pending

Port to latest official v1.13; previous balance retained. ZIP update base:
`minotaur-1.10-b7e80f0583df-14-1` (user confirmed installation on 2026-10-26).
Installer now detects extraction directly into the game root as well as a child folder.
Lethal Strike moves to skill ID48 to preserve new upstream IDs; named saved skills are retained.
New save header OYMINO1/v130 maps to schema129; old mod95 remains explicitly schema94.
[Compatibility review](docs/research/openyamm-1.13-compatibility.md). Windows packaging and manual gameplay pending.

# Minotaur incremental Windows updates — first patch packaged

Release workflow now defaults to incremental ZIPs. Initial base is the existing1.10
package source13d2cf3, run39941527807 (131 content packs). No gameplay code or balance changed.
The small app bundle is always delivered; only changed logical resource packs accompany it.
Full installation remains available through package_mode=full/both.
[Player installation](packaging/minotaur/README-RU.txt), [maintainer guide](packaging/minotaur/README.md).
15 tests passed on Windows, including8 real Windows PowerShell5.1 installation scenarios.
A new package must not be called successful or manually played before actual results.
The previous full packages below remain historical installation bases.

# Minotaur v0.4 + Luck на OpenYAMM1.10 — Windows packaged

Official latest v1.10:3f06332001c7a841cc2c2d161f192a1252b25713.
Previous confirmed Windows source:a1b8debf0198779d1ea418555c50bb50c21e8028, run39898467800.
Full rebuild requested; previous fixes and balance retained, including Luck bonus.
Save reader supports production mod1.5/v89 and1.7/v94; writes OYMINO1/v95.
[Compatibility and installation](docs/research/openyamm-1.10-compatibility.md).
Use a separate folder, copy only saves, save into a new slot; do not copy old assets/settings.
Automatically tested:27 focused/30639,3 runtime/58,227 selected/7540 passed (groups overlap).
Final changed test was compiled/relinked incrementally after the host dependency cache loss;
no fresh full Linux executable rebuild is claimed. Windows build succeeded; manual verification pending.
LS-003 Planned, Identify Monster/bestiary Deferred. No merge into main.

## Historical builds

# Minotaur v0.4 + Luck на OpenYAMM1.7 — Windows packaged

Официальный v1.7:069df4a3f63c2dcaeed7b70694529154e7ccc205.
Предыдущая подтверждённая сборка на1.5:bad9c2798b3320f16a108661c588d536b98770da, run39297183309.
LS-001/LS-002 встроены; LS-003 Planned, Identify Monster/bestiary Deferred.
Изменение баланса по запросу2026-10-22: `B=0.5*floor(max(0,currentLuck)/10)`
добавляется к P0 всех рангов до KL и предела30%. Удача90: +4.5 п.п.
Axe и Damage Resistance не изменены.

Сохранения OYMINO1/v89 (мод1.5) читаются как upstream88+combatLevel;
новая запись OYMINO1/v94 включает upstream93. [Подробности](docs/research/openyamm-1.7-compatibility.md).
Распаковать отдельно, сохранить резервную копию прежней установки, перенести только saves.
Запустить OpenYAMM.exe, загрузить копию и сохранить в новый слот. Не переносить старые
assets/settings/hotfix. Новые saves не предназначены для старого executable.
Автообновление на официальный OpenYAMM по умолчанию отключено, чтобы не заменить мод.
Automatically tested:26 focused/30530 assertions,3 runtime/58,223 selected/7506.
Выборка неполная; sparse MM6/MM9/model cases и старый positional recovery-enchant
test исключены (его поле enchant сдвинул upstream hardened, игровой баланс не меняли).
Package verifier и model-profile packaging passed; stale-bake checker0 на sparse assets.
Windows packaged successfully; manual verification pending. See published result below.

---

## Историческая сборка1.5

### Minotaur Rebalance v0.4 на OpenYAMM1.5 — историческая сборка

Upstream tag1.5:1414884155362e613977a3444a3c7f81ed4ee047 (release2026-10-17).
Предыдущий Windows executable:385a1e447aadb17cdf3b0db36691a92889f23786,
[run38784738765](https://github.com/Plane-PPP/openyamm/actions/runs/38784738765).
Последующий hotfix1 (79b01d3/c259af9/4fcdbb0) уже встроен в engine resources.
Баланс Lethal Strike v0.4/Axe/DR не меняется. LS-003 не реализован, тексты ожидаются.

Implemented / Automatically tested: Linux executable и оба test targets собраны;
25 focused/30294 assertions;3 runtime/58;205 selected/7329 passed (пересекаются).
[Save compatibility review](docs/research/openyamm-1.5-compatibility.md): старый mod85
загружается и пересохраняется; upstream85/88 различаются; новый header OYMINO1/version89.
Конкретный save пользователя и новая Windows-сборка ещё не Manually tested.

Первая Windows-попытка: [run39287322676](https://github.com/Plane-PPP/openyamm/actions/runs/39287322676),
source SHAcbaea4b. Компиляция и упаковка прошли; Verify упал из-за старого требования
mmmerge.zip. Тег1.5 содержит только миры MM6/MM7/MM8. Upload не выполнялся.
Проверка исправлена: точный состав1.5, x64 PE, побайтовая сверка трёх hotfix-ресурсов
в staged engine.zip с checkout. Python regression подтверждает отсутствие требования
mmmerge и отказ при отсутствии MM8. Повторный Windows packaging: [run39297183309](https://github.com/Plane-PPP/openyamm/actions/runs/39297183309),
source SHA`bad9c2798b3320f16a108661c588d536b98770da`; **completed/success**.
Job Windows x64 release:2026-10-19T17:47:56Z →18:21:03Z,33m7s.
[OpenYAMM-windows-Release.zip](https://github.com/Plane-PPP/openyamm/actions/runs/39297183309/artifacts/12211627532),
artifact ID12211627532,4 764 095 432 байта. Compile/Verify/Upload успешно завершены.
Проверка staged engine.zip подтвердила побайтовое совпадение Stats/NPC hotfix-ресурсов
с checkout; PE x64 и обязательные пакеты/шейдеры/документы проверены.
Новый полный пакет готов к ручному тестированию, но не считается Manually tested.
[Метаданные run и проверок](docs/research/windows-v0.4-openyamm-1.5-build.json),
подтверждены2026-10-20. Независимая полная загрузка ZIP не заявляется.
Техническая правка workflow: весь tools/ для новых1.5 texture cooker sources,
cook-on-build OFF для committed cooked assets. CI job/публикация прежние.
Локальная sparse проверка stale lighting:0; полной проверки всех lighting assets не заявляется.

Установка: новая отдельная папка, резервная копия старых saves; переносить только копии saves,
после загрузки сохранить в новый слот. Не копировать старые assets/assets.zip/engine.zip/settings:
старый overlay скроет ресурсы1.5. Старые executable не читают новый mod-format.

## История предыдущих пакетов и hotfix (до переноса1.5)

# Lethal Strike v0.4 — Windows test build

> **LS-002 исправлен ресурсным hotfix:** четыре строки HP/SP/AC/DR помещены внутри
> прежней рамки, Condition/Quick Spell возвращены на исходные позиции, Earth/Mind/Body
> имеют разные Y. Автоматическая геометрия проверена; пользователь подтвердил исправленную вёрстку.

> **LS-001 исправлен в ресурсном hotfix:** темы загружаются; Expert у Silk Nightwalker
> (Expert Perception), Master у Robert Morningstar (Master Mace), GM у Garic Senjac (GM Axe).
> Исходная сборка без патча сохраняет дефект. Ручная проверка патча ещё не выполнена.

ТЗ пользователя 2026-10-15 разрешает реализацию, commit/push и запуск существующего
`Minotaur Windows build`. Merge main и GitHub Release не выполняются. Старые разрешения/планы
ниже относятся к build #3; они не являются статусом новой сборки.

Implementation commit: `a9b27e758fd136b0132732421f2997d6679296d1`.
Предыдущая подтверждённая сборка: `142a54e01da50d9faf258e38919e88dba9e8de29`,
[run #3](https://github.com/Plane-PPP/openyamm/actions/runs/38148278640).
Новая Windows-сборка **успешна**:
[Actions run38784738765](https://github.com/Plane-PPP/openyamm/actions/runs/38784738765),
workflow_dispatch; job `Windows x64 release` завершилась2026-10-15 в18:50:12UTC (30m5s).
Packaged source SHA: `385a1e447aadb17cdf3b0db36691a92889f23786`.
Артефакт: [OpenYAMM-windows-Release.zip](https://github.com/Plane-PPP/openyamm/actions/runs/38784738765/artifacts/11999735772),
ID11999735772, размер3 564 147 209 байт. Compile, Verify Windows package и Upload прошли.

Последующие383a137/daa86f9 меняют только тесты и отчёты; игровой код/ресурсы совпадают
с packaged SHA385a1e4. Финальная запись в документации также не требует пересборки.
Новая сборка **готова к ручному тестированию**, но не считается Manually tested.
Дополнительная read-only проверка опубликованного ZIP подтвердила BUILD-REVISION.txt
(текущий и предыдущий SHA), обязательные файлы, x64 PE-заголовок executable, документацию
и отключённые по умолчанию trace-настройки. Полное содержимое executable и вложенных
архивов этой проверкой не проверялось; результат —
[windows-v0.4-build.json](docs/research/windows-v0.4-build.json).

## Ресурсный hotfix 1 — LS-001 / LS-002

Для пакета SHA385a1e4 подготовлен [Minotaur-v0.4-hotfix-1.zip](docs/patches/Minotaur-v0.4-hotfix-1.zip)
(58 679 байт); [инструкция](docs/patches/README.md). Новый executable не нужен:
штатный AssetFileSystem монтирует assets/assets.zip перед engine.zip. В исходном пакете
assets/assets.zip отсутствует; после распаковки он добавляется, engine.zip сохраняется.

Изменены только npc.txt, npc_topic.txt, character.yml. LS-001: шестиколоночные темы,
Expert у Expert Perception Silk Nightwalker (Alvar, goto3/event31), Master у Master Mace
Robert Morningstar (Garrote Gorge, goto5/event13), GM у GM Axe Garic Senjac (goto35/event225).
LS-002: четыре resource rows внутри исходной рамки без сдвига соседних блоков,
Condition/Quick Spell на исходных позициях, Earth/Mind/Body с разными координатами.

Hotfix Automatically tested:22 tests/30155 assertions, включая Axe/DR regression;
реальные загруженные темы, действия диалога и повышение через них, GM cap,
геометрия строк/рамок и lookup overlay по canonical/legacy UI paths.
Архив воспроизводим; вложенный overlay и hashes сверены с тремя исходными ресурсами.
Windows hotfix **частично Manually tested**: пользователь подтвердил Stats и появление тем. Полная пересборка/новый Actions run не запускались;
source SHA executable остаётся385a1e4, hotfix отмечен MINOTAUR-HOTFIX-1.json.
Старые результаты сборки и тестов ниже относятся к базовой v0.4.

## Реализовано

- Полноценный Lethal Strike ID40, численный рост, Normal1 для всех Minotaur/Lord, старые saves,
  M/GM caps и три дополнительных teacher topics без изменения Axe-услуг.
- v0.4: N0.60S; E0.90S+0.56V; M1.10S+0.64V; GM1.30S+0.72V, базовые S/V, без Identify Monster.
- KL от актуальных уровней, cap30%, GIANT строго ниже60%HP с полным шансом; один melee trial.
- Явная terminal death без фиктивного урона, заметное High-priority сообщение4секунды.
- Динамический RMB P0 и Damage Resistance под Armor Class с общей действующей формулой.
- Независимый lethal_strike_trace и тестовые команды skill/player level/player class/actor health/lethal chance.
- Optional minotaur_russian_text для новых русских mod-текстов, English по умолчанию.
- Save v85 хранит cached outdoor combat Level; чтение v84 и ранее сохранено. Синтетический
  v84 fixture создан старым production-сериализатором и не содержит пользовательских данных.

## Автоматические проверки

Linux Release, C++20, `OPENYAMM_USE_VULKAN=OFF`.
Собраны `openyamm`, `openyamm_unit_tests`, `openyamm_runtime_tests`.
В локальном неполном dependency checkout отсутствовали3 стандартных GLSL binaries bgfx;
они загружены из закреплённой версии a73c12db8f502022d292cc6fb8872482997b0664 в build/_deps,
без изменения проекта/CI. Неизменённый character_inspect.yml восстановлен из Git для проверки layout.

- Focused: **21 test /30044 assertions, passed** — новые формулы/пороги/классификация,
  выдача/рост/найм/миграция и настоящий v84 reader, обучение/продвижение, динамический P0,
  layout Stats, одна проверка за melee и инвариантность trace, исключения shooting/spells/objects;
  все12 предыдущих Axe/Minotaur-тестов включены.
- Runtime: **3 tests /58 assertions, passed** — реальное создание Minotaur через NewGameScreen
  сверх выбранных skills; реальные indoor/outdoor terminal paths: HP0, dying, XP, death feedback,
  outdoor MonsterKilled queue;100%-й Wolf's Eye drop создаёт один реальный world item в обоих
  adapters, повторная смерть отвергается без повторных XP/events/drops.
- Extended: **187 tests /7048 assertions, passed** — attack/recovery/equip/Armsmaster/settings/
  save/mastery/skill/bolster. Прогоны пересекаются; числа не суммируются как независимое покрытие.
- CSV/compiled registry: повторная генерация дала одинаковые SHA256 всех11 аналитических/генерируемых
  файлов; утверждённые658 категорий и5760 вероятностных сценариев. Относительные ссылки проверены.
- `git diff --check` успешен с `core.whitespace=cr-at-eol` для родных CRLF TXT. Старые class caps
  побайтно совпали; добавлена только строка LethalStrike.

Команды (при необходимости локальный cmake находится в /tmp/openyamm-cmake/usr/bin,
с LD_LIBRARY_PATH=/tmp/openyamm-cmake/usr/lib/x86_64-linux-gnu; это особенность среды):

```sh
cmake --build build --target openyamm_unit_tests openyamm_runtime_tests openyamm --parallel 4
./build/tests/openyamm_unit_tests --test-case='*Lethal Strike*,*Axe Master*,*Axe GM*,*Axe trace*,*Axe traced*,*minotaur*'
./build/tests/openyamm_runtime_tests --test-case='*Lethal Strike*'
./build/tests/openyamm_unit_tests --test-case='*attack*,*recovery*,*equip*,*Armsmaster*,*settings*,*save*,*mastery*,*skill*,*bolster*' --test-case-exclude='*font*,*goblinwatch*,*merged continent weather*,*android settings*,*development and release settings*,*MM6 promotion sidecars*,*Every source MM9 RUDE skill-training*,*outdoor facet overlays reconstruct old saves*,*mm6 Shrine of the Gods*'
python3 tools/generate_lethal_strike_research.py
python3 docs/research/final-review.py
git diff --check
```

Первый расширенный прогон имел5 failures от отсутствующих sparse assets: MM6 promotion sidecars,
MM9 trainer table, MM6 common scripts (2 cases), character inspect layout. Layout восстановлен;
остальные4 вне текущей задачи исключены точными именами. Предшествующее расхождение
combat_target_panel development/release и недоступные fonts/maps/Android tests также исключены.
**Полный suite не заявляется успешным.** Соответствующий CI не изменялся.

Дополнительные проверки ненулевого loot и разрешённой пары Mace main / Axe off-hand выполнены
отдельными тестовыми этапами после dispatch;
production source Windows run385a1e4 остался тем же. Новых изменений игрового кода не было.

## Ручная проверка и ограничения

Новый билд **не Manually tested**. Проверить куклу/оружие, реальный звук/анимацию/добычу и квест,
читабельность сообщения4секунды и русских glyphs, RMB P0, Stats при разных разрешениях,
всех учителей с сюжетными ограничениями, реальные старые saves и частоту способности.
Автотест world death использует синтетические actors и детерминированный item loot fixture без graphics/audio;
он не является ручным прослушиванием звука или проверкой всех конкретных квестов/loot tables.
Формат v85 старым executable не читается: работать с копиями тестовых сохранений.
Для старого outdoor save, не хранившего боевой Level, миграция использует текущие mounted bolster rules.
MM9 actor canReceiveDamage=false остаётся защищённым. Unknown templates — NORMAL с trace warning.

[Подробные команды и сценарии проверки](docs/MINOTAUR_REBALANCE.md#lethal-strike-v04--implemented),
[действующий контракт](docs/design/death-strike.md), [ROADMAP](docs/ROADMAP.md).
Identify Monster (включая caps/UI), knowledge, spell bonuses и бестиарий — Deferred.
Старые расчёты v0.2 сохранены как исторические, не описание реализованного баланса.

---

## Исторические записи build #3

# Minotaur Rebalance — следующая Windows-сборка

> Исторические секции ниже описывают подготовку build #3. Актуальная запись после выпуска:
> [Actions run #3](https://github.com/Plane-PPP/openyamm/actions/runs/38148278640),
> workflow_dispatch 2026-10-11, Windows x64 release success,
> SHA `142a54e01da50d9faf258e38919e88dba9e8de29`, артефакт `OpenYAMM-windows-Release.zip`.
> Метаданные run/артефакта подтверждены API 2026-10-14. Пользователь сообщил результаты
> ручных тестов Windows11: [CHANGELOG](CHANGELOG.md#minotaur-windows-build-3--ручные-испытания).
> Фраза «ещё не выполнено» ниже относится к моменту подготовки. Историческое разрешение
> packaging/push не разрешало новый запуск на этапе исследования; приведённое там ограничение
> «только документация» относилось к исследованию. Новый запуск v0.4 отдельно разрешён текущим ТЗ.
> От предыдущего подтверждённого `4c3d726...` входят commits `6869538...` и `142a54e...`.
> Сам установленный ZIP и BUILD-REVISION.txt пользователя отдельно не сверялись.

Windows packaging в ветке `feature/minotaur-rebalance` разрешён пользователем. GitHub Release не создаётся.
HEAD до текущих изменений: `4c3d7267346b03dafb76a53ecf99e5c1863101de`.
Commit реализации и тестов: `6869538e3eb22954ba4f224ad0f44890e703dba1`.
Точный SHA packaged revision дописывается workflow ниже и в BUILD-REVISION.txt из GITHUB_SHA.
Предыдущая подтверждённая Actions-сборка: `4c3d7267346b03dafb76a53ecf99e5c1863101de`,
run https://github.com/Plane-PPP/openyamm/actions/runs/38039764246; успешна, ZIP artifact присутствует.
Относительно неё добавлены обе диагностики, новые Master/GM Axe, игровые тексты, тесты
и документация; пассивное сопротивление уже было в предыдущей сборке и сохраняется.

## Состав следующего пакета

- Пассивная физическая защита Minotaur / MinotaurLord без изменения формулы.
- Существующий `minotaur_damage_trace`.
- Master Axe off-hand; GM одноручный Recovery; GM двуручный ×2 физического урона.
- Новый `axe_damage_trace`, актуальные тексты и документация.

## Проверки до запуска Actions

- Локальная сборка `openyamm_unit_tests` успешна (C++20, Linux).
- Целевой прогон Axe + Minotaur: **12 тестов / 10633 проверки, все успешны**.
  Он включает 7 существующих Minotaur-тестов и 5 новых Axe-тестов.
- Расширенный профильный прогон: **95 тестов / 5532 проверки, все успешны**.
  Прогоны пересекаются; их числа не следует складывать как независимое покрытие.
- Прямой headless-тест общего GameplayActionController: фиксированные seed 0–15,
  одноручный/двуручный/смешанный набор, с Haste и без него, оба состояния диагностики.
  Сравниваются урон, Recovery и бинарное сохранение состояния партии;
  проверяются реальные промежуточные значения в axe_attack.
- Синтаксическая проверка GameApplication.cpp успешна; GameplayActionController.cpp
  также собран и связан в unit target с реальным общим контроллером и заглушками представления.
- YAML существующего workflow и синтаксис его shell-скриптов проверены, packaging не вызывался.
- `git -c core.whitespace=cr-at-eol diff --check` успешен; родной CRLF skill_des.txt сохранён.
- Предыдущий этап Minotaur-диагностики отдельно: 7 тестов / 1146 проверок.
- Ручное тестирование, Windows-компиляция и Windows packaging **не выполнены**.

Команды целевого и расширенного прогонов (выполнять последовательно):

```sh
cmake --build build --target openyamm_unit_tests --parallel 4
./build/tests/openyamm_unit_tests --test-case='*Axe Master*,*Axe GM*,*Axe trace*,*Axe traced*,*minotaur*'
./build/tests/openyamm_unit_tests --test-case='*attack*,*recovery*,*equip*,*Armsmaster*,*settings*' --test-case-exclude='*font*,*goblinwatch*,*merged continent weather*,*android settings*,*development and release settings*'
```

В текущем окружении CMake запускался из `/tmp/openyamm-cmake/usr/bin/cmake` с его
`LD_LIBRARY_PATH`; это локальное расположение инструмента, не требование проекта.

Ограничения расширенного прогона: sparse checkout не содержит карт/шрифтов/Android-профиля,
нужных исключённым тестам. До исключения также воспроизведён уже существовавший сбой
`development and release settings expose the same options`:
`[gameplay] combat_target_panel` есть только в release-профиле. Разница подтверждена
и в исходном HEAD, поэтому не исправлена посторонним изменением. Полный suite не заявляется успешным.

Для ручного прогона: проверить куклу и сохранение обеих рук, Master/GM учителей,
GM10/20/30 с Speed/Haste/Armsmaster, двуручные попадания по сопротивляющимся целям,
магические зачарования, обе диагностики и реальные HP. Sword слева у обычного минотавра
недоступен из-за существующего Expert-потолка. Подготовка персонажей и команды логов —
в docs/MINOTAUR_REBALANCE.md.

## Выпуск

Использовать `.github/workflows/minotaur-windows.yml`, job Windows x64 release,
существующий target `openyamm_windows_release_zip`.
После разрешённого commit/push запускается существующий workflow (push или workflow_dispatch).
Артефакт назван `openyamm-minotaur-${github.sha}-windows-x64`; тесты в этом workflow отключены,
поэтому локальные автоматические проверки не заменяются packaging.
Перед выпуском зафиксировать новый SHA и проверить diff относительно SHA предыдущего реального пакета.

## Готовность

Изменения подготовлены для следующего **тестового** Windows packaging существующим workflow:
документация добавлена в sparse checkout и пакет, наличие файлов проверяется в ZIP.
`BUILD-REVISION.txt` генерируется workflow из фактического `GITHUB_SHA`.
При ручном workflow_dispatch указать `previous_build_sha` предыдущего подтверждённого пакета:
тогда файл также содержит его SHA и `git diff --name-status` между сборками.
Без этого параметра сравнение явно помечается как ожидающее, а предыдущий SHA не выдумывается.
Windows-компилятор, полный ZIP и ручная игра ещё должны подтвердить результат.
Commit, push и запуск packaging разрешены пользователем для этого этапа. GitHub Release не разрешён и не создаётся.

## Файлы изменений относительно предыдущей сборки

Список включает изменения предыдущего этапа Minotaur-диагностики, вошедшие в commit реализации.

- `.github/workflows/minotaur-windows.yml`
- `.gitignore`
- `AGENTS.md`
- `README.md`
- `assets_dev/engine/data_tables/english/skill_des.txt`
- `cmake/CreateOpenYammReleasePackage.cmake`
- `game/app/GameApplication.cpp`
- `game/app/GameSettings.cpp`
- `game/app/GameSettings.h`
- `game/debug/GameplayDebugTrace.cpp`
- `game/debug/GameplayDebugTrace.h`
- `game/gameplay/GameMechanics.cpp`
- `game/gameplay/GameMechanics.h`
- `game/gameplay/GameplayActionController.cpp`
- `game/gameplay/GameplayCombatController.cpp`
- `settings.ini`
- `settings_release.ini`
- `tests/CMakeLists.txt`
- `tests/GameplayRuleRegressionTests.cpp`
- `tests/MenuSettingsTests.cpp`
- `BUILD-NOTES.md`
- `CHANGELOG.md`
- `docs/MINOTAUR_REBALANCE.md`
- `docs/ROADMAP.md`
- `tests/AxeActionTestStubs.cpp`
- `tests/AxeRebalanceTests.cpp`

## Установка поверх предыдущей версии

1. Закрыть игру; сделать резервную копию папки saves и settings.ini из установленной версии.
2. Распаковать новый ZIP во временную папку и перенести содержимое OpenYAMM в папку игры
   с заменой executable, библиотек, runtime и assets (включая engine.zip и world ZIP).
3. Сохранить прежние saves и пользовательский settings.ini: не заменять их пакетными настройками.
   Новые параметры диагностики при отсутствии в старом INI выключены по умолчанию.
4. Запустить игру и загрузить копию сохранения. Старый exe с новыми assets отдельно не использовать.

## Следующая сборка: тексты и навигация учителей

Пользователь составит тематические тексты по рангам. Добавить отдельные подсказки с именем
и местом следующего специалиста — [LS-003](docs/research/lethal-strike-teacher-dialogue-followup.md). Пока Planned, не Implemented.
Исправления hotfix1 уже в исходных ресурсах и войдут в engine.zip следующего полного пакета
из feature/minotaur-rebalance; отдельно ставить старый hotfix на новый пакет не потребуется.

## Windows 1.7 + Luck — Packaged / manual retest pending

[Run 39898467800](https://github.com/Plane-PPP/openyamm/actions/runs/39898467800) completed successfully: 2026-10-23T04:35:10Z.
Source `a1b8debf0198779d1ea418555c50bb50c21e8028`; previous confirmed1.5 `bad9c2798b3320f16a108661c588d536b98770da`.
[Download OpenYAMM-windows-x64-Release.zip](https://github.com/Plane-PPP/openyamm/actions/runs/39898467800/artifacts/12478309627), 5,750,960,934 bytes.
Windows compile/link, versioned package, x64 launcher/game PE, all indexed content hashes,
MM6/MM7/MM8 presence and exact embedded teacher/Stats resources passed; artifact uploaded.
No old hotfix overlay is required. User manual playthrough and actual save remain untested.

## Windows1.10 — Packaged / manual retest pending

[Run39941527807](https://github.com/Plane-PPP/openyamm/actions/runs/39941527807) completed successfully at 2026-10-23T11:18:35Z.
Source `13d2cf3bc1e1b0c005a15f4a253bc0dba875522b`; previous confirmed package was1.7/a1b8deb.
[Download OpenYAMM-windows-x64-Release.zip](https://github.com/Plane-PPP/openyamm/actions/runs/39941527807/artifacts/12498430051), 5,751,530,172 bytes.
Compile/link, launcher/game x64 PE, new model-emissive shader, indexed content hashes,
MM6/MM7/MM8 presence and exact embedded teacher/Stats resource comparison passed.
Artifact uploaded. Manual Windows gameplay and the user's actual save remain untested.
Use a separate install, copy only saves, keep originals and save in a new slot.

## Первый ZIP-патч — Packaged / manual retest pending

[Run40000571371](https://github.com/Plane-PPP/openyamm/actions/runs/40000571371) успешно завершён2026-10-23. Source `b7e80f0583df4e594718cb3de63f87c4a0793fc7`.
[Скачать первый патч](https://github.com/Plane-PPP/openyamm/actions/runs/40000571371/artifacts/12522948534): 20,316,780 байт (20.3МБ) вместо
5,751,530,172 байт полной1.10, сокращение загрузки99.65%.
База `minotaur-1.10` → `minotaur-1.10-b7e80f0583df-14-1`.
Переиспользован 131 пакет (5,766,643,023 байт на диске),
изменённых ресурсных пакетов0. Поставляется программа и установщик.
Windows: 15 тестов passed, включая 8 сценариев Windows PowerShell 5.1.
Отдельно прошли проверки validator full/thin.
Compile/PE/шейдеры/хеши/встроенные исправления учителей и Stats проверены.
API размер/SHA256 артефакта совпадают с отчётом сборщика. Полный ZIP независимо не скачивался.
Ручной запуск игры и установка на реальную пользовательскую папку ещё не проверены.
Новая база сохранена в репозитории; следующая сборка по умолчанию использует её.
