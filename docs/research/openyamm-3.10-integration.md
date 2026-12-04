# Интеграция OpenYAMM 3.10 — 2026-12-04

## Ревизии и возврат

- База `bcb7e93815d06f6873fd2ff8287e4fac32c27401` из `integration/minotaur-v3.8-20261202`. Ветка переноса
  `integration/minotaur-v3.10-20261204`. Резерв `backup/minotaur-before-v3.10-20261204` указывает на базу.
- Аннотированный тег `v3.10` от 2026-12-03 10:25:25 UTC, объект `7d4ee29ce0f41d7bb63d5ce08f3252e853bd8a7f`,
  коммит `3dc0fbe80f6b41d787cfdac1cc8ff7c078355021`. GitHub API подтвердил публикацию стабильного выпуска
  2026-12-03 12:03:51 UTC. [Выпуск v3.10](https://github.com/pjasicek/openyamm/releases/tag/v3.10)
- Слияние `5cb6a4d3521dfda6923fffccac72b2f03cb0c15a` имеет родителей в порядке база, цель.
  Workflow и группы тестов в `3ce63d2c449c764a065e0604a416c17a6c5e9a7a`. Исправление аудита света
  в `18608f6a16e216847f76300271fa996fa0393bfd`, исправление репликации акторов в
  `5c2c3e9f17129276caaeb60c630fc5ae139c014e`.
- Вместе с 3.9 пришли голоса и коллизии монстров Xeen, обновлённые bake подземелий Xeen и `ambient_floor`.
  В 3.10 добавлены переделанные модели MM6–MM8, погода и перестроенные карты Hesper, исправления дверей Xeen,
  размещение гостей рядом с хозяином и изоляция спутников в кооперативе, защита игрового времени от записей EVT.

## Загрузка объектов и ресурсов

Индекс нового дерева был пуст. Sparse уже включал `core/`. Добавлен `openyamm-studio/` для локального теста
редактора. База выписана через `GIT_NO_LAZY_FETCH=1 git read-tree -mu HEAD`. Из 8 617 уникальных blob-ов,
проверенных для sparse, пересечений и изменившихся ресурсов, изначально отсутствовали 193. Запущены восемь
пакетов `git fetch upstream --no-tags --no-write-fetch-head --no-recurse-submodules --filter=blob:none --stdin`
под HTTP/1.1. Проверка через `git cat-file -e` на Git 2.43 попыталась загрузить часть объектов по одному,
после чего план проверялся единым перечислением хранилища. Остаток загружен с raw GitHub с проверкой
`git hash-object` перед записью. Последний файл
`worlds/hesper/maps/hh_kreegfall.lighting` (40 097 957 байт) получен десятью HTTP-диапазонами и сверен с
`eeb8f4402c844a9212ef5c30728e73a4fae9dbd3`. Приватный подмодуль `assets_source` остался вне загрузки.
После отказа записи индекса первый merge вышел без изменений в дереве. Повтор после окончания материализации
и `git merge --quit` штатно создал конфликтные стадии.

В `build/port/test-assets` собраны 4 537 файлов из sparse, 83 187 файлов из Map Studio с основой
`4d8e1fb9dec97b8eef4b2b76ef95533a8e30c4fa`, 320 файлов из Git-объектов цели и 61 файл закреплённой Medusa
0.2.2 (`347fb2185a29dfd3d2eca47e61f2a13e476cf65b`) из слоя проверок v3.9. Карты из набора Map Studio
допущены по совпадению blob ID с результатом слияния. Источники жёстких ссылок использованы для чтения.
Все обычные отслеживаемые файлы `assets_dev/` доступны в слое. Исходные материалы для запекания
учитываются отдельно.

## Конфликты и автослияния

| Файл | Решение |
|---|---|
| `game/events/EventRuntime.h` | Сохранены `RulesetChoiceEventId` и поле ответа Roguelike. Добавлены `LightningFlashRequest` и очередь запросов upstream. |
| `game/app/GameApplication.cpp`, `game/app/GameSession.{cpp,h}` | Приняты команды молний и размещение гостей. Сохранены привязка ростера Medusa, состояние Roguelike и восстановление геометрии переносимого предмета. |
| `game/events/EventRuntime.cpp`, `game/party/Party.{cpp,h}` | `evt.JoinParty` и операции Minotaur со стаками сохранены. Приняты время из контекста сцены, Lua-молнии и отдельный список спутников действующей партии. |
| `game/indoor/IndoorRenderer.cpp` | Направленные карты света из базы сохраняются вместе с `ambientFloor` и вспышками под открытым небом. |
| `game/outdoor/OutdoorWorldRuntime.{cpp,h}` | Приняты параметры погоды. Участки Lethal Strike, сохранения акторов и предпосылки удара сохранены. |
| `game/scenario/ScenarioRuntimeDriver.{cpp,h}`, `tests/scenarios/README.md` | Сценарии кооператива используют новое продвижение времени. Сохранены команды и документация забега. |
| `tools/lighting/bake_indoor.py`, `devdocs/INDOOR_BAKED_LIGHTING.md` | Приняты выбор ламп по дальности и описание `ambient_floor`. Сохранены направленные bake, их параметры и документация. |

В 15 общих для двух сторон путях сверены добавленные и удалённые строки патча Minotaur до и после merge.
Все совпадают. Дельты обеих сторон сохранены в `build/port/{base-mod,kept-mod,incoming}-overlap.diff`.
Дерево `openyamm-studio/` совпадает с тегом. `engine/AssetFileSystem.cpp` с веткой именованных модов и
корнями иконок импортёра совпадает с базой. `evt.JoinParty` из `feature/medusa-ruleset` уже был в базе
как `74df21fb770500d7dd58538f5d338733e2355073`. Его patch-id
`83abb5662cc08a01b4635027f7ed031ae623b766` совпадает с `261678b4bc0bb1e4f89e02eae96e419202a0bdce`.

## Сохранения и адаптации

В v3.8 и v3.10 официальная схема `OYSAVE1/v206`. Мод продолжает писать `OYMINO1/v207` и читать прежние
версии через прежнюю таблицу `saveSchemaVersion`. Слияние сохранило `SaveGame.cpp` и замороженные фикстуры
из базы. Следующий коммит изменил только читатель сетевых секций без заголовка сохранения. Условие для записи
новой фикстуры не наступило. Протокол кооператива остался 25.
Согласованные формулы, инвентарь и список талантов забега сохранены. Обе декларации в конфликте независимы,
поэтому менять механику мода для слияния не потребовалось.

## Найдено и исправлено

Тест `test_direction_dependencies_include_the_exact_bake` повторён 30 раз. До исправления 15 прогонов
пропустили замену байта в `.lighting` того же размера. Причина в повторном использовании хеша
по размеру и mtime при быстрой перезаписи. Из переноса 3.9 взято исправление `29c8de7b57dd37ced924c0ff203a6616524039bc`:
аудит учитывает ctime и сохраняет для последующих прогонов только записи с обеими метками старше секунды на
момент начала проверки. Тест проверяет отсутствие свежего bake в постоянном кэше. После правки 30 из 30 прошли.

В `coop/net_bad_line.yml` хозяин создавал пирата с 1 HP (индекс 170), а гость сохранял последним актором
мёртвого пирата (индекс 169). Дополнительные паузы в 2, 3 и 5 секунд этого не меняли. Писатель
`SaveSections` уже отправлял `effectiveLevel`, а читатель секций без заголовка не включал чтение этого поля.
Исправлен флаг у `BinaryReader`, байты писателя и дисковый формат сохранены. Добавлен тест полного
чтения записи актора. Исходный сценарий с потерями прошёл 39 шагов, также прошли два сценария
с заклинаниями гостя.

## Workflow и упаковка

Windows-workflow указывает 3.10 и целевой SHA. Имя пакета вычисляется по версии выпуска. При получении
предыдущего SHA отключены подмодули. `check_minotaur_workflow.py` подтвердил достаточность прежних sparse-путей.
Обновление указывает на закреплённую в ветке базу #57 (`minotaur-3.6-d24d7fc60ce6-57-1`).
Сохранены 19 групп проверки переноса 3.9, в том числе `upstream39` для `ambient_floor`. Новая группа
`upstream310` проверяет два модульных теста молний в WeatherModel. Windows CI и упаковка выпуска ожидают решения владельца.

## Проверки Linux

Конфигурация Release, Ninja, без Vulkan, с копиями `source-cache` и `sysroot` из предыдущего дерева.
Все тестовые команды ниже запущены через `safe-heavy-run`. Вложенные команды итогового набора
перечислены отдельно, их запускает `build/port/run-checks.sh`.

| Команда | Результат |
|---|---|
| `safe-heavy-run check` | Код 0. OpenYAMM, 4 задания, 16/18 ГиБ RAM, 1 ГиБ swap. |
| `safe-heavy-run run --label minotaur-v310-build -- bash -e -c 'bash build/port/configure.sh && bash build/port/build.sh'` | Код 0. Собраны `openyamm`, `openyamm_unit_tests`, `openyamm_runtime_tests`. Запуск `20261204T010801Z-11599ad79b`, пик 5 973,9 МиБ. |
| `safe-heavy-run run --label minotaur-v310-replica-build -- bash build/port/build.sh` | Код 0. Пересобраны все три цели после исправления репликации. Запуск `20261204T013323Z-fbf3393d94`, пик 2 860,1 МиБ. |
| `safe-heavy-run run --label minotaur-v310-checks-final -- bash build/port/run-checks.sh` | Код 0. Запуск `20261204T013432Z-f8c45f4895`, пик 772,0 МиБ. |
| `python3 build/port/with-unit-assets.py bash tools/minotaur_ci_tests.sh build/tests` | 20 групп, 25 вызовов, 3 135 случаев с учётом повторяющихся фильтров, 0 падений. В новых группах 38 случаев `upstream39` и 2 случая `upstream310`. |
| `build/tests/openyamm_unit_tests --test-case='AssetFileSystem reads aliased package files case-insensitively,AssetFileSystem rejects ambiguous case fallback while preserving exact names'` | 2 из 2, 10 утверждений. |
| `env PORT_SCENARIO_RESULTS="$PWD/build/port/release-results" bash build/port/test-scenarios.sh` | 28 из 28, 563 шага. Включены Medusa, Roguelike, сценарии прежних сохранений и список выпуска. |
| `env PORT_SCENARIO_RESULTS="$PWD/build/port/pool-results" bash build/port/test-scenarios.sh build/port/pool-pouches/pool_mm{6,7,8,9}.yml` | 94 карты, 846 шагов. MM6 243, MM7 279, MM8 198, MM9 126. |
| `bash build/port/check-writer.sh` | 16 шагов и заголовок нового `roguelike_v203_resaved.oysav` `OYMINO1/v207`. |
| `env PORT_SCENARIO_RESULTS="$PWD/build/port/upstream38-results" bash build/port/test-scenarios.sh tests/scenarios/mm6/tsantsa_pit_floor_turn_based.yml tests/scenarios/rulesets/own_blast_standard.yml` | 2 из 2, 71 шаг. |
| `env PORT_SCENARIO_RESULTS="$PWD/build/port/upstream310-results" bash build/port/test-scenarios.sh "${upstream_scenarios[@]}"` | 10 из 10, 258 шагов. Список из `build/port/upstream310-scenarios.txt` передан по одному аргументу на сценарий, включая 8 сценариев кооператива. |
| `bash build/port/light-checks.sh` | 8 тестов направленных bake, 125 других тестов света и воды, 62 Python-теста, шейдеры GLES 3.0. |
| `safe-heavy-run run --label minotaur-v310-studio -- bash build/port/studio-check.sh` | Код 0. Собран `oymap_tests`. Проверка экспорта оверлея с `ambient_floor` прошла 51 утверждение, запуск `20261204T014138Z-e0a04d6499`. |
| `safe-heavy-run run --label minotaur-v310-stale-bakes -- /home/plane/.local/share/openyamm-toolchain/python-venv/bin/python -Bu tools/lighting/stale_bakes.py --assets build/port/test-assets --check` | Код 1. У 176 bake отсутствуют исходники, в том числе у 65 обновлённых оригиналом. Для трёх из них обнаружены также несовпадения хешей 38 доступных моделей Hesper. См. ограничения ресурсов ниже. |
| `safe-heavy-run run --profile light --label minotaur-v310-packaging -- env PYTHONDONTWRITEBYTECODE=1 bash build/port/packaging-checks.sh` | Код 0. Workflow, синтаксис групп, обновление, сборщик и валидатор пакетов, ресурсы, runtime packs и измеритель Windows-сборки. В `test_minotaur_updates.py` 13 пройденных случаев и 12 пропусков для PowerShell 5.1. |
| `safe-heavy-run run --profile light --label minotaur-v310-baseline -- env PYTHONDONTWRITEBYTECODE=1 python3 tools/minotaur_updates.py check-base packaging/minotaur/bases/minotaur-3.6-d24d7fc60ce6-57-1.json` | Код 0, база #57, SHA `d24d7fc60ce6988a3d624333c7547a33e13ad20d`. |
| `safe-heavy-run run --profile light --label minotaur-v310-docs -- env PYTHONDONTWRITEBYTECODE=1 python3 tools/check_doc_i18n.py` | 8 пар, 0 ошибок, 8 прежних предупреждений. |
| `git diff --check` и `git diff --cached --check` | Код 0 для локальных правок и документации. Слияние проверено командой `git diff --cached --check -- game engine core tests tools .github openyamm-studio devdocs/INDOOR_BAKED_LIGHTING.md`. |

Адресный прогон после сетевой правки, запуск `20261204T013404Z-9c1a075757`, код 0:

```bash
safe-heavy-run run --label minotaur-v310-replica-focused -- bash -e -c '
    build/tests/openyamm_runtime_tests --test-case="co-op net: an outdoor actor record carries the Minotaur effective level"
    PORT_SCENARIO_RESULTS="$PWD/build/port/replica-results" bash build/port/test-scenarios.sh \
        tests/scenarios/coop/net_bad_line.yml tests/scenarios/coop/net_guest_direct_spell.yml \
        tests/scenarios/coop/net_guest_immolation.yml
'
```

Прошли 7 утверждений кодека и соответственно 39, 18 и 19 шагов сценариев. Первоначальный
`20261204T012355Z-776c3dec1e` завершился кодом 1 из-за `net_bad_line`. Журналы этой попытки и диагностических
повторов сохранены в `build/port/checks-first.log` и `build/port/net-probe/`. Итоговые логи и разбивка
результатов по группам в `build/port/`, в том числе `test-summary.log`.

## Ограничения ресурсов и открытые проверки

- У игровых групп и сценариев нет падений из-за sparse. Аудит источников bake завершился кодом 1.
  Первый вызов системным Python остановился на отсутствии NumPy. Повтор окружением OpenYAMM дошёл до результата.
  У 176 bake (111 из базы и 65 изменённых оригиналом) отсутствует хотя бы один источник. Всего 3 614 уникальных
  путей, в том числе 200 исходных BMP для `worlds/mm8/maps/out01.lighting`. Сверка по каждому bake и исходнику,
  включая отсутствующие исходные PNG Hesper, находится в `build/port/stale-bakes-dependencies.tsv`. Плоский
  список отсутствующих файлов в `build/port/stale-bakes-missing-sources.txt`.
- Для `hh_cinder.lighting`, `hh_kreegfall.lighting` и `hh_vharakesh.lighting` помимо отсутствующих файлов
  расходятся хеши 38 GLB в совокупности. Аудит подставил установленные модели, когда их исходники были недоступны.
  Точные пути в `build/port/stale-bakes-hash-mismatches.txt`. Для перепекания нужны недоступные исходники.
  Запечённые файлы оставлены в версиях слияния.
- Ожидаются независимое ревью, ручная игра и визуальная проверка, Windows-сборка и установка, PowerShell 5.1 и Vulkan.
  GitHub Actions, выпуск и отправка коммитов не запускались.

## Места для независимого ревью

| Участок | Что сверить |
|---|---|
| `game/events/EventRuntime.h:262`, `game/events/EventRuntime.h:894` | Обе стороны конфликта и состояние ответа выбора карт. |
| `game/events/EventRuntime.cpp:2024`, `game/events/EventRuntime.cpp:7588`, `game/app/GameSession.cpp:1000` | Источник игрового времени, Lua-вспышки и размещение гостя на проходимой поверхности. |
| `game/party/Party.cpp:3613`, `game/party/Party.cpp:5987` | Гость получает список своих спутников. |
| `game/events/EventRuntime.cpp:5231`, `game/party/Party.cpp:5859`, `game/app/GameApplication.cpp:13251` | Регистрация `evt.JoinParty`, ростер Medusa, одиночный режим и отправка в таверну. |
| `game/maps/SaveGame.cpp:384`, `game/maps/SaveGame.cpp:6824`, `game/app/GameSession.cpp:3596` | Сопоставление версий и чтение прежнего прогресса и маршрута. |
| `game/maps/SaveGame.cpp:4738`, `game/maps/SaveGame.cpp:6922`, `tests/CoopNetTests.cpp:55` | Симметрия `effectiveLevel` в сетевой секции, граница с дисковым форматом, адресный тест. |
| `game/party/Party.cpp:2539`, `game/party/Party.cpp:4710`, `game/app/GameSession.cpp:3827` | Слияние стаков, геометрия, общий мешочек и восстановление предмета в курсоре. |
| `tools/lighting/stale_bakes.py:37`, `tools/lighting/stale_bakes.py:48` | Хеши при быстрой перезаписи, отбрасывание свежих записей. |
