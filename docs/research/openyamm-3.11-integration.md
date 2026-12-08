# Интеграция OpenYAMM 3.11 — 2026-12-08

## Ревизии и возврат

- База `5af78542d13c80c5b64fe242b4c7f28b28626774` из `integration/minotaur-v3.10-20261204`.
  Резерв `backup/minotaur-before-v3.11-20261208` указывает на базу. Для возврата доступны эта ревизия
  и сохранения, записанные предыдущим писателем.
- Аннотированный тег `v3.11` от 2026-12-07 06:23:46 UTC, объект `61659cc292a68a9d48bacc2f21a064fb7af24650`, целевой коммит
  `9b027ef1ae709a21023b3deee168dfbe0208ab6c`. GitHub Releases API подтвердил стабильную публикацию
  2026-12-07 07:19:27 UTC. [Выпуск v3.11](https://github.com/pjasicek/openyamm/releases/tag/v3.11)
- Слияние `ebe9880bf6576e669c961c8a9fadf7dd54315a16` имеет родителей в порядке база, цель.
  Фикстура и проверки писателя в `dcb3d796bf5c5f5706a7df3e1e6691e5fc363ee6`, правка декораций
  в `67c9256d230ec77248d1254ca78d7b87c1d0e323`, подготовка workflow в
  `886b2d9b35ebbedb7ff1f3add7ffc286e7fb40b3`. Коллизия портретов исправлена в
  `e2d5b488a1d8c4ec49d25c32c9c0dda69228361d`, инструменты обновлены в
  `711616f7be9e25ce14d54af96b342cd58fdab13f`. Правки тестового окружения в
  `e8d36b6874b0b605a55c68ce8f9f0011ff8764e6`. Ветка переноса `integration/minotaur-v3.11-20261208`.
- Выпуск добавляет геймпад, лизардфолков в Standard и MAW, обновление MAW до `37601b87`,
  переделанные модели MM6–MM8, изменения Arcomage и русский перевод Xeen.

## Загрузка объектов и ресурсов

Индекс нового дерева был пуст. `core/` и `openyamm-studio/` входили в sparse. Список для
выписки, пересечений и проверок ресурсов содержал 9 141 уникальный blob, из них изначально
отсутствовало 888. База выписана командой `GIT_NO_LAZY_FETCH=1 git read-tree -mu HEAD`. Запущены восемь
пакетов `git fetch upstream --no-tags --no-write-fetch-head --no-recurse-submodules --filter=blob:none --stdin`
через HTTP/1.1. Остаток добран с raw GitHub с проверкой `git hash-object` перед записью
через `git hash-object -w`. Итоговая проверка списка показала 0 недостающих объектов. Первый merge
остановился при выписке `assets_dev/worlds/mm7/models/actors.yml`, чей blob
`4274ad6b1517cbdb07ddb4b20dc8f721729f93c8` ещё скачивался. После получения этого файла повтор записал
конфликтные стадии. Четыре нужных файла инструментов портретов вне sparse получены отдельно с проверкой blob ID.
Приватный подмодуль `assets_source` остался вне загрузки.

Слой `build/port/test-assets` собран из 4 520 файлов sparse, 705 файлов из Git-объектов v3.11,
одна обновлённая таблица портретов,
83 418 файлов Map Studio и 61 файла закреплённого пакета Medusa 0.2.2
(`347fb2185a29dfd3d2eca47e61f2a13e476cf65b`) из слоя проверок v3.10.
Map Studio предоставил ресурсы ревизии `64372acc480a8a3f5734773947037d8a25c1a633`
по совпадению blob ID с результатом слияния. Изменённые
в v3.11 пути брались из Git. Все обычные отслеживаемые файлы `assets_dev/` доступны в слое.
Связанные через жёсткие ссылки исходные каталоги используются для чтения.

## Конфликты и автослияния

| Файл | Решение |
|---|---|
| `game/app/GameSettings.cpp` | Сохранены настройки трассировки Axe, Lethal Strike, урона и русского текста Minotaur. Добавлены параметры, диапазоны и раскладка геймпада. |
| `game/data/GameDataLoader.cpp` | Сохранены комментарии к кэшу именованных модов и реестру для headless-карт. После слияния оставлен общий `ensureDecorationRows` для загрузки таблицы с правками правил и модов. |
| `game/gameplay/GameplayCombatController.cpp` | Успех Lethal Strike по-прежнему выводится с высоким приоритетом. Обычное сообщение атаки получает данные персонажа для новых правил Spellstrike. |
| `game/gameplay/GameplayOverlayInputController.cpp` | Сохранены заголовки выбора карточек забега и целей геймпада. |
| `game/maps/SaveGame.cpp` | Сохранены два пространства номеров, новый писатель 209, строка 207 → 206 и поля схемы 208. |
| `game/ui/MenuDesignScreen.cpp` | Декорации скрываются по префиксам Minotaur и по точным идентификаторам оригинала. |
| `game/ui/screens/NewGameScreen.h` | Сохранён текст начала для Medusa. Принято написание `Jadame` из оригинала. |

В 56 общих путях сверены добавленные и удалённые строки патча базы и слияния,
включая автоматически слитые участки боя, инвентаря, сценарного рантайма и экрана партии.
Различия строк мода сосредоточены в четырёх разрешениях из таблицы, связанных с кэшем декораций,
выводом атаки, форматом сохранения и скрытием декораций. Патчи обеих сторон и сравнение лежат
в `build/port-logs/*-overlap.diff`. Дерево `openyamm-studio/` совпадает с тегом. Код
`evt.JoinParty` уже был в базе как `74df21fb770500d7dd58538f5d338733e2355073`. Patch-id
`83abb5662cc08a01b4635027f7ed031ae623b766` совпадает с
`261678b4bc0bb1e4f89e02eae96e419202a0bdce` из `feature/medusa-ruleset`.

## Сохранения и вынужденные адаптации

Официальный `OYSAVE1` вырос с 206 до 208. Minotaur пишет `OYMINO1/v209` по схеме 208 с полями
неудачных попыток починки и опознания и флагом удержания мастерств для делителя Spellstrike.
Читатель по-прежнему отображает все прежние номера Minotaur на исходные схемы, теперь
явно включая 207 → 206. Порог переноса Endless Potion в алхимический мешочек берётся
из схемы 208, в том числе для mod207. Номер кооперативного протокола — 25. Допуск в
сессию также проверяет версию писателя, поэтому требуется одинаковый формат сетевых секций.

Фикстура `tests/fixtures/minotaur-3.10-v207-roguelike.oysav` записана до слияния немодифицированным
бинарником базы. Сценарий из базы перечитал её за 16 шагов, запуск `20261208T010318Z-861772b2b2`.
SHA256 бинарника `7b154a09cee7e4f0ba2e97a98b0ca5ce6b428fec509a81b1656f6f41739acb5a`.
SHA256 фикстуры `b450747c1768aebf5bfb8b63cdaac2299821df0d475a60732cf03dd354bfdcf0`.
Происхождение записано в одноимённом `.txt`. Фикстура вошла в проверку чтения сводки,
инвентаря и маршрута, и в сценарий Windows-workflow с перезаписью в текущем формате.

Изменения баланса MAW пришли из его upstream-пакета. Согласованные формулы Axe,
Damage Resistance, Lethal Strike, таланты и маршрут Roguelike сохранены. Связанные
адаптации мода относятся к сериализации, размещению портретов и выводу сообщения удара.

## Найдено и исправлено

Оригинал занял портреты 79–82, пересекающиеся с резервом 79–89 для Medusa и Roguelike.
Оба пакета добавляют героиню как строку 79. Компоновщик отклоняет добавление занятого ключа,
поэтому конфликт проходил мимо Git и блокировал загрузку таблицы персонажей. В Minotaur
лизардфолки получили номера 90–93, при этом раса, куклы, текстуры, номера голосов и портретов
ростера совпадают с оригиналом. Установщик голосов использует новый диапазон. При чтении
`OYSAVE1/v208` переносится только `characterDataId` расы 11, в партии, Таверне искателей
приключений и записях спутников MM9. Такой же декодер обслуживает `.oychar`. Номер героини
и прежние сохранения Minotaur сохранены. Модульный тест собирает синтетический официальный v208
с четырьмя портретами и перечитывает его после перезаписи. Roguelike наследует выбор расы из Standard.

В автослиянии загрузчик декораций дважды сбрасывал кэш при смене правил и сохранял
вторую ветвь заполнения уже после успешного `ensureDecorationRows`. Убраны повторный
сброс и недостижимая загрузка. Общий путь по-прежнему накладывает изменения правил и
именованных модов и сортирует номера перед использованием моделью, коллизией и событиями.

Первый прогон групп выявил три падения. Проверка `npc1130.png` ожидала 0644,
а checkout с `umask 0002` дал 0664. Тест теперь проверяет исполняемый бит,
имя, место и хеш файла. Fire Spike впервые обращался к общему набору таблиц уже
после открытия собственной сессии PhysFS. Ошибка инициализации запоминалась и роняла
обе проверки Spellstrike. Загрузка общего набора перенесена перед открытием карты.

## Workflow и упаковка

Windows-workflow указывает 3.11 и целевой SHA. Проверка подтвердила достаточность прежних
sparse-путей. База Windows-патча — выпуск 3.8 #59, `minotaur-3.8-4d8e1fb9dec9-59-1`,
SHA `4d8e1fb9dec97b8eef4b2b76ef95533a8e30c4fa`. Группа `upstream311` добавляет Gamepad,
Arcomage, combat log и MAW `37601b87`. В Windows-сценарии включено чтение v207.

## Проверки Linux

Сборка Release, Ninja, без Vulkan, с копиями `source-cache` и `sysroot`.
В игровом прогоне использован слой `build/port/test-assets` с `--asset-scale 1`.
Вложенные команды сценариев и шейдеров выполнены тем же защищённым запуском
`build/port/run-checks.sh`. Журналы лежат в `build/port/`.

| Команда | Результат |
|---|---|
| `safe-heavy-run check` | Код 0. OpenYAMM, 4 задания, 16/18 ГиБ RAM, 1 ГиБ swap. |
| `safe-heavy-run run --label minotaur-v311-freeze-v207 -- env SDL_AUDIODRIVER=dummy OPENYAMM_SCENARIO_SAVE_DIR="$PWD/build/port/fixture/saves" /home/plane/projects/openyamm-port/build/game/openyamm --asset-scale 1 --user-data "$PWD/build/port/fixture/user" --asset-root /home/plane/projects/openyamm-port/build/port/test-assets --headless-run-scenario "$PWD/build/port/fixture/scenarios/rulesets/roguelike_v203_save.yml" --scenario-no-color` | 16 шагов до слияния, код 0. Писатель базы записал заголовок `OYMINO1/v207`. |
| `safe-heavy-run run --label minotaur-v311-build -- bash -e -c 'bash build/port/configure.sh && bash build/port/build.sh'` | Код 0. `openyamm`, `openyamm_unit_tests` и `openyamm_runtime_tests`. Запуск `20261208T010635Z-4accb3e691`, пик 5 732,5 МиБ. |
| `safe-heavy-run run --label minotaur-v311-portrait-build -- bash build/port/build.sh` | Код 0. Сборка после правки портретов и миграции. Запуск `20261208T012311Z-1188a6dcf2`, пик 2 547,3 МиБ. |
| `safe-heavy-run run --profile light --label minotaur-v311-portrait-data -- env GIT_NO_LAZY_FETCH=1 python3 build/port/check-portrait-data.py` | Код 0. Сверены четыре строки оригинала, их номера голосов, отсутствие коллизии с героиней в обоих пакетах и таблица слоя ресурсов. |
| `safe-heavy-run run --label minotaur-v311-checks -- bash build/port/run-checks.sh` | Первый прогон `20261208T012332Z-20c3609948`, общий код 1 из-за трёх ошибок в группах. Остальные проверки этого запуска прошли, подробности ниже. |
| `safe-heavy-run run --label minotaur-v311-test-fixes-build -- bash build/port/build.sh` | Код 0. Пересобраны обе тестовые цели после исправлений. Запуск `20261208T013044Z-1bfe226262`, пик 2 185,3 МиБ. |
| `safe-heavy-run run --label minotaur-v311-groups-final -- env SDL_AUDIODRIVER=dummy PYTHONDONTWRITEBYTECODE=1 python3 build/port/with-unit-assets.py bash tools/minotaur_ci_tests.sh build/tests` | Код 0. 21 группа, 27 фильтров, 3 367 учтённых случаев, 0 падений. В `upstream311` прошли 209 модульных и 4 рантайм-случая. Запуск `20261208T013115Z-ebdcc17add`, пик 372,8 МиБ. |
| `build/tests/openyamm_unit_tests --test-case='AssetFileSystem reads aliased package files case-insensitively,AssetFileSystem rejects ambiguous case fallback while preserving exact names'` | 2 из 2, 10 утверждений. |
| `env PORT_SCENARIO_RESULTS="$PWD/build/port/release-results" bash build/port/test-scenarios.sh` | 29 из 29, 579 шагов. Список Windows-workflow, включая Medusa, Roguelike и предыдущие сохранения. |
| `env PORT_SCENARIO_RESULTS="$PWD/build/port/upstream311-results" bash build/port/test-scenarios.sh "${upstream_scenarios[@]}"` | 7 из 7, 147 шагов. По одному аргументу из `build/port/upstream311-scenarios.txt`, включая два сценария геймпада. |
| `env PORT_SCENARIO_RESULTS="$PWD/build/port/maintenance-results" bash build/port/test-scenarios.sh "${maintenance_scenarios[@]}"` | 5 из 5, 96 шагов. По одному аргументу из `build/port/maintenance-scenarios.txt`, включая два сценария именованных модов и три сценария кооператива. |
| `env PORT_SCENARIO_RESULTS="$PWD/build/port/pool-results" bash build/port/test-scenarios.sh "$PWD"/build/port/pool-pouches/pool_mm{6,7,8,9}.yml` | 94 карты, 846 шагов. MM6 243, MM7 279, MM8 198, MM9 126. |
| `bash build/port/check-writer.sh` | 16 шагов. Прочитана замороженная v207, круговая запись `roguelike_v207_resaved.oysav` с заголовком `OYMINO1/v209`. |
| `bash build/port/light-checks.sh` | 8 тестов направленных bake, 125 других тестов света и воды, 62 Python-теста, шейдеры GLES 3.0. |
| `safe-heavy-run run --label minotaur-v311-studio -- bash build/port/studio-check.sh` | Код 0. Собран `oymap_tests`. Проверка экспорта оверлея с `ambient_floor` прошла 51 утверждение. Запуск `20261208T013244Z-10b1678b09`, пик 3 800,2 МиБ. |
| `safe-heavy-run run --profile light --label minotaur-v311-packaging -- env PYTHONDONTWRITEBYTECODE=1 bash build/port/packaging-checks.sh` | Код 0. Workflow, синтаксис групп, обновление, сборщик и валидатор пакетов, ресурсы, runtime packs и измеритель Windows-сборки. В `test_minotaur_updates.py` 13 пройденных случаев и 12 пропусков PowerShell 5.1. |
| `safe-heavy-run run --profile light --label minotaur-v311-baseline -- env PYTHONDONTWRITEBYTECODE=1 python3 tools/minotaur_updates.py check-base packaging/minotaur/bases/minotaur-3.8-4d8e1fb9dec9-59-1.json` | Код 0, база #59. |
| `safe-heavy-run run --profile light --label minotaur-v311-docs -- env PYTHONDONTWRITEBYTECODE=1 python3 tools/check_doc_i18n.py` | Код 0. 8 пар, 0 ошибок, 8 прежних предупреждений. |
| `git diff --check` и `git diff --cached --check` | Код 0. Дельта порта в исходниках дополнительно проверена через `git diff --no-renames --check 5af78542d..HEAD -- game engine core tests tools .github openyamm-studio`. |

## Ограничения проверок

- В тестовом слое нет недостающих отслеживаемых ресурсов `assets_dev/`. Условный тест
  `tests/WorldMissileTests.cpp:268` пропустил старый подготовленный набор Hesper. Отсутствует
  `output/hesper_stage/assets_editor_dev/worlds/hesper/monster_projectiles.yml`.
- Ожидают проверки ручная игра с физическим геймпадом, визуальная проверка портретов, Vulkan
  и независимое ревью. Аудит исходников bake и пересоздание запечённых ресурсов остались вне проверки.

## Windows #61 и новая база

Прогон [#61](https://github.com/Plane-PPP/openyamm/actions/runs/47978447755) собрал из `5e6d306ea3c9`
обновление `minotaur-3.11-5e6d306ea3c9-61-1` поверх #59. Прошли preflight, контент, программа с Windows-тестами
и тесты установщика в PowerShell 5.1. Задача упаковки выгрузила ZIP (2 212 488 243 байта, SHA-256
`ef6cb3e61e6bc99fe967df0aa10a045f74d04ecda497654baf121411cfdaa9ab`) и базу. Последний шаг, игра собранного
пакета, остановился на `rulesets/roguelike_v207_save.yml`: workflow не выписывал новую фикстуру v207.
Её добавил `d278cb73a`, а правило вошло в `PORT_BRIEF`.

8 декабря 2026 года автор установил #61 на Windows 11 и не нашёл видимых ошибок. #61 стала базой следующего
Windows-обновления: `packaging/minotaur/bases/minotaur-3.11-5e6d306ea3c9-61-1.json` без изменений повторяет
базу из метаданных прогона, на неё указывает `latest-baseline.json`. `minotaur-release-3.11.yml` публикует
неизменённый ZIP двумя частями с `Join-MinotaurUpdate.cmd` до истечения артефакта 15 декабря.

## Места для независимого ревью

| Участок | Что сверить |
|---|---|
| `game/maps/SaveGame.cpp:30`, `game/maps/SaveGame.cpp:390`, `game/maps/SaveGame.cpp:6838`, `game/maps/SaveGame.cpp:7451` | Раздельные номера заголовков, версия сводки и полный читатель прежних форматов, новые поля схемы 208. |
| `game/maps/SaveGame.cpp:6905`, `tests/RulesetTests.cpp:2211`, `assets_dev/engine/data_tables/character_data.txt:79` | Резерв Medusa и Roguelike, старые ID Lizardfolk в официальном сохранении, раздельные портрет и голос. |
| `tests/RoguelikeTalentTests.cpp:1144`, `tests/MawSync37601b87RepairIdentifyTests.cpp:449`, `tests/MawSync37601b87SpellstrikeTests.cpp:667` | Фикстура v207 и значения по умолчанию для отсутствующих полей, круговая запись в v209. |
| `game/app/GameSession.cpp:3649`, `game/party/Party.cpp:4710`, `game/party/Party.cpp:4842` | Миграция прежнего мешочка, сохранение геометрии и стаков при помещении предметов. |
| `game/maps/SaveGame.cpp:6970`, `game/coop/CoopSession.cpp:2087` | Парность секций кооператива, `effectiveLevel` и контроль версии при входе. |
| `game/gameplay/GameplayCombatController.cpp:1756`, `game/gameplay/GameMechanics.cpp:4029` | Приоритет текста Lethal Strike, контекст Spellstrike и формула Axe. |
| `game/data/GameDataLoader.cpp:5643`, `engine/AssetFileSystem.cpp:1361` | Одна таблица декораций для карты с изменениями правил и именованных модов. |
| `game/ui/MenuDesignScreen.cpp:247`, `game/ui/screens/NewGameScreen.cpp:1099`, `game/events/EventRuntime.cpp:5228` | Скрытие обоих видов декораций, импорт портретов, ростер и старт Medusa. |
| `tests/HouseDialogueRegressionTests.cpp:4202`, `tests/MawSync37601b87SpellRuntimeTests.cpp:20` | Хеш портрета и право исполнения, загрузка общих таблиц до открытия карты. |
