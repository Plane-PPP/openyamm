#!/bin/bash
# The test selections of the Minotaur Windows workflow (.github/workflows/minotaur-windows.yml), kept in one place so
# the same filters run in CI and on a development machine before a push:
#
#   tools/minotaur_ci_tests.sh build/tests                 # every group, as CI runs them
#   tools/minotaur_ci_tests.sh build/tests roguelike mm9   # the named groups
#
# MEASURE, when set, is the command each group runs under (CI: tools/measure_windows_build.py --phase); the group's
# name is appended to it as the phase. The test programs are <tests>/openyamm_unit_tests[.exe] and
# openyamm_runtime_tests[.exe]. Exit status: the first failing group's.
set -u

tests="${1:?usage: minotaur_ci_tests.sh <tests directory> [group ...]}"
shift
groups=("$@")
if [ ${#groups[@]} -eq 0 ]; then
    groups=(gameplay world medusa-importer updater upstream-ai upstream-indoor roguelike mm9 upstream24 upstream27 upstream32
            upstream34 upstream35 upstream36 upstream38 upstream39 upstream310 upstream311 upstream318 upstream319 upstream320
            indoor-bake native-ui
            maw24)
fi

suffix=""
[ -f "$tests/openyamm_unit_tests.exe" ] && suffix=".exe"
unit="$tests/openyamm_unit_tests$suffix"
runtime="$tests/openyamm_runtime_tests$suffix"

run() {
    local phase="$1"
    shift
    echo "== $phase"
    if [ -n "${MEASURE:-}" ]; then
        # shellcheck disable=SC2086
        $MEASURE "$phase" -- "$@"
    else
        "$@"
    fi
}

status=0
for group in "${groups[@]}"; do
    case "$group" in
        gameplay)
            # MM9's and Chedian's cases are the mm9 group; Bloodaxe is not an Axe mechanic test.
            run gameplay-tests "$unit" --test-case='*alchemy*,*resistance*,*lethal*,*minotaur*,*axe*,*levitate*,*lava*,Reagent stacks*,Inventory hotfix*,Bottle stacks*,Inspect *,*potion*,*bag*,technology skills are appended*,*summary*,*summaries*,*history*,item search*,*steal*,*creation*,*quick item*,*party item*,*teacher*,*trainer*,*completion*,*basebar*,*carried*,*world completion*,resistance and monster effect*,*lich immunit*,*Lich*immun*,*condition immun*,undead and vampires*' \
                --test-case-exclude='MM9*,*MM9 RUDE*,*Chedian*,*Bloodaxe*,MM8 lava terrain is drawn by the liquid shader' ;;
        world)
            run world-tests "$runtime" --test-case='Lethal Strike*,Inventory hotfix*,*steal*' ;;
        medusa-importer)
            # Two upstream cases need a case-sensitive file system (files differing only in case side by side);
            # upstream runs its unit tests on Linux and macOS only, and NTFS cannot hold them.
            run medusa-importer-tests "$unit" --source-file='*ProjectMedusaTests.cpp,*CustomPortraitTests.cpp,*AssetFileSystemTests.cpp' \
                --test-case-exclude='AssetFileSystem reads aliased package files case-insensitively,AssetFileSystem rejects ambiguous case fallback while preserving exact names' ;;
        updater)
            run updater-engine-tests "$unit" --source-file='*UpdaterTests.cpp' ;;
        upstream-ai)
            run upstream-ai-tests "$unit" --source-file='*GameplayActorAiSystemTests.cpp,*ActorPathRuntimeTests.cpp,*GameplayBolsterRuntimeTests.cpp,*CharacterSheetRegressionTests.cpp' ;;
        upstream-indoor)
            run upstream-indoor-tests "$runtime" --source-file='*IndoorActorFlyingRuntimeTests.cpp,*IndoorActorDetectionRuntimeTests.cpp,*IndoorActorFactionRuntimeTests.cpp' ;;
        roguelike)
            run roguelike-tests "$unit" --source-file='*DungeonRunTests.cpp,*RoguelikeRulesTests.cpp,*RoguelikeTalentTests.cpp' ;;
        upstream24)
            run upstream-24-tests "$unit" --source-file='*RulesetTests.cpp,*SoloRunTests.cpp,*SoloTalentTests.cpp,*HeldWeaponTests.cpp,*BattleOrdersTests.cpp,*GameInputSystemTests.cpp,*InventoryEquipRegressionTests.cpp,*AlchemyBenchRegressionTests.cpp,*QuickItemSlotTests.cpp,*HouseDialogueRegressionTests.cpp,*HouseShopLedgerTests.cpp,*AudioRegressionTests.cpp' ;;
        upstream27)
            # The test sources OpenYAMM 2.5-2.7 added: potion upkeep, named mods, scene overlays, the ground-item
            # spotter, the HUD draw list and reading, the Custom loot filter.
            run upstream-27-tests "$unit" --source-file='*PotionUpkeepTests.cpp,*NamedModsTests.cpp,*SceneOverlayTests.cpp,*WorldItemSpotterTests.cpp,*HudDrawListTests.cpp,*HudReadingTests.cpp,*LootFilterTests.cpp' ;;
        upstream32)
            run upstream-32-unit-tests "$unit" --source-file='*CoopRulesTests.cpp,*WorldScriptSourcesTests.cpp'
            unit_result=$?
            run upstream-32-runtime-tests "$runtime" --source-file='*CoopNetTests.cpp'
            runtime_result=$?
            (exit "$((unit_result != 0 ? unit_result : runtime_result))") ;;
        upstream34)
            # New 3.3–3.4 checks outside the earlier selections, including indoor movement and interaction reach.
            upstream34_status=0
            run upstream-34-unit-tests "$unit" --source-file='*ImageAssetLoaderTests.cpp,*IndoorCollisionPrimitivesTests.cpp,*IndoorMovementRecoveryTests.cpp,*IndoorMoversTests.cpp,*IndoorTranslucentFacesTests.cpp,*MercenaryRecruitmentRuntimeTests.cpp,*SpellbookUiLayoutTests.cpp' || upstream34_status=$?
            run upstream-34-script-tests "$unit" --test-case='mm6 shadow guild spike pit portal stays a floor,evt.JoinParty*' || upstream34_status=$?
            run upstream-34-runtime-tests "$runtime" --source-file='*HoverReachTests.cpp,*MawMm9ShopRuntimeTests.cpp' || upstream34_status=$?
            (exit "$upstream34_status") ;;
        upstream35)
            # Sources with new 3.5 cases, including ODM v2, implants, MAW sync, held keys and Web of Worlds.
            upstream35_unit_sources=(
                "*BossDetonateTests.cpp" "*ContentManifestTests.cpp" "*EffectDefinitionLoaderTests.cpp"
                "*EnergyShieldTests.cpp" "*EventScriptingTests.cpp" "*GameplayActorAiSystemTests.cpp"
                "*GameplayProjectileServiceTests.cpp" "*GameplayRuleRegressionTests.cpp" "*HeldWeaponTests.cpp"
                "*ImplantTests.cpp" "*InventoryEquipRegressionTests.cpp" "*MawChallengeModeTests.cpp"
                "*MawCombatFormulaTests.cpp" "*MawGapTests.cpp" "*MawMonsterLevelTests.cpp"
                "*MawPotionTests.cpp" "*MawSpellClassTests.cpp" "*MawUpstreamSyncTests.cpp"
                "*ModelAnimationTests.cpp" "*OutdoorMapV2Tests.cpp" "*OutdoorPathfindingBuilderTests.cpp"
                "*RulesetTests.cpp" "*SkyStateTests.cpp" "*TerrainDecorationTests.cpp"
                "*WeatherModelTests.cpp" "*WebOfWorldsTests.cpp")
            upstream35_runtime_sources=(
                "*CoopNetTests.cpp" "*GameplayUiRuntimeTests.cpp" "*HeldKeyRepeatTests.cpp"
                "*IndoorDecorationInteractionTests.cpp" "*IndoorMovingFloorRuntimeTests.cpp" "*MonsterModifierWorldTests.cpp")
            upstream35_status=0
            run upstream-35-unit-tests "$unit" --source-file="$(IFS=,; echo "${upstream35_unit_sources[*]}")" || upstream35_status=$?
            run upstream-35-runtime-tests "$runtime" --source-file="$(IFS=,; echo "${upstream35_runtime_sources[*]}")" || upstream35_status=$?
            (exit "$upstream35_status") ;;
        upstream36)
            upstream36_unit_sources=(
                "*IndoorDestructibleTests.cpp" "*MapEntranceTests.cpp" "*MergedBaseTablesTests.cpp"
                "*PathMapTests.cpp" "*TechnologySkillTests.cpp" "*VoiceLineQueueTests.cpp"
                "*WaterRenderingTests.cpp" "*WorldMissileTests.cpp")
            run upstream-36-unit-tests "$unit" --source-file="$(IFS=,; echo "${upstream36_unit_sources[*]}")"
            unit_result=$?
            run upstream-36-runtime-tests "$runtime" --source-file='*MonsterLootEventRuntimeTests.cpp'
            runtime_result=$?
            (exit "$((unit_result != 0 ? unit_result : runtime_result))") ;;
        upstream38)
            # Test files upstream added or changed in 3.7-3.8 outside the groups above.
            run upstream-38-unit-tests "$unit" \
                --source-file='*ItemSetNameTests.cpp,*LightGridTests.cpp,*OutdoorLightingDataTests.cpp,*OutdoorLightingRuntimeTests.cpp' ;;
        upstream39)
            # The scene and overlay ambient floor, and its use by indoor runtime lighting.
            run upstream-39-unit-tests "$unit" \
                --source-file='*IndoorLightingRuntimeTests.cpp,*IndoorModelLightingTests.cpp' ;;
        upstream310)
            # Weather rules for a map's lightning and strikes triggered by Lua or console.
            run upstream-310-unit-tests "$unit" \
                --test-case="a map's weather entry tints its lightning*,a scripted lightning strike*" ;;
        upstream311)
            # Gamepad input, Arcomage, combat log, and the MAW 37601b87 sync.
            upstream311_status=0
            run upstream-311-unit-tests "$unit" \
                --source-file='*GamepadTests.cpp,*MawSync37601b87*Tests.cpp,*ArcomageRegressionTests.cpp,*CombatLogTests.cpp,*MenuSettingsTests.cpp,*MawSpecExampleTests.cpp,*SpellRegressionTests.cpp,*WorldDecorationTests.cpp' || upstream311_status=$?
            run upstream-311-runtime-tests "$runtime" \
                --source-file='*MawSync37601b87*RuntimeTests.cpp' || upstream311_status=$?
            (exit "$upstream311_status") ;;
        upstream318)
            # New sources since 3.11: Arcane, class layers, Summoner pets, quest markers and held-hour tracking.
            upstream318_unit_sources=(
                "*AdvancedClassesLayerTests.cpp" "*AdvancedClassesPromotionTests.cpp" "*ArcaneSchoolTests.cpp"
                "*ArcaneSpellTests.cpp" "*ClassAbilitiesTests.cpp" "*ClassInfoTests.cpp" "*ClassResourcesTests.cpp"
                "*ClassWeaponsTests.cpp" "*MarksmanDamageTests.cpp" "*PetHudLayoutTests.cpp"
                "*QuestHandInMarkerTests.cpp" "*SchoolEnchantTests.cpp" "*Summoner*Tests.cpp"
                "*TimeStopScreenEffectTests.cpp")
            upstream318_runtime_sources=(
                "*BarbarianSoloPageWorldTests.cpp" "*HeldHourRuntimeTests.cpp" "*QuestMarkerDoorRuntimeTests.cpp")
            upstream318_status=0
            run upstream-318-unit-tests "$unit" --source-file="$(IFS=,; echo "${upstream318_unit_sources[*]}")" || upstream318_status=$?
            run upstream-318-runtime-tests "$runtime" --source-file="$(IFS=,; echo "${upstream318_runtime_sources[*]}")" || upstream318_status=$?
            (exit "$upstream318_status") ;;
        upstream319)
            # Rise of Baa, Doomfall save migration, class abilities and co-op rule changes.
            upstream319_unit_sources=(
                "*ActorBehaviorRuntimeTests.cpp" "*AdvancedClassesPromotionTests.cpp" "*ClassAbilitiesTests.cpp"
                "*ClassWeaponsTests.cpp" "*CompletionCertificateTests.cpp" "*CoopRulesTests.cpp"
                "*GameplayActorAiSystemTests.cpp" "*GameplayHudGeometryTests.cpp" "*MawClassTests.cpp"
                "*MawMonsterLevelTests.cpp" "*Mm9MonsterAiTests.cpp" "*MonsterModifierTests.cpp"
                "*RulesetTests.cpp" "*ScriptedMapRegressionTests.cpp" "*SummonerLayerTests.cpp")
            upstream319_runtime_sources=(
                "*CoopNetTests.cpp" "*IndoorActorDetectionRuntimeTests.cpp" "*NewGameScreenTests.cpp")
            upstream319_status=0
            run upstream-319-unit-tests "$unit" --source-file="$(IFS=,; echo "${upstream319_unit_sources[*]}")" || upstream319_status=$?
            run upstream-319-runtime-tests "$runtime" --source-file="$(IFS=,; echo "${upstream319_runtime_sources[*]}")" || upstream319_status=$?
            (exit "$upstream319_status") ;;
        upstream320)
            # MAW formulas, MM7 transport and summons, actor targeting and turn-based bow release.
            upstream320_unit_sources=(
                "*AdvancedClassesPromotionTests.cpp" "*GameplayActorAiSystemTests.cpp" "*HouseDialogueRegressionTests.cpp"
                "*InventoryEquipRegressionTests.cpp" "*MawAuditCombatSpellTests.cpp" "*MawBossAffixTests.cpp"
                "*MawClassTests.cpp" "*MawCombatFormulaTests.cpp" "*MawGapTests.cpp" "*MawSkillTests.cpp"
                "*MawSpellClassTests.cpp" "*MawSpellTests.cpp" "*MawSync37601b87AscensionTests.cpp"
                "*MawSync37601b87CombatTests.cpp" "*MawSync37601b87CrowdControlTests.cpp"
                "*MawSync37601b87SpellTests.cpp" "*ScriptedMapRegressionTests.cpp")
            upstream320_status=0
            run upstream-320-unit-tests "$unit" --source-file="$(IFS=,; echo "${upstream320_unit_sources[*]}")" || upstream320_status=$?
            run upstream-320-runtime-tests "$runtime" --source-file='*GameplaySpellServiceTests.cpp' || upstream320_status=$?
            (exit "$upstream320_status") ;;
        indoor-bake)
            # The indoor bake series (continuous charts, chart denoising, .lightdir, directional_lightmaps).
            run indoor-bake-tests "$unit" --source-file='*IndoorBakedLightingTests.cpp' ;;
        native-ui)
            run native-ui-tests "$runtime" --source-file='*NewGameScreenTests.cpp,*PartyCreationSheetTests.cpp,*GameplayUiRuntimeTests.cpp,*GameplaySpellServiceTests.cpp' ;;
        maw24)
            run maw-24-tests "$unit" --source-file='*MawCombatFormulaTests.cpp,*MawItemFormulaTests.cpp,*MawSkillTests.cpp,*MawSpellTests.cpp,*MawClassTests.cpp,*MawPotionTests.cpp,*MawCraftingTests.cpp,*MawGapTests.cpp,*MawSpellClassTests.cpp,*MawAuditCombatSpellTests.cpp,*MawMonsterItemAuditTests.cpp,*MawContentUiTests.cpp' ;;
        mm9)
            # Upstream 2.4 repaired the stock-generation and merchant-price assertions that 2.3 excluded.
            run mm9-tests "$unit" --test-case='MM9*,*MM9 RUDE*,*Chedian*' ;;
        *)
            echo "Unknown test group: $group" >&2
            exit 2 ;;
    esac
    result=$?
    if [ $result -ne 0 ]; then
        echo "== $group failed with $result" >&2
        [ $status -eq 0 ] && status=$result
    fi
done
exit $status
