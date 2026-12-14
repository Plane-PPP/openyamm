# Интеграция OpenYAMM 3.19 — 2026-12-14

## Ревизии и возврат

- База `integration/minotaur-v3.11-20261208` — `80f9e3c233e08830f4b618825e1fe31e69fcaf3a`.
  Резерв `backup/minotaur-before-v3.19-20261214` указывает на ту же ревизию. Для возврата к 3.11 нужны
  эта ревизия и сохранения, сделанные писателем 3.11.
- Аннотированный тег `v3.19` от 2026-12-13 13:39:48 UTC, объект `d13b26fa34add77b6c78edbf121563a1362ec8a9`,
  коммит `21b6089382eca628b6e27180fb06f25ca37a0161`. GitHub Releases API подтвердил стабильную
  публикацию 2026-12-13 14:47:40 UTC. [Выпуск v3.19](https://github.com/pjasicek/openyamm/releases/tag/v3.19)
- Слияние `6510e11ce83b54d8213e3b755816e256e43967bf` на ветке `integration/minotaur-v3.19-20261214`.
  Первый родитель — база, второй — коммит тега. Поверх слияния отдельно сохранены исправления и проверки.
- После 3.11 в оригинале появились Arcane Magic, новые классы и призыв, Doomfall, Rise of Baa,
  восстановленные заклинания MM6 и обновления MAW. В v3.19 сценарий Rise of Baa для Standard и MAW меняет встречи в MM6–MM8,
  добавляет цели освобождения и заражения и отмечается в сертификатах завершения.

## Загрузка объектов и ресурсов

Индекс рабочего дерева был пуст. База выписана через `GIT_NO_LAZY_FETCH=1 git read-tree -mu HEAD`. В sparse уже
входили `core/` и `openyamm-studio/`. Добавлен `/assets_dev/engine/layers/` для пакетов классов, Doomfall и Rise of Baa.
Из 13 236 проверенных blob отсутствовало 2 527, из них 222 нужны для слияния. Они получены восемью вызовами
`git -c http.version=HTTP/1.1 -c fetch.negotiationAlgorithm=noop fetch upstream --no-tags --no-write-fetch-head --no-recurse-submodules --filter=blob:none --stdin`.
Восемь пакетов на 2 305 изменённых игровых blob дошли до тайм-аута. Эти объекты получены с raw GitHub
с проверкой `git hash-object --no-filters` перед записью. Недостающих blob в списке нет. Приватный подмодуль
`assets_source` вне загрузки.

Слой тестов берёт пути из объединённого индекса. Жёсткие ссылки Map Studio используются для чтения
по совпадению blob ID пути с ревизией слоя `5e6d306ea3c9dca420ba72beae8188bc9f0aa346`.
Дополнительные ресурсы прежних портов приняты по той же проверке. Изменённые в v3.19 пути с новым содержимым берутся из Git.
Слой содержит 83 803 файла Map Studio, 4 642 файла sparse, 2 306 файлов из Git, 1 321 из слоя 3.15 и
268 из слоя 3.18. Ещё 61 файл — пакет Medusa 0.2.2 из проверочного слоя принятой 3.11. Все отслеживаемые пути
`assets_dev/` доступны в слое. Хеши всех 94 карт забега сверены.

## Конфликты и автослияния

При совпадении upstream blob переиспользовано разрешение 3.18 для той же базы. При изменении blob
сначала приложена дельта официального 3.19 к разрешению 3.18, затем сверены изменённые участки и разрешены пересечения.

| Файл | Решение |
|---|---|
| `assets_dev/engine/data_tables/class_skills.txt` | Добавлена Arcane Magic, сохранены пределы Lethal Strike для Minotaur и Minotaur Lord. |
| `assets_dev/engine/data_tables/english/skill_des.txt` | Сохранены Axe и Lethal Strike, добавлено описание Arcane Magic. |
| `assets_dev/engine/data_tables/npc_topic.txt` | Сохранены тема Dragon и темы Lethal Strike 29000–29002. |
| `assets_dev/engine/data_tables/npc_topic_text.txt` | Сохранены тексты учителей Arcane и Lethal Strike. |
| `assets_dev/engine/data_tables/teacher_autonotes.txt` | Сохранены записи Arcane и Lethal Strike. |
| `assets_dev/engine/data_tables/teacher_topics.txt` | Arcane Magic остаётся на 49, три предложения Lethal Strike ссылаются на 53 с прежними требованиями и ценами. |
| `game/CMakeLists.txt` | Собираются карточки Roguelike и круговое меню оригинала. |
| `game/app/GameApplication.cpp` | Сохранены настройки лиц, диагностика Minotaur, команды навыков и корень иконок Medusa. Активация данных передаёт сценарий оригинала. |
| `game/app/GameSession.cpp` | Сохранён приоритет Roguelike и MAW. Новый выбор дружественного огня применяется в Standard. Пользовательские пакеты сохраняют прежние правила. |
| `game/content/RulesetDefinition.h` | Совмещены проверка поддержки правил и объявления слоёв классов и сценариев. |
| `game/events/EventRuntime.cpp` | Подключены PartySpellSystem и RosterTable для заклинаний и `evt.JoinParty`. |
| `game/gameplay/GameMechanics.cpp` | Сохранён расчёт Axe с новым интерфейсом оружия, добавлено сопротивление Arcane. |
| `game/gameplay/GameMechanics.h` | Сохранены структуры наблюдений Axe и Minotaur, добавлено объявление функции Arcane. |
| `game/gameplay/GameplayActionController.cpp` | Способности классов работают вместе с трассировкой Minotaur. Дополнительный удар имеет отдельный результат для диагностики. |
| `game/indoor/IndoorRenderer.cpp` | Сохранены направленные lightmap, камера использует поле зрения оригинала, приняты изменения отрисовки v3.19. |
| `game/maps/SaveGame.cpp` | Версия писателя 231, новые поля схем 228–230, сохранены исторические номера форматов и чтение v85. |
| `game/party/SkillData.cpp` | Официальные навыки занимают 49–52, Lethal Strike получает 53. |
| `game/rules/ItemRules.cpp` | Master Axe сохраняет возможность экипировать одноручный топор во второй руке. Добавлены проверки новых классов. |
| `game/scenario/ScenarioRuntimeDriver.h` | Сохранены настройки двух мешочков и параметр Smart Click. |
| `game/scenario/ScenarioYamlLoader.cpp` | Сценарии принимают параметры обоих мешочков, `smart_click` и изменения грамматики v3.19. |
| `game/ui/GameplayPartyOverlayRenderer.cpp` | Сохранены количество реагентов и отметка краденого, обновлён HUD оригинала. |
| `game/ui/GameplayUiRuntime.cpp` | При смене сессии очищаются журнал отсутствующих портретов и кэш прозрачности HUD. |
| `game/ui/GameplayUiRuntime.h` | Сохранены оба кэша и объявления импорта портретов и кукол. |
| `game/ui/screens/MainMenuScreen.cpp` | Вкладка правил сохраняет проверку доступности мешочков и использует обновление настроек Doomfall. |
| `game/ui/screens/MainMenuScreen.h` | Сохранён флаг мешочков рядом с параметрами Doomfall текущей карты. |
| `game/ui/screens/NewGameScreenPartySheet.cpp` | Перенесён выбор сценария в заголовок с сохранением текста старта Medusa и импорта. |
| `game/ui/screens/PartyCreationSheet.cpp` | Добавлены школы и страницы способностей оригинала, Lethal Strike остаётся расовым навыком. |
| `tests/AssetFileSystemTests.cpp` | Сохранены тесты портретов и тесты миров `mount: on_request`, приняты проверки оригинала v3.19. |
| `tests/EventScriptingTests.cpp` | Сохранены регрессии новых команд Lua и `evt.JoinParty`. |
| `tests/MawSync37601b87RepairIdentifyTests.cpp` | Проверяется писатель v231 и чтение отказов починки и опознания из версии 207 с соответствующей разметкой. |
| `tests/MawSync37601b87SpellstrikeTests.cpp` | Проверяется сохранность флага удержания мастерств в v231 и его отсутствие в v207. |
| `tests/NewGameScreenTests.cpp` | Сохранён врождённый Lethal Strike, принята проверка Rise of Baa и Doomfall при выборе правил. |
| `tests/TechnologySkillTests.cpp` | Проверяются ID 49–53 и размеры списков навыков. |
| `tests/scenarios/README.md` | Сохранён `loot_pouch`, добавлено описание новых шагов оригинала. |
| `tools/lighting/bake_indoor.py` | Совмещены прозрачность жидкости без текстур и запекание направленного света. |

Для 76 автоматически слитых пересечений дельты строк мода относительно оригинала совпали до и после слияния.
Сверка в `build/port/auto-overlap-review.txt`, исходные патчи рядом. Дерево `openyamm-studio/` совпадает с тегом.
Ветка Medusa `feature/medusa-ruleset` проверена через `git cherry`. Патч
`261678b4bc0bb1e4f89e02eae96e419202a0bdce` уже в базе как `74df21fb770500d7dd58538f5d338733e2355073`.

## Сохранения и вынужденные адаптации

- Официальная схема выросла с 208 до 230. В 228 появился сценарий приключения, в 229 — настройки Doomfall карты,
  в 230 Standard начинает соблюдать настройку дружественного огня. Читатель прежних Standard сохраняет прежнее
  поведение. Minotaur пишет `OYMINO1/v231`, читает v209 → 208, v215 → 214 и v228 → 227 наряду со старыми
  строками и историческим v85. Официальное и модовое пространства версий раздельны также для сводки.
  Сетевой протокол 33 и проверка версии писателя действуют при входе.
- Фикстура `tests/fixtures/minotaur-3.11-v209-roguelike.oysav` записана и перечитана до слияния немодифицированным
  бинарником 3.11 за 16 шагов. SHA256 файла `7df2b869bb5d0c95f4d4722f207f5ab9737f9fc2a52228e5d10b4466ce1137e0`.
  SHA256 бинарника `a7442b0bb9fad1a2261351588a8163cf6aef4640a6ba6215666202652fdf063e`. Рядом происхождение в `.txt`.
  Тесты сверяют сводку, маршрут, таланты и инвентарь при перезаписи. Windows-сценарий проверяет чтение и запись в игре.
- Для проверки промежуточных локальных писателей также загружены реальные сохранения v215 и v228.
  Оба сценария загрузили и перезаписали забег за 16 шагов каждый. SHA256 v215
  `1dd9d1024d890d36e0d43f50ee5d41857b3bb3d40e86838f5c8f84d81e299231`, v228
  `e941096904baecc5a8cd28365a1979660a5942f23f638f028c68548d94cd3332`. Образцы лежат в `build/port/local-legacy/fixtures/`.
- Lethal Strike получил ID 53. Оригинал занял 49–52 навыками Arcane Magic, Summoning, Fury и Runes.
  Навык в сохранениях остаётся по имени. Цены 2000/5000/8000, пороги 4/7/10, темы 29000–29002, формулы
  Lethal Strike, Axe и сопротивления Minotaur сохранены.
- Rise of Baa доступен в поддерживаемых оригиналом Standard и MAW. Roguelike и Medusa сохраняют свой старт,
  состав сценарных карт и прежнее поведение дружественного огня. Сохранены резерв портрета героини и перенос
  лизардфолков из официальных сохранений в диапазон 90–93.

## Найдено и исправлено

Первая сборка обнаружила пропущенное объявление `LethalStrikeSkillId` в заголовке. Восстановлен ID 53.
Разбор урона Axe теперь передаёт персонажа в новые функции оценки оружия, где оригинал учитывает хват классов.
Побочный удар получает свой результат для трассировки. Тестовые заглушки дополнены интерфейсами презентации.
Проверка HUD передаёт коэффициенты масштаба. В трёх многострочных записях `npc_topic.txt` сохранены исходные
переводы строк. Сценарий призыва выбирает подходящую партию и не зависит от MAW One Hero.
В тестах старых схем заголовок выбирается по происхождению данных, включая обе оболочки для схем 214 и 227.
Новая выборка сценарных модульных тестов раскрыла зависимость от порядка монтирования PhysFS. Общая
фикстура таблиц загружается до того, как фикстура карт оставляет свой mount открытым.

## Workflow и упаковка

Windows-workflow указывает 3.19 и целевой SHA. В job сценариев добавлены оба файла фикстуры v209 и
`rulesets/roguelike_v209_save.yml`, а также сценарий `rise_of_baa/encounters.yml`. В общие выборки вошли
группы `upstream318` и `upstream319`. База следующего Windows-патча —
`minotaur-3.11-5e6d306ea3c9-61-1`, источник `5e6d306ea3c9dca420ba72beae8188bc9f0aa346`. Для будущей публикации человек сначала
ставит и отправляет тег на SHA сборки. Релиз использует `gh release create <тег> --verify-tag` без `--target`.

## Проверки Linux

Сборка Release, Ninja, без Vulkan, с копиями `source-cache` и `sysroot` из предыдущего рабочего дерева.
Сценарии использовали `build/port/test-assets` с `--asset-scale 1` и отдельными каталогами данных.
Ниже команды вложенных сценариев исполнены под `safe-heavy-run` из `build/port/run-checks.sh`.
Пути журналов даны относительно корня рабочего дерева.

| Команда | Результат |
|---|---|
| `safe-heavy-run check` | Код 0. OpenYAMM, 4 задания, 16/18 ГиБ RAM, 1 ГиБ swap. |
| `safe-heavy-run run --label minotaur-v319-freeze-v209 -- env SDL_AUDIODRIVER=dummy OPENYAMM_SCENARIO_SAVE_DIR="$PWD/build/port/freeze/saves" /home/plane/projects/openyamm-port/build/game/openyamm --asset-scale 1 --asset-root /home/plane/projects/openyamm-port/build/port/test-assets --user-data "$PWD/build/port/freeze/user" --headless-run-scenario "$PWD/build/port/freeze/scenarios/rulesets/roguelike_v207_save.yml" --scenario-no-color` | Код 0, 16 шагов до слияния. Запуск `20261214T010218Z-ceb334bb7e`. |
| `safe-heavy-run run --label minotaur-v319-build -- bash -e -c 'bash build/port/configure.sh && bash build/port/build.sh'` | Первая сборка, код 1. Не было объявления `LethalStrikeSkillId`, исправлено в `019b315edf210f0f87ca98015970fab48c115f87`. |
| `safe-heavy-run run --label minotaur-v319-build-retry --retry-of 20261214T010948Z-412d09bb79 -- bash build/port/build.sh` | Код 0. Цели `openyamm openyamm_unit_tests openyamm_runtime_tests`. Запуск `20261214T011659Z-dd68a4555a`, пик 5 571,7 МиБ. |
| `safe-heavy-run run --label minotaur-v319-checks -- bash build/port/run-checks.sh` | Первый прогон `20261214T013333Z-1f3abf922f`. В расширенной группе обнаружено 11 падений, связанных с общей фикстурой PhysFS. Остальные части приведены ниже. |
| `python3 build/port/check-port-data.py` | Код 0. Сверены ID и голоса лизардфолков, обе строки героини, темы обоих навыков и Git-хеши 94 карт. |
| `bash build/port/run-scenarios.sh workflow-results build/port/workflow-scenarios.txt` | 31/31, 631 шаг. Включены сценарии релиза, Medusa, Roguelike, Rise of Baa и чтение v209. |
| `python3 build/port/check-writer.py workflow-results` | Код 0, заголовок перезаписанного файла `OYMINO1/v231`. |
| `bash build/port/run-scenarios.sh upstream318-results build/port/upstream318-scenarios.txt` | 30/30, 793 шага. |
| `bash build/port/run-scenarios.sh upstream319-results build/port/upstream319-scenarios.txt` | 30/30, 1 070 шагов. Включены все сценарии v3.19 из дельты v3.18, Rise of Baa, кооператив, Doomfall и Xeen. |
| `bash build/port/run-scenarios.sh maintenance-results build/port/maintenance-scenarios.txt` | 7/7, 137 шагов. Именованные моды и кооператив. |
| `bash build/port/run-scenarios.sh local-legacy-results build/port/local-legacy-scenarios.txt` | 2/2, 32 шага. Реальные локальные сохранения v215 и v228. |
| `bash build/port/run-scenarios.sh pool-results build/port/pool-scenarios.txt` | 94 карты, 846 шагов. MM6 243, MM7 279, MM8 198, MM9 126. |
| `safe-heavy-run run --profile light --label minotaur-v319-packaging -- env PYTHONDONTWRITEBYTECODE=1 bash build/port/packaging-checks.sh` | Код 0, 39 тестов, 12 пропусков PowerShell 5.1. Прошли проверка workflow, синтаксис Bash, база #61, упаковка и валидация. |
| `grep -c minotaur-3.11-v209-roguelike.oysav .github/workflows/minotaur-windows.yml` | 1. |
| `safe-heavy-run run --profile light --label minotaur-v319-bake-tools -- env TMPDIR="$PWD/build/port/tmp" PYTHONDONTWRITEBYTECODE=1 /home/plane/.local/share/openyamm-toolchain/python-venv/bin/python tools/lighting/test_bake_assets.py` | 3/3. |
| `safe-heavy-run run --label minotaur-v319-final -- bash build/port/run-final.sh` | Пересборка после правки тестовой фикстуры и повтор групп, код 0 в обеих фазах. Общее состояние запуска см. ниже. |
| `bash build/port/run-groups.sh` внутри итогового защищённого запуска | 23 группы, 32 выборки с двумя проверками чувствительности к регистру, 4 207 учтённых случаев, 0 падений. В `upstream319` прошли 453 модульных и 69 рантайм-случаев. Условный пропуск Hesper описан ниже. |
| `bash build/port/studio-check.sh` внутри итогового защищённого запуска | Цель `oymap_tests` собрана. На sparse одна проверка пропустила данные MM6/MM9, поэтому те же выборки повторены на полном слое. |
| `safe-heavy-run run --label minotaur-v319-studio-overlay -- bash build/port/run-studio-overlay.sh` | Код 0. 3 проверки, 138 утверждений. Сцена, установка именованного мода и триггеры. |
| `bash build/port/check-lighting.sh` внутри итогового защищённого запуска | Код 1 из-за 176 записей аудита исходников, см. ограничения ниже. Совокупный код запуска `20261214T014728Z-c58b504d51` — 1 только по этому аудиту. |
| `safe-heavy-run run --profile light --label minotaur-v319-docs-final -- env PYTHONDONTWRITEBYTECODE=1 python3 tools/check_doc_i18n.py` | Код 0. 8 пар, 8 прежних предупреждений. |
| `git diff --check` и `git diff --cached --check` | Код 0. Также проверена дельта исправлений после слияния в коде и workflow. |

## Ограничения проверок

- `tests/WorldMissileTests.cpp:268` условно пропустил старый подготовленный набор Hesper. Отсутствует
  `output/hesper_stage/assets_editor_dev/worlds/hesper/monster_projectiles.yml`. Отслеживаемые ресурсы
  релизного мира присутствуют в тестовом слое.
- Аудит `stale_bakes.py --assets "$PWD/build/port/test-assets" --check` отметил 176 запеканий.
  3 630 уникальных исходных зависимостей отсутствуют в доступном слое, а для 38 путей Hesper доступны только
  готовые GLB, чьи хеши отличаются от ожидаемых. Списки по файлам в
  `build/port/lighting-missing-dependencies.txt` и `build/port/lighting-present-dependencies.txt`,
  связь с каждым запеканием в `build/port/lighting.log`. Пересечение этих путей и файлов запекания
  с дельтой Minotaur относительно v3.19 пусто. Исходный частный `assets_source` недоступен для пересборки этих запеканий.
- Ожидаются Windows CI, проверка установщика в PowerShell 5.1, ручная игра и независимое ревью.
  Linux-сборка и сценарии выполнены без Vulkan.

## Места для независимого ревью

| Участок | Что сверить |
|---|---|
| `game/maps/SaveGame.cpp:31`, `game/maps/SaveGame.cpp:450`, `game/maps/SaveGame.cpp:7218`, `game/maps/SaveGame.cpp:7831` | Писатель v231, общий перевод версий для сводки и полной загрузки и старый v85. |
| `game/maps/SaveGame.cpp:6218`, `game/maps/SaveGame.cpp:6378`, `tests/RulesetTests.cpp:513` | Поля Rise of Baa и Doomfall, правило дружественного огня старых сохранений, официальная и Minotaur оболочки схемы 227. |
| `game/maps/SaveGame.cpp:5033`, `game/coop/CoopSession.cpp:2197`, `game/coop/CoopProtocol.h:15` | Симметрия полей акторов и составных секций, проверка версии писателя в сетевом протоколе 33. |
| `game/maps/SaveGame.cpp:2212`, `game/maps/SaveGame.cpp:7293`, `game/app/GameSession.cpp:3962` | Миграция талантов, прежние портреты лизардфолков, восстановление забега. |
| `game/party/Party.cpp:2561`, `game/party/Party.cpp:2990`, `game/items/InventoryBags.cpp:421`, `game/items/InventoryBags.cpp:946` | Транзакция размещения, восстановление геометрии, совместимость стаков и мешочков. |
| `game/gameplay/GameMechanics.cpp:3168`, `game/gameplay/GameplayActionController.cpp:1034`, `game/party/SkillData.h:58` | Формула Axe с хватом классов, независимый результат побочного удара, Lethal Strike ID 53 и учителя. |
| `game/app/GameApplication.cpp:13232`, `game/app/GameSession.cpp:1386`, `game/ui/screens/NewGameScreen.cpp:2240`, `game/events/EventRuntime.cpp:5266` | Доступность нового сценария, правила прежних пакетов, корень портрета Medusa, `evt.JoinParty`. |
| `tests/RoguelikeTalentTests.cpp:1144`, `tests/scenarios/rulesets/roguelike_v209_save.yml:8`, `.github/workflows/minotaur-windows.yml:506` | Происхождение фикстуры, загрузка, круговая запись и наличие в sparse job-а. |
