# Интеграция OpenYAMM 3.5 — 2026-11-27

## Ревизии и возврат

- База `integration/minotaur-v3.4-20261126`, `9f5a1bfb6f7208997d2015ba47ef713a24e4e4d2`.
  Рабочая ветка `integration/minotaur-v3.5-20261127`.
- Коммит цели `77fa3d8287a4fbfaa22649e7e4574d24f14cf647`, объект аннотированного тега
  `67e3669a561702a4a185884c850b9cb6f24297da`. GitHub Releases API подтвердил публикацию 26 ноября 2026
  в 23:15:19 UTC. Тег датирован 22:12:58 UTC. `git ls-remote --tags` подтвердил обе ревизии. [Выпуск v3.5](https://github.com/pjasicek/openyamm/releases/tag/v3.5)
- Merge `f9d9a92f454453a6ed114737ab892921afac9bdb` имеет родителей из задания. Для возврата есть
  `backup/minotaur-before-v3.5-20261127`. Для игры на 3.4 нужны её бинарник и копии сейвов до переноса.
- Исправления сохранений и тестов в `88925d274f7987d9db0ac83a97fd0ef53277714e`.
  Workflow и его тестовые выборки в `fb9184d5356723b32ac67c75106dc8098275a0b4`.
- В базу уже вошёл перенос `evt.JoinParty` из `feature/medusa-ruleset`.
  Исходный коммит `261678b4bc0bb1e4f89e02eae96e419202a0bdce` соответствует коммиту базы
  `74df21fb770500d7dd58538f5d338733e2355073`. Вызов Lua, поиск строки в ростере и тест сохранились.
- Из v3.5 пришли формат ODM v2, Map Studio и его workflow, миры и таблица Web of Worlds, Implants и Lava Walk,
  повтор атак по готовности, клавиши мешочка добычи, правки кооператива и синхронизация MAW.

## Объекты и ресурсы

Рабочее дерево материализовано через `GIT_NO_LAZY_FETCH=1 git read-tree -m -u HEAD`. В выборку входят
`core/` и `openyamm-studio/`. Для базы все 7857 нужных объектов уже находились локально. Для sparse-выборки
цели и общих файлов слияния 445 объектов получены восемью пакетами через `git fetch --stdin` по HTTP/1.1.
Поиск переименований отключён для слияния partial clone. После обрывов часть отдельных ресурсов получена
с raw GitHub с проверкой `git hash-object`.

Зависимости сборки скопированы в локальные `build/source-cache` и `build/sysroot`. При проверках каталог
`build/port/test-assets` получил 215 изменённых файлов напрямую из Git. Остальные ресурсы скопированы
жёсткими ссылками из sparse-дерева и набора прежнего порта, когда совпадает объект Git. Все 94 карты пула
MM6–MM9 взяты из каталога Map Studio после проверки содержимого каждой карты по хешу Git. Изменённый скрипт
MM8 и изменённые ресурсы Xeen взяты из v3.5. Medusa использует закреплённый пакет из проверок 3.4.

## Конфликты

| Файл | Решение |
|---|---|
| `AGENTS.md` | Принята короткая структура 3.5 с указателем на тематические руководства. Сохранены требования `safe-heavy-run`, разделы Minotaur, независимого ревью и авторства. |
| `assets_dev/engine/data_tables/english/skill_des.txt` | Сохранено описание Lethal Strike и добавлено описание Implants. |
| `game/maps/SaveGame.cpp` | Писатель v207, отдельные заголовки и старые соответствия мода, поля схем 203–206. |
| `game/outdoor/OutdoorPartyRuntime.cpp` | Lava Walk подан в драйвер рядом с существующей защитой Levitate от воды и падения. |
| `game/outdoor/OutdoorWorldRuntime.cpp` | `melee` определяет оглушение MAW. `lethalStrike` отдельно определяет немедленную смерть после успешного броска. |
| `game/outdoor/OutdoorWorldRuntime.h` | Согласованы параметры вызова, сохранены интерфейсы мгновенного убийства и задания HP для тестов. |
| `game/party/Party.cpp` | Тестовая партия учитывает новые навыки, выдаваемые скриптом. Lethal Strike остаётся навыком минотавров. |
| `game/party/SkillData.cpp` | Implants сохраняет номер 48, Lethal Strike номер 49. При установленном мире с имплантами в списке видны оба навыка у подходящих персонажей. |
| `tests/AssetFileSystemTests.cpp` | Сохранены заголовки для загрузчика изображений и охоты за наградой. |
| `tests/GameplayUiRuntimeTests.cpp` | Сохранён заголовок для существующих проверок интерфейса мода. |
| `tests/NewGameScreenTests.cpp` | Взято эквивалентное ожидание оригинала для класса мага Xeen и Jadame. |
| `tests/PartyRegressionTests.cpp` | Тест исключает из навыков отладочного лича как навыки, выдаваемые скриптом, так и Lethal Strike. |
| `tests/RulesetTests.cpp` | Для старых синтетических сейвов согласованы размеры новых полей, вырез пустого идентификатора инстанса и заголовок формата оригинала. |
| `tests/TechnologySkillTests.cpp` | Проверены номера обоих навыков, псевдоним Cybernetics и размеры списка с имплантами и без. |
| `tests/scenarios/README.md` | Сохранены инструкции загрузки фикстуры, добавлена проверка музыкальной дорожки. |

15 ручных конфликтов и 52 автоматических пересечения. Списки и двусторонние diff находятся в `build/port/`.
В автослияниях проверены ввод и отрисовка поиска, новый доступ к мешочкам, монтирование иконок после named mods,
переходы и вознаграждения Roguelike, входы в боевые расчёты, Map Studio и регистрация `evt.JoinParty`.
Каталог `openyamm-studio/` совпадает с v3.5. В общем `core/compile/EditorDocument.cpp` сохранено преобразование
пути в `generic_string()` для сборки Windows.

## Сохранения и вынужденные адаптации

- `OYMINO1/v207 → 206`, прежний `OYMINO1/v203 → 202`. `OYSAVE1/v203` по-прежнему означает схему 203.
  Сохранены legacy v85 и версии мода 89, 94, 95, 130, 132, 140, 143, 155, 180, 184, 194, 202.
  Особая миграция талантов Roguelike сохранена. Схемы 203–206 добавляют направление
  появления монстра, шесть слотов имплантов и Lava Walk, прогресс имплантов и лимиты MAW.
- `tests/fixtures/minotaur-3.4-v203-roguelike.oysav` записан до merge неизменённым Linux-бинарником
  точной базы. Происхождение и SHA256 бинарника и сейва в соседнем TXT. В контрольной точке четыре героя
  13-го уровня, seed 4, первый страж в Гоблинвотче убит, награда 2029 выдана один раз, меч в мешочке добычи.
- При чтении старого поля навыка уровень Cybernetics переносится в Implants. Ранг приводится к Normal по
  правилам v3.5. Четыре старых идентификатора слотов читаются и отбрасываются согласно миграции оригинала.
  Новые шесть слотов работают только в мире, предоставляющем таблицу имплантов.
- Формулы Axe, Damage Resistance и Lethal Strike сохраняют параметры мода. Lethal Strike срабатывает только
  на стороне, управляющей миром, с одной проверкой на основную рукопашную атаку. Обычный удар снаружи
  передаёт признак рукопашного попадания для нового ограничения MAW, смерть от Lethal Strike остаётся отдельной.
- Roguelike использует оба прежних переключателя мешочков. G и T работают на соответствующем экране снаружи
  поля поиска. Проверка доступности нового мешочка остаётся общей для всех правил.

## Workflow и упаковка

Версия, SHA и имя следующей сборки обновлены в `minotaur-windows.yml`. Выборка упаковки включает фикстуру v203.
`tools/minotaur_ci_tests.sh` содержит прежние 14 групп и `upstream35`. База обновления соответствует пакету
Windows 3.4 #55, `minotaur-3.4-f889707944ce-55-1`.

## Найдено и исправлено

Заморозка с именем, содержащим точку, завершила 182 шага, затем проверка пути завершилась ошибкой.
Движок записал сохранение с подчёркиванием. После смены имени контрольной точки защищённый запуск и проверка
заголовка прошли. Старые тесты повторной записи обновлены до схемы 206. При первом прогоне новый тест
направления спавна поставил заголовок `OYSAVE1/v202` над данными актёров мода и тем самым сместил чтение
его дополнительного поля `effectiveLevel`. Синтетический образец теперь использует `OYMINO1/v203` для той
же схемы 202. Тест проверяет и направление появления, и дополнительное поле, и перенос уровня Cybernetics.

## Точки независимого ревью

- Сохранения и миграции. `game/maps/SaveGame.cpp:384`, `game/maps/SaveGame.cpp:2036`,
  `game/maps/SaveGame.cpp:2110`, `game/maps/SaveGame.cpp:2240`, `game/maps/SaveGame.cpp:2429`,
  `tests/RulesetTests.cpp:1002` и `tests/RoguelikeTalentTests.cpp:1144`. Сверить границы версий для обоих заголовков, имена навыков,
  пустые старые слоты и размещение полей MAW. Сценарий `roguelike_v203_save.yml` проверяет старый сейв
  и результат новой записи с тем же состоянием забега.
- Инвентарь. `game/gameplay/GameplayScreenController.cpp:1065`,
  `game/gameplay/GameplayPartyOverlayInputController.cpp:2247`,
  `game/gameplay/GameplayPartyOverlayInputController.cpp:2284`, `game/party/Party.cpp:4663`.
  Сверить фокус поиска, выбор мешочка и сохранение предмета в руке при отказе.
- Бой и движение. `game/outdoor/OutdoorPartyRuntime.cpp:300`,
  `game/outdoor/OutdoorWorldRuntime.cpp:20593`, `game/outdoor/OutdoorWorldRuntime.cpp:20827`,
  `game/indoor/IndoorWorldRuntime.cpp:22092`. Сверить Levitate и Lava Walk, передачу рукопашного
  попадания в правила MAW и авторитетный вызов смерти от Lethal Strike.
- Medusa, портреты и Map Studio. `game/app/GameApplication.cpp:11834`,
  `game/app/GameApplication.cpp:13089`, `core/compile/EditorDocument.cpp:607`. Сверить монтирование
  портретов после активации именованных модов, источник ростера и путь Windows.

## Проверки на Linux

Все команды сборки и тестов запускались с `safe-heavy-run`. Журналы в `build/port`.

| Проверка | Команда | Результат |
|---|---|---|
| Лимиты | `safe-heavy-run check` | Код 0. Профиль openyamm, до четырёх заданий и 18 ГиБ RAM. |
| Настройка базы | `safe-heavy-run run --label v35-base-configure -- bash build/port/configure.sh` | Код 0, `20261127T010145Z-71becf41a3`. |
| Бинарник базы | `safe-heavy-run run --label v35-base-build -- bash build/port/build.sh openyamm` | Код 0, `20261127T010155Z-05f9d3474a`. |
| Фикстура v203 до слияния | `safe-heavy-run run --label v35-freeze-v203 -- bash build/port/freeze.sh` | 182/182 шага, заголовок `OYMINO1/v203`, код 0, `20261127T011001Z-3ba22f3090`. |
| Сборка v3.5 | `safe-heavy-run run --label v35-linux-build -- bash build/port/build.sh openyamm openyamm_unit_tests openyamm_runtime_tests` | Три цели, код 0, пик 5702.2 МиБ, `20261127T011116Z-241d090bce`. |
| Ресурсы пула | `safe-heavy-run run --profile light --label v35-pool-studio-assets -- python3 build/port/verify-pool-assets.py --use-studio` | 94/94 файла Map Studio совпали с хешами целевого дерева, код 0, `20261127T012503Z-4bda1f705a`. |
| Сценарии Windows workflow на Linux | `safe-heavy-run run --label v35-release-scenarios -- bash build/port/test-scenarios.sh` | 28/28 сценариев, 563/563 шага, код 0, `20261127T012705Z-0d21a44596`. |
| Пул с обоими переключателями мешочков | `safe-heavy-run run --label v35-pool -- env PORT_SCENARIO_RESULTS="$PWD/build/port/pool-results" bash build/port/test-scenarios.sh build/port/pool-pouches/pool_mm{6,7,8,9}.yml` | 94/94 карты, 846/846 шагов, код 0, `20261127T012826Z-2f5c4ab028`. |
| Пять сценариев v3.5 | `safe-heavy-run run --label v35-upstream-scenarios -- env PORT_SCENARIO_RESULTS="$PWD/build/port/upstream-scenario-results" bash build/port/test-scenarios.sh tests/scenarios/implants_hidden_without_hesper.yml tests/scenarios/mm9/destructibles/verhoffin_slab_party_falls.yml tests/scenarios/coop/net_paired_doors.yml tests/scenarios/coop/net_replica_monsters_indoor.yml tests/scenarios/rulesets/maw_pirate_war_cap.yml` | 5/5 сценариев, 56/56 шагов, код 0, `20261127T013149Z-5107df7b7d`. |
| Workflow и инструменты упаковки | `safe-heavy-run run --profile light --label v35-packaging-final -- env TMPDIR="$PWD/build/port/packaging-tmp" bash build/port/packaging-checks.sh` | Код 0, 15 групп workflow, `20261127T013011Z-4823f64aeb`. Пропущены 12 случаев установщика PowerShell 5.1. |
| Аудит освещения sparse-дерева | `safe-heavy-run run --profile light --label v35-lighting-audit -- python3 tools/lighting/stale_bakes.py --check` | Код 1, `20261127T011321Z-82cde7eeff`. Для неизменённого `assets_dev/worlds/mm8/maps/out01.lighting` нет 200 исходных BMP. Все имена в `build/port/lighting-missing.txt`. |
| Пересборка после исправления теста | `safe-heavy-run run --label v35-rebuild-save-test -- bash build/port/build.sh openyamm openyamm_unit_tests openyamm_runtime_tests` | Код 0, `20261127T013208Z-dbd6ed9380`. |
| Группы CI | `safe-heavy-run run --label v35-ci-groups-final -- python3 build/port/with-unit-assets.py bash tools/minotaur_ci_tests.sh build/tests` | 15/15 групп, код 0, `20261127T013227Z-0838b95d36`. |
| Байты нового заголовка | `safe-heavy-run run --label v35-writer-final -- bash build/port/check-writer.sh` | 16/16 шагов, новый файл содержит `OYMINO1/v207`, код 0, `20261127T013350Z-69ba2c30ba`. |
| RU/EN | `safe-heavy-run run --profile light --label v35-doc-i18n-final -- python3 tools/check_doc_i18n.py` | Код 0, 8 пар, 0 ошибок, 8 прежних предупреждений, `20261127T013436Z-42079b3214`. |
| Пробелы | `git diff --check`, `git diff --cached --check`, `git -c diff.renames=false diff --check HEAD^1 HEAD -- game engine core tests tools .github docs AGENTS.md` на merge-коммите | Код 0. |

Число случаев по группам. Gameplay 307, world 7, medusa-importer 50, updater 17, upstream-ai 160,
upstream-indoor 24, Roguelike 50, MM9 190, upstream24 452, upstream27 42, upstream32 6 unit и 36 runtime,
upstream34 103 unit, 2 script и 5 runtime, upstream35 961 unit и 68 runtime, native-ui 33, maw24 362.
В обязательных сценариях и группах отсутствующих ресурсов не обнаружено.

Первый прогон групп остановился с кодом 1 из-за одного синтетического сейва в двух группах. Оба прогона
сохранены в `ci-groups-first.log` и `ci-groups.log`. Первый отдельный прогон писателя прошёл сценарий,
но сценарий удалил временный сейв. Повторный прогон сохранил файл через `OPENYAMM_SCENARIO_SAVE_DIR`
и проверил его 12-байтный заголовок. Журналы `writer-first.log` и `writer.log`.

## Что осталось проверить

- Независимое ревью на SHA итоговой ветки с адресами выше.
- Сборку, установку и обновление на Windows, Vulkan, графический запуск Map Studio, ручные кампании,
  полный набор цепочек MM9 и кооператив между отдельными игровыми процессами.
- Полный аудит освещения требует 200 исходных BMP MM8, отсутствующих и в sparse, и в доступных каталогах
  ресурсов. Blob `out01.lighting` совпадает с базой. Полный `git diff --check` от базы до merge
  без ограничения путей остановился на отсутствующем blob
  `assets_cooked/android/engine/icons_x2/obsidian_action_implants.oytex`. Исходники и собственные изменения
  проверены отдельно.
