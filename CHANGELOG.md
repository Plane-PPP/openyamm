# OpenYAMM 3.20 integration (2026-12-14)

Integrated v3.20 over the v3.19 port. This adds MAW balance and spell updates, turn-based bow release and targeting
fixes, and MM7 transport and promotion fixes. The Roguelike pool retains its 94 maps. Minotaur writes
`OYMINO1/v231` and uses co-op protocol 33. A reagent merge now previews the receiving stack's location. Lethal Strike
has a regression test for displayed Luck while drunk.
[Integration record](docs/research/openyamm-3.20-integration.md)

# OpenYAMM 3.19 integration (2026-12-14)

Integrated v3.19 with Arcane Magic, class abilities and summons, Doomfall, Rise of Baa, restored MM6 spells
and new co-op fixes. Minotaur writes `OYMINO1/v231` (schema 230) and reads the 3.11 production format
`OYMINO1/v209` (schema 208). Lethal Strike moves to skill ID 53 because the four new skills use 49–52.
Its name in saves, mastery requirements and balance are preserved. Rise of Baa is available in Standard and MAW.
Medusa's Nighon start, portraits and roster recruitment, custom imports and Roguelike carry forward.
[Integration record](docs/research/openyamm-3.19-integration.md)

# OpenYAMM 3.11 integration (2026-12-08)

Integrated v3.11 with gamepad input, Lizardfolk, the MAW 37601b87 sync and the Arcomage update.
Minotaur writes `OYMINO1/v209` (schema 208) and reads the previous production format, `OYMINO1/v207`
(schema 206). Lizardfolk portraits use IDs 90–93, with a migration for official v3.11 saves. Medusa and Roguelike
keep the heroine's existing portrait ID. Medusa's Nighon start, roster recruitment and custom portrait imports carry forward.
[Integration record](docs/research/openyamm-3.11-integration.md)

# OpenYAMM 3.10 integration (2026-12-04)

Integrated the official v3.10 tag, including the 3.9 indoor ambient floor and Xeen voices, reworked MM6–MM8
creatures, Hesper's lightning, Xeen door fixes, and co-op guest arrival and followers. Minotaur retains
the `OYMINO1/v207` writer, Roguelike, and Medusa's script recruitment and portrait imports.
Co-op guests receive newly spawned outdoor actors with their Minotaur combat level. The lighting audit
now rehashes recently rewritten bake dependencies.
[Integration record](docs/research/openyamm-3.10-integration.md)

# OpenYAMM 3.8 integration (2026-12-02)

Integrated the official v3.8 tag (with 3.7): Xeen's sixth pin archive fixes, the remade Xeen monsters, Hesper's baked
decoration lamps, the town lag fix and the new Spanish languages. Minotaur keeps reagent geometry on pickup and the
`OYMINO1/v207` save writer; the co-op protocol is upstream's 25. On top: the portrait picker's worlds and Add
Portrait... take a row of their own, and the indoor bake series (continuous charts, chart denoising, `.lightdir`,
`[video] directional_lightmaps`, `direction_share_scale`). [Integration record](docs/research/openyamm-3.8-integration.md)

# OpenYAMM 3.6 integration (2026-11-30)

Integrated the official v3.6 tag, including Hesper in the Windows desktop package and the updated co-op quest pouch.
Minotaur retains reagent quantities, bag geometry and the `OYMINO1/v207` save writer. Fixed the New Sorpigal terrain
test's asset path on Windows. [Integration record](docs/research/openyamm-3.6-integration.md)

# OpenYAMM 3.5 integration (2026-11-27)

Integrated the official v3.5 tag with Minotaur, Medusa, custom portrait and doll imports, Roguelike, named mods, and
Map Studio. New Minotaur saves use `OYMINO1/v207` (upstream schema 206). The 3.4 writer's `OYMINO1/v203` still reads
as schema 202. Inventory search remains available across the rulesets, with the new loot pouch shortcuts.
[Integration record](docs/research/openyamm-3.5-integration.md).

# OpenYAMM 3.4 integration (2026-11-26)

Integrated OpenYAMM v3.4 and Medusa's `evt.JoinParty` roster recruitment. The Minotaur save writer is
`OYMINO1/v203` (upstream schema 202). It reads `OYMINO1/v202` as schema 201. Party pouches and New loot pouch follow
the OpenYAMM 3.4 settings in Roguelike as well as in the campaign rulesets.
[Integration record](docs/research/openyamm-3.4-integration.md).

# OpenYAMM 3.2 integration (2026-11-24)

Integrated the official v3.2 tag, including Xeen, named mods and Map Studio, with the Minotaur, Medusa,
portrait importer and Roguelike changes from 2.7. Save writer `OYMINO1/v202` uses upstream schema 201
and reads the former mod v194 as schema 193. Roguelike keeps its own talents and its bag-based camp inventory.
The Windows workflow and update installer accept Xeen content. See the [integration record](docs/research/openyamm-3.2-integration.md).

# Roguelike run v2: random dungeons of MM6-MM9, camp bottles that brew (2026-11-18)

Every stop of a run is now random (route `[1, 2, 3, 4]`): 94 indoor maps of MM6, MM7, MM8 and MM9 stand at the stages
their monsters' levels fit (docs/research/roguelike-dungeon-pool-mm6-mm9.md); the first stop is no longer always
Goblinwatch and the last has its own pool. The route is drawn when the run starts and kept in the save; a run saved by
2.4 keeps the route 2.4 drew for its seed. A guardian whose kind stood alone on its map (a boss of its own) has x2 hit
points instead of x4. Monsters already dead when the party arrives are no longer counted as the party's kills, and a
map with nothing hostile opens its way out instead of sealing the party in. Group sizes stay halved on the large maps
for testing. The camp's alchemy shop sold MM6's bottle row 1765, which no recipe takes (patch #51): it sells the
table's empty alchemy bottle (220) now, and a save's 1765 bottles become 220 on load. The Piercing Arrows card leaps
like 2.7's Chaining Arrows (OpenYAMM 2.7 took the piercing flight out). Details: docs/research/roguelike-rules-v2.md.

# OpenYAMM 2.7 integration (2026-11-18)

Merged official v2.7/71235186 onto patch #51 (51ec30f4), keeping Minotaur, Medusa, the custom portrait/doll import and
the Roguelike run. The save writer is OYMINO1/194 (upstream schema 193); mod 184 reads as 183 and the older mod rows as
before. Upstream's MAW solo talent migrations are deferred for mod saves and skipped for a Roguelike run. Reagent
stacks keep stacking in MAW's new pouches, and a stack dropped on a stack of its kind merges again (2.7's new bag-bounds
check had refused a 1x2 bottle stack dropped on the last row). A frozen save of the patch #51 writer joins the
fixtures; the Minotaur CI gains an `upstream27` group with the tests 2.5-2.7 added. Details and checks:
docs/research/openyamm-2.7-integration.md.

# Roguelike run v1 hotfix: the camp's Rest rests (2026-11-17)

The first Windows playtest of v1 (patch #50) found the camp's Rest taking its 2 food and doing nothing else: no rest
screen, and the unconscious stayed out (it only filled the hit and spell points of heroes above zero). It is now the
game's own Rest and Heal on the rest screen: the hourglass, then every hero not dead, petrified or eradicated wakes
healed and the unconscious come round, at the camp's price (the screen shows it) and without the monsters-near check.
It lasts until the next morning, 9:00, so that the camp's shops (MM6's magic shops close at 16:00) are open after it.
The next patch is built on #50 (packaging/minotaur/bases).

# Roguelike run v1: four cards, talents, the card screen, guardians' rewards (2026-11-17)

A level-up now offers four cards (run.yml `levels.offers`), shown on a card screen of their own (the approved
Obsidian mockup; the text choice remains for the debug console and headless scenarios). Cards have stable ids
(`skill:<Skill>`, `talent:<id>`) and talent ranks live in `Character::talentRanks`; a run saved by the first 2.4
version moves its perk levels (kept by run.yml index) to those ids once on load, its added numbers untouched. The
numeric perks (stats, HP, SP, AC, resistances, damage) gave way to fifteen passive talents adapted from MAW's solo
talents for a party of four: Sweeping Blows, Onslaught, Shield Wall, Multishot, Piercing Arrows, Pinning Shot,
Explosive Arrows, Attunement, Overload, Spell Surge, Binding Circle, Resolve, Bloodthirst, Unbroken, Cheat Death
(docs/research/roguelike-rules-v1.md). They act through the run's own rules over Standard's and one new shared hook
(`CombatRules::characterAttackExtras`); MAW and its solo run are unchanged. A level-up brings an unconscious hero
round and heals a quarter of the maximum; the camp's Rest costs 2 food (run.yml), which the start pays; the camp's
alchemy shop sells small stacks of MM6 herbs and bottles; each guardian leaves gold (1500/3000/5000, none after the
last) and an artifact (1-2) or a relic (3-4) once, queued while every pack is full. Scenario paths may be given from
the scenario's own folder (a frozen save among the fixtures). Russian texts: languages/ru/text/engine-roguelike.po
(machine translation, to review). Linux: 40 run unit cases and 17 scenarios pass; the screen is not yet seen.

# OpenYAMM 2.4 integration (2026-11-15)

Merged official v2.4/f052579 on the complete tested Roguelike v0/da1bb162 base, retaining Minotaur,
Medusa and custom portrait/paperdoll import. Save writer OYMINO1/184 maps to official183; production180 maps
explicitly to179, with a frozen old-writer regression fixture. The departure dialog closes before Camp takes over;
the run scenario now uses the real Goblinwatch event and dialog actions through Camp and the second dungeon.
New MAW solo secondary targets keep the existing one-Lethal-Strike-roll-per-action contract.
Added a second genuine old MAW save fixture and bound real settings in the two spell-service test fixtures
that upstream's new solo HUD now reads. CI adds native UI and MAW regression groups, checks their reference
inputs, and removes the MM9 case exclusion upstream 2.4 repaired.
The portrait-asset test checks real filename casing on every file system and POSIX0644 only on POSIX;
Windows NTFS no longer produces a false failure while the asset hash remains mandatory.
Linux game/unit/runtime builds and16 headless scenarios passed. Final Windows CI run43735792016/source
b54edf46 passed all11 test groups, full resource verification and18 installed-packs scenarios; full x64 ZIP available.
No new playtest design wishes are implemented. Manual gameplay remains pending. Verification and delivery status:
docs/research/openyamm-2.4-integration.md.

# Windows CI: upstream's layout, a preflight, a compiler cache and reusable runs (2026-11-14)

The workflow follows upstream's packages.yml: the content is packed once on Linux while the Windows program builds,
and a package job joins them (tools/assemble_minotaur_package.py) into the update ZIP or the new base and the full
installation, then plays the release scenarios. A Linux preflight checks the workflow against packs.yml and upstream
(tools/check_minotaur_workflow.py) and tests the tools in a minute or two; the Windows compile goes through ccache;
reuse_build_run and reuse_content_run take the program or the content of an earlier run. The test selections live
in tools/minotaur_ci_tests.sh, run alike in CI and locally, and every group and scenario runs to report every
failure at once. Rationale and the local checklist: docs/research/minotaur-ci-practice.md.

# Windows: the full OpenYAMM 2.3 desktop release as the new Minotaur base (2026-11-14)

The Windows workflow checked out and packed MM6-MM8 only, a limit kept from the 1.x packages; 2.3 ships MM9 and the
language packs as well. It now checks out the whole desktop release as upstream's packages.yml does (MM6-MM9 and
assets_dev/languages), packs the worlds packs.yml lists, and `package_mode=full` builds a new base: the full
installation and its baseline, without a patch to minotaur-1.21. The package verifier's --full requires every
package and language of the checkout and this fork's rulesets file for file with the Medusa heroine's portrait; the
update tools and Apply-MinotaurUpdate.ps1 accept MM9 and the languages' packs (a pack's language is part of its
identity; the 1.x baselines keep theirs). The full installation plays upstream's release scenarios, an MM9 map and
shop in a game begun in MM7, Medusa's start and the roguelike run on its own content. Also fixed: a dangling table
pointer in the Medusa test, and two case-sensitivity cases kept off NTFS.

# Roguelike rules v0 on the 2.3 base — Linux checks passed (2026-11-14)

Branch feature/roguelike-v0 from the skeleton d3670e16. A run.yml `rules` block turns the skeleton into a run of four
dungeons by tier: the clearing is counted by the hit points of the slain monsters of the map's first fill; past the
share (50%) the map's strongest kind comes to the entrance as a guardian (health x4) and its death opens the exit;
ten level-ups a run (+4 levels for every hero, one card of three each: a skill step, a numeric perk, explosive
arrows); a school card owes real spell books; a camp between dungeons restores hit and spell points and opens MM6
shops; a promotion follows the second guardian; leaving the fourth dungeon wins. The Medusa heroine (portrait 79)
joins the package with cards free of class caps; her artwork stays in Project Medusa and is installed by
packaging/medusa/install_content.py. Every number is a test value in run.yml. No save format change: the run lives in
the save's named variables and the heroes' event variables. 15 run unit cases, the 117-step headless scenario, the
selected 284 unit and 26 native regression cases passed. Not verified: play on screen, Windows, pace, the arrows'
burst, a purchase, the party's defeat. Details: docs/research/roguelike-rules-v0.md. Local commits only; no push or CI.

# Roguelike skeleton on the verified2.3 base — Linux checks passed (2026-11-13)

Separate integration branch from530d75a3; original roguelike branch unchanged. Existing8-dungeon rules/pool retained;
all8run unit cases/599assertions and the original48-step scenario passed. Adapted read-only run/status and the
assisted flag of debug run new to2.3 playthrough statistics. Save format remains OYMINO1/v180, schema179.
Selected combined unit277cases/50,364assertions and native26/3,328passed. Known inherited failed-load counter risk
and unverified visuals/audio/final-exit/defeat paths are documented in docs/research/minotaur-2.3-roguelike.md.
Local commits only; no push, CI or publication.

# OpenYAMM2.3 integration — in progress (2026-11-13)

Ported to official f4a6b803 with Project Medusa and the desktop portrait/paperdoll importer.
Retained C2 creation, Minotaur Lethal Strike/Axe/DR formulas and explicit old-save mappings.
New mod envelope180 maps to upstream179; frozen production155 maps to154.
Fixed the merge interaction that reported a Lethal Strike kill against an invulnerable indoor actor.
Linux game/unit/runtime built; focused unit269cases/49,765assertions and native26/3,328passed.
No Windows build, release or manual gameplay claim.
Roguelike skeleton and final verification remain separate final steps. See docs/research/minotaur-2.3-integration.md.

# Persistent 1.21 download (2026-11-07)

Published the unchanged verified Windows update in [GitHub Releases](https://github.com/Plane-PPP/openyamm/releases/tag/minotaur-1.21-c9949bbc7301-28-1),
with SHA256SUMS, update report and baseline. Full ZIP hash and uploaded asset digests verified in Actions.
No game rebuild or mechanics change. Medusa remains independent; Actions expiry no longer limits the download.

# OpenYAMM 1.21 — verified Windows update (2026-11-06)

Implemented / Linux and Windows automatic checks passed / ZIP packaged / manual campaign check pending.
Minotaur balance and native stack geometry retained. Save155 reads previous mod143 through explicit142 mapping.
Creation UI displays innate LS; new teacher directory discovers its existing teachers. Brewing uses bottle geometry
and consumes one from each stack, including singletons. ZIP backs up saves/settings and retains rollback data while
updating the root launcher. Official1.21 fixes and UI/AI improvements integrated without duplicating earlier hotfixes.
Source c9949bbc7301240adda39e1503ff2985729d470b, successful run42215979271.
[ZIP, installation and resource report](docs/research/windows-1.21-build.md).

## Integration checkpoints

# 1.21 launcher follow-up

Retain old mod executables/packs for rollback while still refreshing the root launcher on a healthy start.
Regression checks both behaviors; official numeric-release cleanup stays unchanged. Added Windows coverage of
all updater-engine tests and targeted upstream AI/indoor tests. Final Linux results recorded in the integration report.

# OpenYAMM1.21 compatibility integration (2026-11-06)

Implemented; Linux258unit/49,851assertions +7runtime/163assertions passed; Windows pending; not manually tested.
Merge officialv1.21: new party creation/mastery sheet, quick potion/scroll lists, teacher ledgers,
AI and indoor rendering changes. Preserve current Minotaur balance, native multi-cell stacks and one-unit brewing.
Explicit save155→official154 plus prior143→142 mapping and genuine previous-writer fixture.
Expose fixed innate LS in the new creation sheet. Keep compact Current/Next tooltips plus official resistance facts.
ZIP installer backs up saves/settings before switching; Minotaur retains previous app and resources for rollback.
[Audit and verification boundaries](docs/research/openyamm-1.21-integration.md).

# OpenYAMM1.20 / native stack geometry (2026-10-31)

Implemented / Automatically tested on Linux and Windows / ZIP packaged; manual campaign/visual retest pending.
Official1.20 merged with history preserved. Stacks use definition geometry/native image scale; only insufficient
HD footprints enlarged with user approval. Old layouts safely repack with serialized overflow; quantity unchanged.
Save143 wraps official142 and explicitly reads prior mod140/132. Current Minotaur balance and previous UI,
identification, Alchemy/Mind/Levitate fixes retained.
189 unit cases/48,755 assertions and7 native cases/159 assertions passed on Linux and Windows.
[Details and test limits](docs/research/openyamm-1.20-stack-geometry.md).
[Windows254.81MiB ZIP, resource report and install guide](docs/research/windows-1.20-build.md).

# UI & inventory hotfix — Windows ZIP packaged (2026-10-29)

Implemented / Automatically tested on Linux and Windows / ZIP packaged; manual gameplay pending: zero-difficulty item names follow the existing identification rule;
otherwise equal reagent stacks ignore only irrelevant identification flags. Genuine unknowns stay unknown.
Compact stack icon drawing/grabbing/dropping now shares bounded aspect-fit geometry; other item art is unchanged.
Empty bottles stack to50; brewing consumes1 bottle and1 reagent atomically and preserves closed MAW bags.
Stat tooltips omit full Thresholds tables; HP aligns with SP/AC/Damage Resistance.
169 selected unit cases /39,730 assertions and4 native cases /123 assertions passed.
No potion effects, prices, recipe difficulties or save fields changed. [Investigation](docs/research/ui-inventory-hotfix.md).
[Successful Windows run /31.27MiB ZIP](docs/research/windows-ui-inventory-hotfix-build.md).

# Minotaur on OpenYAMM 1.18 — Windows ZIP packaged (2026-10-29)

Implemented / Automatically tested on Linux and Windows / ZIP packaged; manual gameplay pending:
- Merge official v1.18 and its Alchemy, Mind Resistance, Levitate and black-potion fixes.
- Preserve Minotaur balance, named skills and old saves; Lethal Strike49 coexists with Cybernetics48.
- Stack ordinary compatible reagents to50; Shift takes1, Ctrl takes half upward.
- Brewing consumes one unit; sort, transactional grants, split-sale pricing and saved quantities covered.
- Preserve original RMB descriptions and append real primary-stat bonuses and engine thresholds.
- Show isolated armor Recovery penalties and final weapon Recovery, including read-only equip previews.
- Bound long descriptions to the viewport with wheel/touch scrolling; keep MAW-specific formulas.
156 selected cases /36,020 assertions and3 native cases /58 assertions passed on Linux and Windows.
[Windows report /137MiB ZIP](docs/research/windows-1.18-build.md);9 packs changed,123 reused.
Manual campaign-save and graphical checks remain pending. See [implementation status](docs/minotaur-1.18.md).

# Windows gameplay fixes patch (2026-10-27)

Implemented / Automatically tested on Linux and Windows / ZIP packaged; manual gameplay pending:
- Apply effective Alchemy bonuses to bench and inventory brewing; preserve reagent power and MAW caps.
- Give Mind Resistance its intended duration, restoring the existing buff and Stats bonus.
- Make Levitate prevent indoor/outdoor lava and water hazard ticks, without granting Fly.
  Preserve selective pressure-plate filtering and general fire damage.
81 selected cases / 32,164 assertions passed on both Linux and Windows.
[Windows ZIP and resource report](docs/research/windows-gameplay-fixes-build.md): 22.2 MB, all 132 resource packs reused.
No save schema or Minotaur balance changes.
[Investigation](docs/research/2026-10-27-gameplay-fixes.md).

# Minotaur on OpenYAMM 1.14 (2026-10-26)

Implemented / Automatically tested / Windows ZIP packaged ([run40325494796](https://github.com/Plane-PPP/openyamm/actions/runs/40325494796)); manual gameplay pending:
- Update to official1.14, retaining v0.4 + Luck, Axe, Damage Resistance, teachers and UI fixes.
- Keep production mod95 saves; latest mod132 stores upstream131 and the existing combat-level field.
- Preserve the new spellbook page and guild-school shelf format; keep upstream's old-shelf migration.
- Root/nested ZIP installer detection fix and Windows test/link fixes from the intermediate1.13 port included.
ZIP update910.4 MB:23 changed resource packs,109 reused.29 gameplay cases/30,791 assertions and17 installer tests passed.
No1.13 mod package was published; the entries below describe its intermediate validation history.

# Minotaur on OpenYAMM 1.13 (2026-10-26)

Historical intermediate:29 applicable cases passed; no1.13 package published or manually tested:
- Port existing v0.4 + Luck/Axe/Damage Resistance to official 1.13 without intended balance changes.
- Keep old mod save mappings, including production 1.10/v95; write separate mod130/schema129.
- Preserve official skill IDs, move Lethal Strike/teacher references to48 and keep named saved skills.
- Detect patch installation from game root or child folder; report the selected missing path clearly.
- Retain numeric skill-console mastery alongside upstream spelling/techpoints commands.
- Declare WinHTTP/BCrypt system libraries for the standalone Windows unit-test target.
User confirmed prior patch installation with explicit InstallationRoot; game/save retest not reported.

# Minotaur — incremental ZIP packaging (2026-10-23)

Implemented / Windows tested / first ZIP packaged ([run40000571371](https://github.com/Plane-PPP/openyamm/actions/runs/40000571371)); manual gameplay pending:
- Small app bundle plus changed logical resource packs; unchanged heavy files reused locally.
- Offline PowerShell installer verifies base/files and atomically activates a new app directory.
- Save/settings preservation, compression-drift reuse and interrupted-install retry checks.
- CI defaults to update ZIPs; full installation remains an explicit option.
- No gameplay/balance/save-format changes; stock online updater remains disabled.

# Minotaur — OpenYAMM1.10 (2026-10-23)

Implemented / automatically tested / Windows packaged ([run39941527807](https://github.com/Plane-PPP/openyamm/actions/runs/39941527807)); manual retest pending.
- Exact official v1.10, including author fixes from1.8/1.9/1.10.
- Explicit save schema mapping preserves mod1.5/v89 and1.7/v94; new writer mod95.
- Lethal Strike + Luck, teachers, Stats, Axe and Damage Resistance retained unchanged.
- LS-003 Planned; Identify Monster and bestiary Deferred.

# Minotaur — OpenYAMM1.7 (2026-10-22)

Implemented / Windows packaged ([run 39898467800](https://github.com/Plane-PPP/openyamm/actions/runs/39898467800)); manual test pending:
- Перенос v0.4 на точный тег v1.7; сохранены исправления учителей и Stats.
- Явная миграция сохранений мода на базе1.5 (OYMINO1/v89) в новую схему v94.
- Lethal Strike: +0.5 п.п. к P0 за каждые полные10 текущей Удачи на всех рангах;
  при90 +4.5 п.п. Затем KL/GIANT и общий потолок30%. Tooltip/trace обновляются.
- Версионный Windows package/launcher и проверка indexed content packs.
- Автообновление на stock OpenYAMM по умолчанию выключено для сохранения мода.
- Axe/DR неизменны. LS-003 Planned; Identify Monster/bestiary Deferred.

# Minotaur Rebalance — Changelog

> **LS-002 исправлен ресурсным hotfix:** четыре строки HP/SP/AC/DR помещены внутри
> прежней рамки, Condition/Quick Spell возвращены на исходные позиции, Earth/Mind/Body
> имеют разные Y. Автоматическая геометрия проверена; пользователь подтвердил вёрстку; остальные ручные проверки имеют отдельный статус.

Формат основан на Keep a Changelog. Журнал относится к моду, а не ко всей истории OpenYAMM.
Даты релизов и SHA новых сборок добавляются только после фактического выпуска.

## [Unreleased]

### Мод v0.4 на OpenYAMM1.5 — Implemented / Automatically tested / Windows packaged

- Интегрирован точный upstream tag1.5,1414884; формулы Lethal Strike/Axe/DR сохранены.
- Hotfix Stats и учителей включён в основные ресурсы.
- Добавлено явное чтение обоих старых форматов85; новый mod-format89 имеет отдельную сигнатуру.
  Старый mod-v85 загружается/пересохраняется; проверены также оригинальные upstream85/88 fixtures.
- Прошли25 focused tests/30294 assertions,3 runtime/58,205 selected/7329; прогоны пересекаются.
  Конкретный пользовательский save не проверен.
- Windows packaging завершён успешно: [run39297183309](https://github.com/Plane-PPP/openyamm/actions/runs/39297183309),
  source SHAbad9c2798b3320f16a108661c588d536b98770da, `OpenYAMM-windows-Release.zip`.
  Hotfix встроен и проверен в engine.zip; новая Windows-сборка ещё не Manually tested.
- LS-003 (тексты/подсказки учителей) пока Planned; Identify Monster/бестиарий Deferred.


### Ручная проверка hotfix 1 — 2026-10-16

- Пользователь подтвердил исправленную вёрстку Stats и появление Lethal Strike у учителей.
- Обнаружено отсутствие тематических текстов и подсказок следующих учителей —
  [LS-003](docs/research/lethal-strike-teacher-dialogue-followup.md), запланировано на следующую сборку.
  Тексты предоставит пользователь; эта доработка ещё не реализована.

### Hotfix 1 — Implemented / Automatically tested / resource patch

- LS-001: корректные темы обучения, Expert Perception / Master Mace / GM Axe.
- LS-002: HP/SP/AC/DR внутри рамки, исходные Condition/Quick Spell, раздельные Earth/Mind/Body.
- [ZIP-патч](docs/patches/Minotaur-v0.4-hotfix-1.zip) поверх Windows SHA385a1e4 без замены executable.
  Проверки22 tests/30155 assertions прошли; новая ручная проверка Windows ещё не выполнена.
  Формулы и баланс не менялись. [Установка](docs/patches/README.md).

### Lethal Strike v0.4 — Implemented / Automatically tested / Windows packaged

- Добавлен уникальный прокачиваемый Lethal Strike: бесплатно Normal1 для Minotaur/Lord при
  создании/найме/гидратации старых saves; прежний прогресс и остальные skills сохраняются.
- **Hotfix LS-001:** исправлена шестиколоночная схема тем обучения. Expert Lethal Strike
  перенесён к Silk Nightwalker (Expert Perception), Master к Robert Morningstar (Master Mace),
  GM оставлен у Garic Senjac (GM Axe). Прежние услуги сохранены; реальные темы/диалоги/повышение
  проверены автоматически, пользователь подтвердил вёрстку; остальные ручные проверки имеют отдельный статус.
- Формула v0.4 от базовых LS/Perception, без Identify Monster; cap30%, GIANT строго ниже60%HP,
  один fractional RNG trial за успешную завершённую melee-атаку любого оружия/Unarmed.
- Утверждённый registry658:48 GIANT /610 NORMAL, unknown NORMAL; runtime размеры/статы не менялись.
- Штатное завершение смерти без фиктивного урона; отдельное High-priority сообщение на4секунды,
  независимый lethal_strike_trace и тестовые console-команды.
- Skills RMB показывает динамический P0; Stats показывает Damage Resistance под Armor Class,
  используя существующий расчёт без перебалансировки. Новые тексты поддерживают English/Russian.
- Save v85 сохраняет cached outdoor monster combat Level. Старые v84 и ранее читаются;
  синтетический v84 fixture проверяет реальную миграцию без сброса остальных навыков.
- Linux executable и оба test targets собраны:21 focused tests/30044 assertions,
  3 runtime tests/58 assertions и187 extended tests/7048 assertions прошли. Прогоны пересекаются.
  Ограничения sparse suite и будущие ручные проверки — [BUILD-NOTES](BUILD-NOTES.md).
- Windows packaging успешно завершён: [run38784738765](https://github.com/Plane-PPP/openyamm/actions/runs/38784738765),
  source SHA385a1e447aadb17cdf3b0db36691a92889f23786, `OpenYAMM-windows-Release.zip`.
  Ручная проверка нового билда пользователем ещё не выполнена. Axe, Armsmaster, DR и Identify Monster не перебалансированы.
- Identify Monster extensions, knowledge и бестиарий помечены **Deferred**; исторические v0.2
  исследования сохранены и отделены от действующего контракта.

### Added

- Пассивное сопротивление физическому урону Minotaur / MinotaurLord с потолком 30%.
  Реализовано в `6b87339d57c9c484f92820ec5c2606598681da9d`.
- Независимая файловая диагностика `minotaur_damage_trace` (предыдущий этап).
- Workflow Windows packaging для ветки `feature/minotaur-rebalance`:
  `4c3d7267346b03dafb76a53ecf99e5c1863101de`.
- Master Axe: одноручный топор в off-hand; поддержка двух Axe и разрешённых смешанных пар.
- GM Axe: дополнительное снижение Recovery на эффективный Axe один раз за melee-действие
  с одноручным топором; гарантированное ×2 полной физической части двуручного удара.
- Независимый файловый `axe_damage_trace`, выключенный по умолчанию, с едиными записями урона и Recovery.
- Постоянное описание мода, roadmap, build notes и правила сопровождения документации.
- Документация в Windows-пакете; BUILD-REVISION.txt с фактическим SHA и опциональным сравнением
  с указанной предыдущей подтверждённой сборкой.

### Changed

- Новые специализации GM Axe заменяют прежний шанс временного уменьшения AC цели.
- Expert Recovery и Master damage Axe сохранены; тексты навыка обновлены под фактические бонусы.
- Development/release настройки содержат выключенные по умолчанию каналы диагностики мода.
- Пассивная защита масштабируется на +1 процентный пункт каждые 5 базовых уровней;
  продвижение в MinotaurLord даёт +7 пунктов до общего потолка.

### Fixed

- Новых исправлений посторонних игровых ошибок не заявлено. Изменения Axe являются ребалансом.
- Исключения в .gitignore позволяют хранить постоянные документы мода, сохраняя локальные прочие docs.

### Testing

- Предыдущий этап диагностики: 7 тестов / 1146 проверок, включая инвариантность урона, RNG и HP;
  синтаксическая проверка GameApplication.cpp успешна.
- Добавлены воспроизводимые тесты экипировки/save-load, GM Recovery и полного физического урона,
  ограничений классов, настроек и независимости каналов.
- Headless-тест реального общего контроллера сравнивает урон, Recovery и полный сохранённый
  party state с включённой/выключенной диагностикой; проверяет фактические значения лога и Haste.
- Итоговые числа и команды автоматического прогона — в BUILD-NOTES.md.
- Общая проверка ключей settings имеет предшествующее расхождение combat_target_panel между
  development/release; оно подтверждено также в исходном HEAD и не исправляется этим ребалансом.

#### Minotaur Windows build #3 — ручные испытания

- Платформа: **Windows 11**. Результаты сообщены пользователем и зафиксированы 2026-10-14;
  дата самих игровых испытаний не предоставлена.
- SHA: `142a54e01da50d9faf258e38919e88dba9e8de29`.
  [GitHub Actions run #3](https://github.com/Plane-PPP/openyamm/actions/runs/38148278640),
  workflow_dispatch 2026-10-11, Windows x64 release успешно завершён;
  артефакт `OpenYAMM-windows-Release.zip`. Номер запуска, headSha и наличие артефакта
  проверены через Actions API; содержимое установленного пользователем ZIP отдельно не сверялось.
- **Axe:** проведены внутриигровые испытания двуручных топоров, проверено удвоение физического
  урона на Grandmaster. Испытаны два одноручных топора, экипировка топора во вторую руку
  и его корректное отображение на кукле персонажа. Новые описания Axe присутствуют в игре.
  Дополнительные бонусы Recovery проверены по боевым логам. Доступные результаты соответствуют
  задуманной механике.
- **Пассивная защита:** минотавр испытан против стрекоз на Emerald Island; изучены боевые логи,
  проверено пассивное снижение физического урона. По выполненным тестам работает согласно
  реализованной формуле. Название места/противников сохранено из сообщения пользователя;
  привязка к исходному миру/MM8-таблице в этом тесте отдельно не установлена.
- Это подтверждение перечисленных испытаний, **не полное тестирование мода**. Все виды оружия,
  смешанные пары, комбинации навыков, GM10/20/30, Speed/Haste/Armsmaster, разные сопротивления,
  полный save/load и все боевые ситуации ручным прогоном не подтверждены.
  Passive/Axe/Recovery не перебалансированы.

### Исторический исследовательский этап 69bed40 — Research / Deferred

- Финальная ревизия 2026-10-15: подтверждены loader/caps/UI, выделены 184 кампанийные
  разновидности из 198 MM8, исправлен знаменатель coverage и уточнены корреляции.
  [Отчёт и открытые вопросы](docs/research/final-review.md); Lich GM только предложен.
- Сообщённая пользователем доступность Expert Identify Monster у минотавра в build #3
  сохранена как ручное наблюдение; противоречие с None в class table пока не разрешено.

- Обновлён [ROADMAP](docs/ROADMAP.md), уточнено название Death Strike вместо планового Lethal Strike.
- Созданы постоянные исследования реальных таблиц монстров, предварительной классификации
  NORMAL/GIANT, экономики очков и боевых сценариев; аналитические CSV и методика воспроизведения.
- Задокументированы Death Strike v0.2, расширения Identify Monster, личное постоянное знание,
  архитектура сохранений/заклинаний и необязательный бестиарий.
- Выявлены расхождения текущего UI со ступенями описаний Identify Monster и class caps
  с пользовательским Expert у минотавра; Necromancer в текущих таблицах имеет Master, не GM.
- Это проектирование и документация: новые навыки/боевые эффекты/knowledge/UI/сохранения
  **не были реализованы в 69bed40**. Тогда игровой код, таблицы, ресурсы, CI и баланс не менялись;
  Lethal Strike реализован отдельным этапом v0.4 выше. Identify Monster и бестиарий остаются Deferred.
