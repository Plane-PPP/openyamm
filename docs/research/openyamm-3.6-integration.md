# Интеграция OpenYAMM 3.6

Локальная база Minotaur `7034af0d2bec227e6a6bbe9ee493c7b718f30b0e`, ветка переноса
`integration/minotaur-v3.6-20261130`. Цель `83c23ef71fc3a8a67c1471c56f3d1d7cc2e9cf02` из опубликованного `v3.6`.
Тег установился во время ночной проверки. Подготовка рабочего дерева остановилась на рекурсивном fetch
подмодуля `assets_source`, поэтому перенос выполнен в отдельном дереве из локального тега.
[Релиз upstream](https://github.com/pjasicek/openyamm/releases/tag/v3.6)

## Слияние и совместимость

| Конфликт | Решение |
|---|---|
| `game/items/InventoryBags.cpp` | Сохранено восстановление геометрии предметов Minotaur и добавлено ограничение upstream для общего квестового мешка гостя. |
| `game/party/Party.cpp` | Взятие проверяет право гостя до изменения мешка и передаёт количество для разделения стака. Кладка сохраняет маршрутизацию квестовых предметов и передачу таблицы предметов для геометрии. |

Upstream сохранил схему сохранений 206. Писатель Minotaur остаётся `OYMINO1/v207`. Windows-патч рассчитан на
подтверждённую базу 3.4 #55 `minotaur-3.4-f889707944ce-55-1`, source `f889707944cee688d702bac066287b6dd0339b5d`.
Обе стороны кооперативной сессии должны использовать совместимую версию протокола. В 3.6 версия 24 вместо 22.

## Windows CI

В #56 предварительные проверки, компиляция и все 28 сценариев пакета 3.5 прошли. На этапе C++ тестов отработал
относительный `__FILE__` (`..\tests\TerrainDecorationTests.cpp`), и тест масок New Sorpigal искал `..\assets_dev`.
Тест теперь использует `OPENYAMM_SOURCE_DIR`, как другие тесты CMake. Все 12 направлений масок проверяются по-прежнему.
[Журнал Windows #56](https://github.com/Plane-PPP/openyamm/actions/runs/46285383688/job/141416911994)

Win64 workflow 3.6 выкачивает Hesper для упаковки и тестов. Генератор патча и Windows PowerShell 5.1 принимают
Hesper как необязательный пакет. Обязательный минимум старых индексов остался `engine`, `mm6`, `mm7`, `mm8`.
Тесты проверяют добавление Hesper к базе с Xeen и сохранность данных при установке. Добавлена выборка `upstream36`
для новых тестов, не входивших в предыдущие группы.

## Локальная проверка

| Команда | Результат |
|---|---|
| `safe-heavy-run run --label minotaur-v36-linux-build -- bash -e -c 'bash build/port/configure.sh && bash build/port/build.sh openyamm openyamm_unit_tests openyamm_runtime_tests'` | Код 0. Игра и оба тестовых бинарника собраны. Запуск `20261130T051031Z-50b0acd78f`. |
| `safe-heavy-run run --profile light --label minotaur-v36-packaging-preflight -- env PYTHONDONTWRITEBYTECODE=1 bash build/port/packaging-checks.sh` | Код 0. Windows workflow, Python-сборщик патча с Hesper, сборщик и валидатор пакетов прошли. 12 тестов PowerShell 5.1 оставлены для Windows. Запуск `20261130T061107Z-c0c8b15f74`. |
| `safe-heavy-run run --label minotaur-v36-terrain-path -- env PYTHONDONTWRITEBYTECODE=1 python3 build/port/with-unit-assets.py bash -c 'cd /tmp && "$1" --test-case="Terrain decoration authored New Sorpigal masks admit grass in every transition direction"' _ "$PWD/build/tests/openyamm_unit_tests"` | Код 0, 808 проверок из рабочей директории вне репозитория. Запуск `20261130T062609Z-0d4f85fd9e`. |
| `safe-heavy-run run --label minotaur-v36-final-checks -- env PYTHONDONTWRITEBYTECODE=1 bash build/port/run-final-checks.sh` | 28 из 28 сценариев выпуска, 563 шага. Три сценария `net_quest_pouch_*`, 139 шагов. 15 из 16 групп тестов. Для `native-ui` в первом полном прогоне отсутствовала обновлённая стартовая карта Xeen. Запуск `20261130T063614Z-e597f4e05d`. |
| `safe-heavy-run run --label minotaur-v36-native-ui -- env PYTHONDONTWRITEBYTECODE=1 python3 build/port/with-unit-assets.py bash tools/minotaur_ci_tests.sh build/tests native-ui` | Код 0 после получения карты и сцены Xeen из тега. Все 33 случая и 5117 проверок прошли. Запуск `20261130T064336Z-d1e0180633`. |
| `python3 tools/check_doc_i18n.py` | Код 0, восемь пар, прежние восемь предупреждений о ссылках. |
| `safe-heavy-run run --profile light --label minotaur-v36-lighting-check -- timeout 90 python3 tools/lighting/stale_bakes.py --assets build/port/test-assets --check` | Код 1. В тестовом наборе отсутствуют входные текстуры, в том числе `worlds/mm6/textures/6dirttyl.bmp`. Запекания и `assets_source` совпадают с тегом 3.6 по сравнению деревьев Git. |

Локальный набор использует совпадающие по Git ID файлы из тестов 3.5 и выборочные данные, карты и сцены 3.6 с
сверкой Git ID. В проверке `upstream36` тест с устаревшим Git-игнорируемым stage Hesper сообщает `skipped`.
Ревью двух ручных конфликтов, пути New Sorpigal и изменений Hesper выполнено независимо. Windows CI и ручная
установка на Windows 11 остаются отдельными проверками.

## Проверка перед Windows CI по схеме 3.4

`safe-heavy-run run --profile light --label minotaur-v36-verify-pool-assets -- env PYTHONDONTWRITEBYTECODE=1 GIT_NO_LAZY_FETCH=1 python3 build/port/verify-pool-assets.py`
подтвердил Git ID всех 94 карт MM6–MM9. Запуск `20261130T064725Z-0f1f344971`, код 0.

`safe-heavy-run run --label minotaur-v36-prewindows-like-v34 -- bash build/port/prewindows-like-v34.sh` завершился
с кодом 0, запуск `20261130T064938Z-c8f9d1a258`. Проверены три цели сборки, все 16 групп CI на одном наборе ресурсов,
28 сценариев выпуска и 563 шага, пул Roguelike из 94 карт и 846 шагов, заголовок повторно сохранённого сейва
`OYMINO1/v207`, упаковка, база #55 и документация. Набор повторяет предпроверку перед Windows #55 на 3.4.
[Проверки 3.4](openyamm-3.4-integration.md#проверки-на-linux)
