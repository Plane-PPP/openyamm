# Интеграция OpenYAMM 3.8 — 2026-12-02

## Ревизии и возврат

- База — `integration/minotaur-v3.6-20261130`, коммит `6b944c5a8d8caf136be23549894ee2317a401ff5`: сборка #57 и правка
  строк декораций `d32b24547` с тестом. Ветка переноса — `integration/minotaur-v3.8-20261202`. Для возврата есть
  `backup/minotaur-before-v3.8-20261202`.
- Цель — коммит `107ecc4f320648811de436eb9d086b4e9c166533`, объект аннотированного тега
  `05ca2480a7d7349ce8faafa7886333c469662f6d`. GitHub Releases API: v3.8 опубликован 2 декабря 2026 в 09:33:06 UTC, v3.7 —
  в 02:08:40 UTC того же дня. 3.7 (`3fce3b445`) входит в 3.8, поэтому переносится сразу 3.8.
  [Выпуск v3.8](https://github.com/pjasicek/openyamm/releases/tag/v3.8)
- Перенос сделан вне ночного цикла, в сессии Claude по просьбе автора. Задание `port-v3.8-20261202` записано в
  `state.json` ночного переноса, чтобы ночь не запускала Codex на ту же цель.
- Merge `6fa53d131` с родителями `6b944c5a8` и `107ecc4f3`.
- Из 3.7–3.8 пришли:
  - правки движка по шестому архиву Xeen;
  - переделанные монстры Xeen и 33 пересобранные карты Xeen;
  - Map Studio: фронтоны, двери на склонах, экспорт дверей из staged-карт;
  - лампы наружных декораций Hesper, запечённые рядом с lightmap;
  - зависимость land shade от состояний;
  - локализации: дополнение zh-cn, латиноамериканский испанский (es-419), испанская озвучка и ролики MM9;
  - исправление задержки в городах при удержании Space или включённом action popup (регрессия 3.6).

## Объекты и ресурсы

Дерево создано с `--no-checkout`. Sparse-шаблоны взяты из дерева 3.6. Потом
`GIT_NO_LAZY_FETCH=1 git read-tree -mu HEAD`: все объекты базы уже были локально.

Для слияния нужны 302 blob-а цели под шаблонами, 22 из них отсутствовали. Их получили с raw GitHub на `107ecc4f3`
и проверили `git hash-object`. Так же получен `settings.ini` цели.

Набор для тестов `build/port/test-assets` собран так:
- жёсткие ссылки из sparse-дерева;
- жёсткие ссылки из набора 3.6, если объект Git совпадает;
- 305 изменённых файлов, которые были в наборе 3.6 (Xeen, Hesper, `ru`), получены с raw GitHub на `107ecc4f3` с
  проверкой хеша.

`fetch` тегов — с `--no-recurse-submodules`: 3.7 снова сдвинул указатель `assets_source`.

## Конфликты

| Файл | Решение |
|---|---|
| `game/party/Party.cpp` | Подбор предмета сохраняет геометрию реагентов Minotaur (`ReagentStacks::applyDefinitionGeometry`) и берёт переводимую строку статуса upstream (`Engine::trNoop`). |
| `settings.ini` | Настройки разработки 3.8 (стартовый мир `mm9`) с ключами отладки Minotaur. |

Автоматически слились 29 файлов, которые меняли обе стороны: `GameApplication`, контроллеры боя и действий,
`IndoorWorldRuntime`/`OutdoorWorldRuntime`, сценарии, `ItemTable`, рендеры диалогов и партии, тесты.

## Сохранения и протокол

Upstream не менял `SaveGame` в 3.7–3.8, схема upstream осталась 206. Писатель Minotaur по-прежнему `OYMINO1/v207`.
Протокол кооператива upstream поднял с 24 до 25: обе стороны сессии должны быть на 3.8.

## Коммиты поверх слияния

Отдельными cherry-pick с `-x`:

- `f4f0f9b01` (ветка `pr/custom-portraits`): раскладка окна Choose Portrait. Ряд миров и **Add Portrait...** идут
  отдельной строкой; раньше миры уходили под **Close**. Коммиты импорта портретов 1–6 есть в Minotaur с 2.3.
  `AssetFileSystem::setNamedMods` в Minotaur сохраняет и `rulesetIconRoot`, и `userIconDirectory`.
- Серия света v4 (ветка `pr/indoor-bake-3.8`, `6200b6777` … `c110a0e52`, патчи
  `Medusa-Vision-Docs/research/arx/dirbake/v3.8/`):
  - непрерывные чарты;
  - шумоподавление в чарте;
  - `.lightdir` для выбранных ламп;
  - рельеф и блики материалов от запечённого направления (`[video] directional_lightmaps`, по умолчанию выключено);
  - `direction_share_scale`.

  На порт ложится без конфликтов.

## Workflow

- `minotaur-windows.yml`: `MINOTAUR_UPSTREAM_VERSION` 3.8, SHA `107ecc4f3`, версия `minotaur-3.8-…`. База обновления —
  #57 (`latest-baseline.json`).
- `tools/minotaur_ci_tests.sh`, новые группы:
  - `upstream38` — тесты, которые upstream добавил или изменил в 3.7–3.8;
  - `indoor-bake` — тесты серии света.
- `tools/check_minotaur_workflow.py` проходит, 18 групп.

## Проверки на Linux

Сборка: `safe-heavy-run run --label minotaur-v38-build -- bash -e -c 'bash build/port/configure.sh && bash build/port/build.sh openyamm openyamm_unit_tests openyamm_runtime_tests'`. Код 0, запуск `20261202T122858Z-c257cfdd15`, пик 5,9 ГиБ. Слияние без серии собралось без правок.

Затем с портретами и серией тот же набор, что перед Windows #57 (`build/port/prewindows-like-v34.sh` и его продолжения
`prewindows-rest.sh`, `prewindows-tail.sh`):

| Проверка | Результат |
|---|---|
| Сборка трёх целей с портретами и серией | Код 0, запуск `20261202T130025Z-99260f211d`. |
| 18 групп `tools/minotaur_ci_tests.sh` (23 прогона) | 3091 случай, 0 упавших. Запуск `20261202T131948Z-0be3de040c`. Новые группы: `upstream38` 29 случаев, 11 697 проверок; `indoor-bake` 8 случаев, 97 проверок. |
| 28 сценариев выпуска | 28 из 28, 563 шага. |
| Пул Roguelike, 94 карты MM6–MM9 | 846 шагов, все прошли. |
| Писатель сейвов | `roguelike_v203_resaved.oysav`: `OYMINO1/v207`. |
| Упаковка: workflow, патч, сборщик и валидатор пакетов | Код 0. |
| База обновления | `check-base` #57: `minotaur-3.6-d24d7fc60ce6-57-1`, `d24d7fc60ce6`. |
| Серия света: тесты освещения | `IndoorBakedLightingTests` 8 случаев; группы освещения помещений, воды, солнца и наружного света 124 случая. |
| Серия света: Python-тесты пекаря | 62 теста, OK. |
| Серия света: шейдеры GLES 3.0 | Собираются помещения с направлением и без, с туманом, и наружные лампы. |
| Новые сценарии upstream | `mm6/tsantsa_pit_floor_turn_based` 16 шагов, `rulesets/own_blast_standard` 55 шагов. |
| `python3 tools/check_doc_i18n.py` | 8 пар, 0 ошибок, прежние 8 предупреждений. |

Запуск `20261202T132652Z-91db9ab4d8` (свет, новые сценарии, i18n).

Что мешало в первом прогоне — окружение, не код:

- `dwi temple proprietor portrait uses mm8 overlay icon` ждёт у `npc1130.png` права 0644. Дерево было развёрнуто с
  umask 002, и файлы получили 0664. Снята групповая запись у файлов рабочего дерева (Git хранит только бит
  исполнения), после этого группа `upstream24` прошла.
- Сценарии падали на `worlds/hesper/models/hh_meteor_rock.glb`: в наборе 3.6 моделей Hesper не было, таблицы `.yml`
  к ним не загружались. Теперь набор дополнен всеми файлами `assets_dev` слитого дерева, кроме звука и роликов языков:
  - 2594 неизменённых с 3.6 файла — жёсткими ссылками из полного набора Map Studio;
  - 873 новых или изменённых (новые модели и иконки Xeen, Hesper, тексты es-419 и zh-cn) — с raw GitHub с проверкой
    хеша.
- Три Python-модуля пекаря импортируют `util/map_export.py`, а `util/` нет в sparse-шаблонах. Файл взят из Git в
  `build/port/light-checks/util` и добавлен в `PYTHONPATH`.

## Не проверено

- Windows CI и установка на Windows 11.
- Окно игры: раскладка портретов и свет с направлением проверяются в Map Studio после приёмки (сборка X11).
