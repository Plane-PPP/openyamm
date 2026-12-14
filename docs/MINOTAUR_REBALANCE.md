**Русский** | [English](MINOTAUR_REBALANCE.en.md)


## OpenYAMM 3.19 — совместимость (2026-12-14)

Lethal Strike получил ID 53 после четырёх навыков оригинала на 49–52. Сохранения по-прежнему хранят
имя навыка. Формула, учителя и пороги мастерства сохранены. Rise of Baa доступен в Standard и MAW.
Medusa и Roguelike используют свои правила и старт. [Отчёт об интеграции 3.19](research/openyamm-3.19-integration.md)

## OpenYAMM 3.4 — мешочки в Roguelike (2026-11-26)

Настройки OpenYAMM 3.4 действуют и в забеге. «Мешочки партии» направляют зелья, бутылки, реагенты и
квестовые предметы в общие вкладки. «Мешочек добычи» отправляет туда подобранные предметы без своей
вкладки. Покупки в лагере распределяются по обычным правилам инвентаря. [Запись переноса](research/openyamm-3.4-integration.md).

## OpenYAMM 3.2 — совместимость (2026-11-24)

Формулы Axe, Damage Resistance и Lethal Strike перенесены из базы 2.7. За основную рукопашную атаку
сохраняется одна проверка Lethal Strike. В новом кооперативе выполнение Lethal Strike на гостевой копии
мира блокируется. Roguelike сохраняет собственные таланты, маршрут и размещение покупок лагеря в сумках.
Подробности и состояние проверок в [отчёте об интеграции 3.2](research/openyamm-3.2-integration.md).

## OpenYAMM 2.4 — текущая интеграция (2026-11-15)

Цель: `v2.4`, `f052579667e2233d6318d9855dce29097e8ca9ef`. База полного прототипа —
`da1bb1624580ceb7caa3626d637c020727f5aa46`, включая Minotaur, Medusa, импортёр и Roguelike v0.
Формат `OYMINO1/v184` соответствует upstream183; прежний mod180 явно читается как179.
Подлинный образец180 записан прежним бинарником до новой сборки. Согласованные формулы не меняются;
дополнительные цели MAW solo Cleave/Sweeping Blows не дают дополнительных проверок Lethal Strike:
сохраняется одна проверка за основную рукопашную атаку. Подсказки самого LS уже описывают это правило.
Исправление передачи диалога выхода в Camp минимальное, без новых правил Camp, Rest или наград.
Linux: программа и оба test targets собраны;16 headless-сценариев/302 шага прошли.
Windows source `b54edf462b4ec4da50452926497399211df7c50b`: все11 групп тестов прошли;
полный x64 ZIP проверен и доступен,18 сценариев установленного пакета прошли. Ручная проверка ожидается.
Поставка, подробные результаты и известные ограничения: [интеграция 2.4](research/openyamm-2.4-integration.md).
[Актуальный handoff Fable](research/roguelike-first-playtest-2026-11-15/03-fable-handoff.md).
Дальнейшие пожелания первого тестирования остаются нерешёнными; их реализация этим обновлением не разрешена.
Ниже сохранены исторические записи предыдущих интеграций; их статусы не описывают текущую поставку.

## OpenYAMM 2.3 — интеграция, проверки продолжаются

Цель: `f4a6b8032759a218505532b2600ac56b6d80c7af` (v2.3). Перенесены изменения Project Medusa
и импортёра портретов/кукол; актуальный экран создания партии C2 сохранён. Содержимое Медузы закреплено на
`347fb2185a29dfd3d2eca47e61f2a13e476cf65b`: старт Нигон, `out10.odm`, позиция `3114, -11055, 513`.
Новый формат `OYMINO1/v180` соответствует upstream179; прежний production155 явно читается как154.
Замороженный образец155 получен прежним writer до слияния. Lethal Strike, Axe и Minotaur DR сохраняют
согласованные формулы; изменения общих механик upstream перечислены в [отчёте](research/minotaur-2.3-integration.md).
Linux-сборка программы и обоих test targets прошла. Профильные unit:269 тестов/49 765 проверок; runtime:26/3 328.
Это выбранные профили, не полный suite. Windows-пакета и ручного/GPU подтверждения пока нет.
Скелет Roguelike перенесён отдельной веткой:8 тестов/599 проверок и исходный сценарий на48 шагов прошли.
Правила забега не менялись. [Handoff скелета](research/minotaur-2.3-roguelike.md).

## OpenYAMM 1.21 — Windows ZIP готов

Официальный `c24a0aaa6bb6f7956c84beed1bd44c88e62453c4`; баланс сохранён. Формат mod155/official154,
исторический mod143 читается как official142. Новый экран показывает врождённый Lethal Strike.
[Аудит, конфликты и область проверок](research/openyamm-1.21-integration.md).
Локально: unit258/258,49 851 проверка; runtime7/7,163 проверки. Windows CI пройден;
ручная проверка личных сохранений не выполнена.
Пакет `minotaur-1.21-c9949bbc7301-28-1`, исходный код `c9949bbc7301240adda39e1503ff2985729d470b`.
[ZIP, измерения ресурсов и установка](research/windows-1.21-build.md).

> **Историческая сводка на 2026-11-02.** База OpenYAMM v1.20, формат сохранения мода 143 (официальный 142), Lethal Strike имеет ID 49.
> Разделы ниже писались поэтапно, более ранние значения относятся к своей версии. Состояние функций: [ROADMAP](ROADMAP.md).

## Historical OpenYAMM1.20 — Windows ZIP packaged

Official1.20 merged; Minotaur balance unchanged. Reagent/bottle stacks50 retain native multi-cell geometry.
Only insufficient HD footprints are enlarged, per user approval; icons are never shrunk for stacking.
Safe old-layout repair retains overflow. Mod143 reads prior mod140/132 and official schemas.
[Integration, compatibility and test scope](research/openyamm-1.20-stack-geometry.md).
[Successful Windows ZIP and installation](research/windows-1.20-build.md). Manual campaign/visual retest pending.

## Historical1.18 package

## Current OpenYAMM1.18 update

Merged official1.18 without changing Minotaur balance. Ordinary reagents stack to50;
RMB supplements show actual engine stat thresholds and armor/weapon Recovery.
Production1.14 v132 fixture loads; new writer is mod140/upstream139.
156 unit/regression cases and3 native Lethal Strike cases passed on Linux and Windows.
[Windows1.18 package and measurements](research/windows-1.18-build.md):137MiB update,9 changed packs,123 reused.
Manual campaign/save/UI retesting remains pending; Minotaur balance is unchanged.
See [current notes](minotaur-1.18.md) for controls, compatibility, known boundaries and manual checks.

## Packaged shared gameplay fixes (2026-10-27)

Alchemy bonus calculation, Levitate hazard protection and Mind Resistance duration passed selected automatic tests
locally after the 2026-10-27 interruption. No Lethal Strike, Axe, Damage Resistance or save schema changes.
See [investigation](research/2026-10-27-gameplay-fixes.md) and
[Windows package/report](research/windows-gameplay-fixes-build.md). Windows packaging and 81 selected tests
are complete; manual gameplay testing remains pending.

# Initial OpenYAMM 1.14 port / Minotaur v0.4 + Luck — previous package

New official1.14 appeared during1.13 validation; exact1.14 now supersedes that unpublished
intermediate port. That initial update targets installed `minotaur-1.10-b7e80f0583df-14-1`.
Installer root detection fixed; Minotaur balance retained. New save OYMINO1/v132 maps to
schema131; production mod95 still explicitly maps to94. [Compatibility](research/openyamm-1.14-compatibility.md).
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
[Compatibility review](research/openyamm-1.13-compatibility.md). Windows packaging and manual gameplay pending.

# Minotaur Rebalance — описание мода

## Текущая база — OpenYAMM1.10 / мод v0.4 + Luck

Точный v1.10:3f06332001c7a841cc2c2d161f192a1252b25713. Баланс мода не меняется.
[Совместимость сейвов1.5/1.7](research/openyamm-1.10-compatibility.md): новая запись OYMINO1/v95.
Сохраняются бонус Удачи, исправления учителей и Stats. [Windows1.10 — скачать](https://github.com/Plane-PPP/openyamm/actions/runs/39941527807/artifacts/12498430051). CI успешен;
ручная проверка новой сборки ожидается.

## Обновления мода — ZIP-патчи

После полной установки1.10 последующие версии выпускаются небольшими ZIP-патчами:
программа и изменившиеся пакеты ресурсов, с повторным использованием остальных файлов.
Распаковать патч в папку игры, открыть появившуюся папку Minotaur-Update и запустить
Apply-MinotaurUpdate.cmd. Сейвы и settings.ini остаются на месте; переносить их при патче не нужно.
[Установка](../packaging/minotaur/README-RU.txt), [подробности](research/minotaur-incremental-updates.md).
Установщик проверен на Windows5.1; [первый ZIP-патч20.3МБ](https://github.com/Plane-PPP/openyamm/actions/runs/40000571371/artifacts/12522948534) выпущен для полной1.10.
Все131 тяжёлых пакетов используются на месте. Ручной игровой прогон ещё ожидается.
Механика игры и формат сейвов не менялись. Онлайн-обновление обычного OpenYAMM оставлять выключенным.

## История — OpenYAMM1.7 / мод v0.4 + Luck

Тег v1.7:069df4a3f63c2dcaeed7b70694529154e7ccc205. Оба исправления встроены.
Все ранги Lethal Strike получают `B=0.5*floor(max(0,Luck)/10)` п.п. к P0.
Текущая Удача90 даёт +4.5 п.п.; затем применяются KL/GIANT и потолок30%.
Axe/DR и остальные коэффициенты сохраняются. [Миграция saves1.5](research/openyamm-1.7-compatibility.md).
[Windows1.7+Luck — скачать](https://github.com/Plane-PPP/openyamm/actions/runs/39898467800/artifacts/12478309627). CI успешен; ручная проверка ожидается.

## История — OpenYAMM1.5 / мод v0.4

Перенос на точный тег1.5:1414884155362e613977a3444a3c7f81ed4ee047.
Hotfix LS-001/LS-002 встроен в ресурсы; коэффициенты мода не меняются.
[Проверка совместимости сохранений](research/openyamm-1.5-compatibility.md).
Готовую [полную Windows-сборку](https://github.com/Plane-PPP/openyamm/actions/runs/39297183309/artifacts/12211627532) ставить отдельно;
перенести копии saves, не старые assets/settings.
Windows job39297183309 успешен; source SHAbad9c27, ручной тест новой сборки ожидается.
Старый hotfix1 на новую сборку не устанавливать. LS-003 пока Planned: тексты не получены.

> **LS-002 исправлен ресурсным hotfix:** четыре строки HP/SP/AC/DR помещены внутри
> прежней рамки, Condition/Quick Spell возвращены на исходные позиции, Earth/Mind/Body
> имеют разные Y. Автоматическая геометрия проверена; пользователь подтвердил исправленную вёрстку.

Мод развивается в `Plane-PPP/openyamm`, ветка `feature/minotaur-rebalance`.
Цель: усилить живучесть минотавра и дать выбор между быстрыми одноручными топорами
и мощным двуручным ударом в MM8. Общие правила Axe используются всеми персонажами,
которые изучили соответствующее мастерство, а не только минотаврами.
Оригинальное поведение MM8 и текущая реализация OpenYAMM не считаются автоматически идентичными:
ниже поведение подтверждено исходниками этого форка.

## Исправления v0.4 — ресурсный hotfix 1

[Скачать ZIP](patches/Minotaur-v0.4-hotfix-1.zip), [инструкция установки и проверки](patches/README.md).
Распаковать в папку openyamm.exe из run38784738765: появится assets/assets.zip, прежний
engine.zip сохраняется. Исправляет учителей и Stats без изменения executable/баланса.
Автотесты22/30155 passed; пользователь подтвердил вёрстку и появление тем; остальные ручные проверки отдельно.

## Уже реализованное физическое сопротивление

Для базового уровня персонажа L:

- Minotaur: `R = min(30, 5 + floor(L / 5))` процентов.
- MinotaurLord: `R = min(30, 5 + floor(L / 5) + 7)` процентов.
- Остальные классы: R = 0.
- После способности: `D_after = floor(max(0, D_before) × (100 − R) / 100)`.
- Предотвращённый урон: `D_before − D_after`; округление входит в эту разницу.

| Класс | Уровень 20 | Уровень 50 |
|---|---:|---:|
| Minotaur | 9% | 15% |
| MinotaurLord | 16% | 22% |

Повышение опыта без тренировки не меняет R. Временный модификатор уровня не используется.
Продвижение добавляет 7 процентных пунктов до общего потолка 30%.
Это проектный баланс, уже реализованный коммитом
`6b87339d57c9c484f92820ec5c2606598681da9d`; он не изменяется в текущем этапе.

Порядок подтверждён `GameMechanics::resolveCharacterIncomingDamage` и общим combat controller:
защита от снарядов → предметный множитель входящего физического урона → проверки иммунитетов
и сопротивления/удачи → Master Plate (половина) либо GM Chain (две трети) → пассивное сопротивление
минотавра → применение к HP. Промежуточные целочисленные округления сохраняются.
Пассивная способность не применяется к заклинаниям других типов, падениям или прямым изменениям HP,
которые обходят этот путь. Физические melee/projectile/party-wide попадания используют общий расчёт.

## Диагностика сопротивления

```text
config set minotaur_damage_trace true
config get minotaur_damage_trace
config set minotaur_damage_trace false
```

Настройка: `[debug] minotaur_damage_trace=false` по умолчанию в `settings.ini`.
Файл: `logs/combat_trace.log` относительно рабочего каталога; путь меняется через
`[logging] combat_trace_file`. Общий `combat_trace` включать не требуется.
Сохраняйте `combat_trace_append=true`, чтобы переключение настроек не стирало предыдущую запись.
В консоль попадания не печатаются.

`minotaur_damage` содержит имя/класс/уровень, источник и тип атаки, `before_passive`,
`passive_percent`, `passive_prevented`, `after_passive`, `final_damage`, `hp_damage`, `applied`.
`passive_reached=false` означает, что ранний выход обошёл пассивную способность;
предотвращённый ею урон тогда нулевой. При debug immortality рассчитанный урон и потеря HP различаются.
Промахи и уклонения не являются попаданиями и не записываются этим каналом.

Ранее выполнены 7 тестов / 1146 проверок и синтаксическая проверка GameApplication.cpp.
Это результаты предыдущего этапа, не свидетельство ручной проверки в игре или Windows-сборки.
Доступные ручные испытания Windows build #3 позднее подтверждены пользователем:
[CHANGELOG](../CHANGELOG.md#minotaur-windows-build-3--ручные-испытания). Это не полная проверка мода.

## Подготовка тестовых персонажей

Используйте отдельное тестовое сохранение. `player add Minotaur Test` создаёт персонажа уровня 1,
если партия не заполнена. `goto` принимает числовой ID карты, а не имя файла.
На карте 1 (`goto 1`, дождаться загрузки) `event 167` даёт каждому члену партии 100000 XP за вызов.
Он также меняет квест освобождения Shalwend и добавляет золото: это не нейтральный XP-редактор.
Для уровня 20 нужны суммарно 190000 XP, для 50 — 1225000 XP.

Для тренировки: `gold set 1000000`, `goto 6`, затем Assassin's School (`event 187` на карте 6).
Выбрать минотавра и тренировать до нужного уровня; лимит этого зала — 200.
Для продвижения на карте 1: `qbit set 1545`, `event 740`. Флаг сам по себе класс не меняет.
Для очков навыков выбрать портрет, на карте 1 повторять `qbit clear 268`, `event 497`:
это +2 очка при базовой Luck ≥13. `event 102` повышает базовую удачу на 2 до порога 16.
При Luck ≥20: `qbit clear 269`, `event 498` даёт +5 очков.
Локальные события имеют приоритет над глобальными; ID действуют в указанном контексте карты.

Новая debug-сессия с `[debug] preseed_party=true`, `party_seed_roster_id=29`,
`[startup] start_in_main_menu=false`, пустым `save_file` содержит Ulbrecht во втором слоте:
MinotaurLord, уровень 50, XP 1225000, Axe GM10, Plate Master7, свободных очков 0.
ID 5 даёт Arius (Minotaur5), 13 — Thanys (Minotaur15), 21 — Rionel (MinotaurLord30).
Это не изменение уже загруженного сохранения. Готового минотавра уровня 20 в roster нет.
Уровень навыка повышается очками, мастерство приобретается у учителей отдельно.
Для Master/GM обычно нужны ранг 7/10 и предыдущая ступень; дополнительные требования зависят от навыка.

## Реализованный Axe

Это принятые балансные решения мода, реализованные в общих механиках OpenYAMM:

| Ступень | Поведение |
|---|---|
| Normal | Существующий бонус атаки Axe сохраняется. |
| Expert | Существующее снижение Recovery на эффективный уровень навыка ведущего оружия сохраняется. |
| Master | Существующий бонус физического урона Axe сохраняется; одноручный топор разрешён в off-hand. |
| Grandmaster, одноручный | Дополнительное −Axe Recovery за одно melee-действие. |
| Grandmaster, двуручный | Гарантированное ×2 полной физической части удара по противнику. |

Старый GM Axe в этом форке при успешной процентной проверке уровня навыка устанавливал
`halveTargetArmorClass`: временно половинил AC цели на `Axe × 60` секунд.
Новый GM полностью заменяет этот эффект. Предметные эффекты изменения AC, Sword/Dagger/Mace
и их собственные проверки не изменены. Новая специализация не делает дополнительного RNG-броска.

### Две руки и экипировка

Одноручный топор (`equipStat=Weapon`) разрешён слева с Master Axe, так же как Sword с Master
и Dagger с Expert. До Master запрос левой руки использует обычный вариант основной руки;
он не даёт скрытого разрешения off-hand. Двуручный топор (`Weapon2`) остаётся оружием основной руки.
Двуручное оружие исключает оружие во второй руке, прежние требования навыков/классов сохраняются.

Axe+Axe, Axe+Sword и Axe+Dagger разрешены в обоих порядках при нужном мастерстве каждого
оружия слева. Экипировка хранится в существующих слотах; формат сохранения не изменяется.
Классовые/расовые потолки сохранены: Minotaur (race 3) имеет Axe до Master, MinotaurLord — до GM.
Sword у обоих ограничен Expert, Dagger доступен с Expert. Поэтому обычный минотавр может
держать Sword справа и Master Axe слева, но Axe справа + Sword слева требует недоступного
ему Master Sword. Общая матрица обоих порядков тестируется с заданными допустимыми мастерствами,
а не через повышение классовых потолков.

Mace разрешён только справа: Mace справа + Axe слева работает при Master Axe, а Axe справа + Mace слева запрещён,
потому что `ItemRules::wield` не разрешает Mace в off-hand. Покрыто автоматическими тестами; в игре не проверялось.
Для ручной проверки перетащить оружие на соответствующую половину куклы персонажа,
сохранить, загрузить и проверить обе руки и характеристики.

### Recovery

Движок использует для двух оружий более медленное **базовое** Recovery, до применения бонусов.
Основная рука выигрывает при равенстве. Базы: Axe 100, Sword 90, Mace 80, Dagger 60 ticks.
Поэтому Axe ведёт Recovery в перечисленных смешанных парах независимо от порядка рук.
Expert-бонус берётся только от выбранного ведущего оружия, не от обеих рук.

Для melee:

```text
R_before_GM = base_weapon + shield_penalty + armor_penalty
              − Speed_bonus − Expert_weapon_bonus − Armsmaster_bonus − other_reductions
GM_bonus = effective_Axe, если GM и хотя бы один разрешённый одноручный Axe; иначе 0
R_after_GM = R_before_GM − GM_bonus
R_final = max(30, R_after_GM)
Recovery_seconds = R_final / 60
```

`effective_Axe` — изученный ранг плюс существующие `skillBonus` (предметы и другие источники
движка); мастерство берётся из изученного навыка. GM10/20/30 добавляет −10/−20/−30 ticks.
При ведущем Axe сохраняется Expert −Axe, то есть суммарный вклад самого Axe равен −2×Axe.
Без других модификаторов это соответственно 80/60/40 ticks для GM10/20/30.
Для двух Axe дополнительный бонус остаётся одним, а не двумя.

Speed использует существующую нелинейную таблицу `parameterBonus`, а не числовой стат напрямую.
Armsmaster снижает Recovery на эффективный ранг, GM Armsmaster — на удвоенный ранг.
Haste даёт существующее снижение 25 ticks через `attackRecoveryReductionTicks`;
предметные и прочие прежние модификаторы сохраняются. Нижний melee-предел — 30 ticks (0,5 секунды).
Двуручный топор нового снижения не получает: его Expert Recovery остаётся прежним.
Новый GM-бонус не применяется к заклинаниям, стрелам и другим режимам атаки.

### Полный физический урон двуручного GM Axe

Урон оружия включает физический модификатор самого оружия и его диапазон кубиков.
К нему добавляются Might (`parameterBonus`), существующий Master Axe (+эффективный Axe),
Armsmaster (Master +ранг, GM +2×ранг), физические зачарования, постоянные/магические
бонусы ближнего боя. В смешанной паре бонус навыка к урону определяется **основной рукой**:
Master Axe прибавляет ранг, когда Axe справа; топор слева добавляет свой урон оружия,
но не второй бонус Master Axe. Общий Armsmaster применяется один раз. Might и Armsmaster учтены до нового множителя.

В существующем контроллере elemental входит в общий бросок урона и затем отделяется.
Поэтому точка удвоения находится **после** существующих модификаторов удара и множителя
предмета против вида монстра, но **до** отдельных проверок сопротивлений цели:

```text
physical_before = max(0, total_melee_damage − elemental_total)
GM_multiplier = 2 для двуручного Axe с GM и Physical; иначе 1
physical_after = physical_before × GM_multiplier
final_physical = existing_target_resistance(physical_after)
final_total = final_physical + отдельно обработанные elemental-компоненты
```

Удвоение целочисленное, без округления или проверки шанса; каждый физический компонент
проходит защиты ровно один раз. На предельных целых значениях новый множитель насыщается
до вместимости `int`, оставляя место elemental-компонентам. Обычное округление/случайные
проверки сопротивлений остаются прежними. AC по-прежнему влияет на попадание.

Одноручные Axe не получают ×2. Магические компоненты зачарований и отдельные on-hit эффекты,
заклинания и independent damage не удваиваются. Превращённый предметным эффектом
в Irresistible удар также не считается физическим. Recovery двуручного Axe не меняется.
Сравнение с тройным уроном Dagger не используется как шаблон: новая механика множит
именно всю отделённую физическую часть, а правила Dagger остаются прежними.
Показанный в листе персонажа исходный диапазон урона остаётся до применения к конкретной цели;
фактическое удвоение видно в боевом логе.

## Диагностика Axe

```text
config set axe_damage_trace true
config get axe_damage_trace
config set axe_damage_trace false
```

В `settings.ini`: `[debug] axe_damage_trace=false` по умолчанию. Канал независим от
`combat_trace` и `minotaur_damage_trace`, использует тот же файловый sink и путь
`[logging] combat_trace_file` (по умолчанию `logs/combat_trace.log`).
Для сохранения записей при переключении использовать `combat_trace_append=true`.
Во время игры открыть файл в текстовом редакторе; строки сбрасываются в файл сразу.
Новый executable нужен для новых команд настройки; старый Windows-пакет изменений не содержит.

Одна строка `axe_attack` объединяет урон и Recovery одного melee-действия с Axe в любой руке:
имя/класс/уровень, эффективный Axe и числовое мастерство (1 Normal, 2 Expert, 3 Master, 4 GM),
ID/имена/тип обоих оружий, `two_handed_axe`, цель, попадание и `raw_damage`.
Бонусы: `might_bonus`, `armsmaster_bonus`, `weapon_skill_bonus`, `enchantment_total_bonus`,
`physical_enchantment_bonus`, `flat_bonus`, `weapon_min/max`, `target_multiplier`.
Физический урон: `physical_before_gm`, `gm_multiplier`, `physical_after_gm`,
`final_physical_damage`; магическая часть отдельно в `elemental_before_resistance`.
Recovery: `recovery_before_gm`, положительная величина снижения `gm_recovery_bonus`,
`recovery_after_gm`, `final_recovery_ticks`, `final_recovery_seconds`.

`damage_resolved=false` означает, что действие не дошло до нанесения урона противнику
(например, промах или взмах без цели); нулевые промежуточные поля тогда не являются попаданием.
Recovery записывается и для таких действий. Диагностика только читает уже рассчитанные данные,
не делает RNG-бросков и не изменяет партию или боевую механику.

## Статусы проверки

| Функция | Исходники / автоматические проверки | Ручная проверка Windows |
|---|---|---|
| Пассивное сопротивление | Реализовано; формула сохранена, регрессионные тесты проходят | Build #3: минотавр против стрекоз на Emerald Island, формула подтверждена по логам |
| minotaur_damage_trace | Сохранён, независимость и инвариантность проверяются | Логи изучены пользователем; полный диагностический охват не заявляется |
| Master Axe off-hand | Реализован; пары, ограничения и save/load проверяются | Build #3: два топора, экипировка и кукла подтверждены; смешанные пары/save-load ещё проверить |
| GM одноручный Recovery | Реализован; уровни/пары/Speed/Armsmaster/Haste/минимум проверяются | Build #3: дополнительные bonuses подтверждены по логам; полная матрица ещё проверить |
| GM двуручный физический ×2 | Реализован; полный урон, elemental и сопротивления проверяются | Build #3: двуручные топоры и ×2 подтверждены; все цели/зачарования ещё проверить |
| axe_damage_trace | Реализован; settings/save, реальные строки и неизменность состояния проверяются | Логи Axe/Recovery использованы; полное ручное покрытие не заявляется |
| Тексты навыка / пакет документации | Обновлены; Actions #3 упаковка успешна | Новые тексты Axe видны в игре; состав документации установленного ZIP отдельно не сверялся |

Команды воспроизведения и окончательные результаты текущего прогона — в `BUILD-NOTES.md`.
Headless-проверка использует реальный общий контроллер атаки; графика, звук и представление
не запускаются. Отдельно требуются игровая проверка куклы/off-hand, анимаций, учителей,
интерфейсных текстов и загруженных Windows assets за пределами подтверждённых выше результатов.
Актуальная новая механика описана ниже: Lethal Strike v0.4. Identify Monster и бестиарий Deferred.

## Lethal Strike v0.4 — Implemented

> Известное ограничение, Deferred / Low Priority: взаимодействие со специальными защитами не уточнено.
> [Контракт](design/death-strike.md), [материалы](design/lethal-strike-protection-task.md).

Полный контракт: [дизайн](design/death-strike.md). Это единственное название нового навыка.
Class Minotaur / MinotaurLord получают Normal1 бесплатно сверх старых навыков. Другие классы,
включая персонажей другой профессии с расой Minotaur, не получают его. Создание, seed/roster,
найм и старые saves используют идемпотентную выдачу; существующие значения не сбрасываются.
Minotaur может обучиться до Master, Lord — до GM. Продвижение не выдаёт GM автоматически.

| Ранг | P0 в процентах |
| --- | --- |
| N | 0.60×S + B |
| E | 0.90×S + 0.56×V + B |
| M | 1.10×S + 0.64×V + B |
| GM | 1.30×S + 0.72×V + B |

B=`0.5*floor(max(0,currentLuck)/10)` п.п.; Luck90 даёт +4.5 п.п.
S/V — базовые Lethal Strike / Perception, без предметов. Ранг Perception значения не имеет;
нет Perception — V=0. Identify Monster не участвует. `delta=PL-ML`;
KL=`min(1.4,1+delta/60)` при delta≥0, иначе `30/(30+1.5*abs(delta))`.
Итог=`min(30,P0*KL*KG)`, дробная точность. NORMAL: KG=1 приHP>0;
GIANT: KG=1 только при `0<5*HP<3*maxHP`, иначе0. Ровно60% запрещено, ниже60% штрафа нет.
Одна проверка после обычного успешного melee любого оружия/Unarmed, включая dual wield;
не для стрельбы/магии/miss/objects/обычного убийства. Не добавлено иммунитетов по природе существа.

**LS-001 исправлен ресурсным hotfix:** все три темы имеют корректную схему и загружаются.
Исходная Windows-сборка без патча содержит дефект. Прежние услуги учителей сохранены:

| Lethal Strike | Учитель | Место | Требования | Команды посещения |
| --- | --- | --- | --- | --- |
| Expert | Silk Nightwalker, Expert Perception | Alvar, Nightwalker Cottage | LS4 Normal,2000 gold | `goto 3`, дождаться загрузки, `event 31` |
| Master | Robert Morningstar, Master Mace | Garrote Gorge, Morningstar Residence | LS7 Expert,5000 gold | `goto 5`, дождаться загрузки, `event 13` |
| GM | Garic Senjac, GM Axe | Balthazar Lair, Senjac's House | LS10 Master,MinotaurLord,8000 gold | `goto 35`, дождаться загрузки, `event 225` |

Senjac доступен после спасения минотавров/QBit23. В тестовой копии save можно выполнить
`qbit set 23`. Expert/Master у прежних Axe-учителей Herald/Jasp удалены, их Axe сохранён.
Автотест проверяет реальные загруженные темы, действие диалога, оплату/повышение через него
и cap GM; ручная проверка новой конфигурации пользователем ещё не выполнена.

### Быстрый тест в отдельном сохранении

Открыть консоль, выбрать портрет нужного персонажа:

```text
player add Minotaur LethalTester
player level 50
skill set LethalStrike 10 2
skill set Perception 10 1
config set lethal_strike_trace true
config get lethal_strike_trace
```

`skill set <canonical-name> <level1–63> <mastery1–4>` — явная тестовая команда, без расхода очков.
Она проверяет class/race cap; GM для обычного Minotaur будет отклонён. Для теста Lord:

```text
player class MinotaurLord
skill set LethalStrike 10 4
skill set Perception 10 1
```

`player class` меняет класс выбранного персонажа для теста, не выполняет квест продвижения.
Обычное продвижение и учителей также проверить в игре; старые квестовые команды приведены выше.
Повышение через Skills должно списывать новый численный уровень очков:1→2 стоит2,2→3 стоит3.
Остальные навыки, число свободных очков при стартовой выдаче и LS после продвижения не теряются.

Для максимальной заметности экспериментальной механики: S20/V20/GM, итоговый cap30%.
При S10/V10/Expert RMB обязан показывать `Base Lethal Strike Chance: 14.60%`.
Повысить LS или Perception и снова открыть RMB: строка должна обновиться. При P0>30 показывается
сам P0; ограничение30% применяется к итоговому шансу. Без навыка положительного P0 нет.

Наносить обычные melee-атаки, включая Unarmed, двуручный Axe, два Axe и допустимую смешанную пару.
При срабатывании увидеть `<имя> delivers a Lethal Strike!`. Это стандартная status bar с High priority
на4секунды: следующий обычный урон не должен её мгновенно затирать. Сообщение появляется один раз,
только если мгновенная смерть реально обработана. Смерть от обычного урона отдельного сообщения не даёт.
Статус не требует show_hits=true; при его отключении LS остаётся видимым.

### GIANT и точная граница60%

Отключить bolster для простого численного опыта существующей опцией профиля, либо использовать
фактические maxHP/Level из trace. Создать одного Green Dragon (ID70, базовые maxHP700):

```text
actor spawn 70 1
```

Actor index и template ID — разные вещи. Первый наведённый melee с trace записывает `actor_index`.
Далее использовать полученный индекс N (в командах заменить N числом):

```text
actor health N 420
lethal chance N
actor health N 419
lethal chance N
```

`lethal chance` читает реального actor и печатает HP/maxHP, актуальный Level, категорию, P0 и шанс,
не делает RNG и не наносит урон. При420/700 шанс0, при419/700 полный min(30,P0×KL).
При bolster рассчитать границу по фактическому maxHP; точное60% целочисленно существует при maxHP кратном5.
В самом бою порог проверяется **после** обычного урона: старт при420 ещё может разрешить LS,
если обычный удар опустил HP ниже420 в этом же действии. Сверять `hp_after` в trace, а не стартовое HP.
Установка HP не меняет maxHP, не оживляет мёртвого actor и не выдаёт XP/добычу.

Проверить NORMAL-переопределения28–33,58–63,76–81,91–93,106–108 при полном HP;
Phoenix130–132 и Devil220–222 должны иметь GIANT. Остальной утверждённый реестр —
[CSV](research/lethal-strike-classification.csv). Unknown/custom template получает NORMAL и warning в trace.

### Диагностика

```text
config set lethal_strike_trace true
config set lethal_strike_trace false
config set minotaur_damage_trace true
config set axe_damage_trace true
```

По умолчанию все выключены. LS использует существующий sink `[logging] combat_trace_file`,
обычно `logs/combat_trace.log`; общий combat_trace включать не требуется.
Пример формата (числа/ID условны, не запись измеренного боя):

```text
[CombatTrace] lethal_strike action_id=17 member_name="LethalTester" member_class="MinotaurLord" member_level=50 skill=10 mastery=4 perception=10 actor_index=9 monster_id=70 monster_name="Green Dragon" monster_level=70 category=GIANT unknown_template=0 hp_before=430 hp_after=410 max_hp=700 luck=0 luck_bonus=0 P0=20.2 KL=0.5 KG=1 chance=10.1 roll=3.25 success=1 death_processed=1 skip=""
```

Miss/ordinary_kill/no_actor_target/no_skill/giant_hp_threshold/death_rejected объясняют пропуск;
`roll=none` означает отсутствие броска. `hp_after` — после обычного урона, до Lethal Strike.
`unknown_template` сопровождается warning. Выключение trace не меняет RNG/урон/Recovery/результат.
Успешный LS также записывается при общем combat_trace даже без отдельного канала.

### Stats и русские тексты

Под Armor Class расположена Damage Resistance: Minotaur10/20/50 =7/9/15%; Lord20/50 =16/22%;
другие классы0%. Значение использует действующую боевую функцию и меняется после уровня/продвижения.
RMB поясняет физический урон, отсутствие защиты от магии/стихий и предел30%.
Проверить отсутствие наложения с Condition/Quick Spell и работу прежних RMB остальных характеристик.

```text
config set minotaur_russian_text true
config set minotaur_russian_text false
```

Опция переводит новые mod-тексты, не весь UI. При Expert S10/V10/Luck0–9 русский P0: `Базовый шанс смертельного удара: 14,60%`;
боевое сообщение: `<имя> наносит смертельный удар!`. Английский остаётся значением по умолчанию.

### Совместимость и статусы

> Исторические номера ниже относятся к OpenYAMM 1.10. В OpenYAMM 1.20 Lethal Strike получил ID 49, формат мода — 143.
> Таблица соответствий: `saveSchemaVersion` в `game/maps/SaveGame.cpp`.

Навыки сохраняются строковыми ключами; существующие ID0–39 не сдвинуты, LS добавлен как40.
Новый mod-format95 с сигнатурой OYMINO1 хранит состояние upstream94 и cached combat Level.
Production mod1.7/v94 читается как upstream93+combat Level.
Production mod1.5/v89 читается как upstream88+combat Level с миграцией журнала.
Читаются старый mod-v85 и официальные форматы до94, включая оба варианта85;
для официальных старых saves уровень монстра восстанавливается через bolster. Старые executable не читают новый mod-format;
использовать копии тестовых сохранений. Способность в старых active/reserve персонажах добавляется
при гидратации один раз; существующий прогресс сохраняется.

Automatically tested и Windows packaging перечислены в [BUILD-NOTES](../BUILD-NOTES.md).
Новые звуки/анимации/GUI и частота LS требуют ручного прогона пользователем. Новый билд не помечается
Manually tested до такого прогона. Identify Monster/его caps/UI и бестиарий не изменены и Deferred.

## Следующая сборка: тексты и навигация учителей

Пользователь составит тематические тексты по рангам. Добавить отдельные подсказки с именем
и местом следующего специалиста — [LS-003](research/lethal-strike-teacher-dialogue-followup.md). Пока Planned, не Implemented.
Исправления hotfix1 уже в исходных ресурсах и войдут в engine.zip следующего полного пакета
из feature/minotaur-rebalance; отдельно ставить старый hotfix на новый пакет не потребуется.
