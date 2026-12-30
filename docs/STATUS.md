# Состояние перевода для Factorio 2.1

Пакет **1.14.1** проверен 30 декабря 2026 года на Factorio **2.1.28** со Space Age.
В исходной подборке 163 ZIP. Один из них — старый перевод 1.10.1.
Для остальных 162 модов сверены версии в `info.json` и все переданные файлы
`locale/en` и `locale/ru`. В списке ниже указаны установленные версии.
Наличие ZIP не показывает, включён ли мод в игре.

| Что получает игрок | Модов | Ключей пакета |
|---|---:|---:|
| Перевод игрового текста, дополнения и исправления | 113 | 4004 |
| Только перевод названия или описания в меню | 41 | 81 |
| Достаточно встроенной локализации | 8 | 0 |
| **Вся подборка** | **162** | **4085** |

Ещё 398 строк относятся к шести модам вне этой подборки. Во всём пакете
4 483 уникальных ключа в 163 файлах и 160 необязательных зависимостей.
Итого 117 модов с переводом игровых строк и 43 с переводом карточек.
По сравнению с локальной сборкой 1.14.0 добавлены 552 игровые строки
и описание Bottleneck Lite. Ещё пять строк в карточках модов обновлены.
Одна строка может содержать целую страницу Информатрона.

## Установка

Обновите пакет через меню модов. Для ручной установки закройте игру
и замените прежнюю версию в папке `mods` на
[`ru-planets-and-more_1.14.1.zip`](https://github.com/derneder/ru-planets-and-more/releases/download/v1.14.1/ru-planets-and-more_1.14.1.zip)
без распаковки. Включите перевод в меню
модов и выберите русский язык. В Windows стандартный путь —
`%APPDATA%\Factorio\mods`. Настройки и список модов заменять не требуется.

Для Factorio 2.0 сохранён [выпуск 1.12.0](https://mods.factorio.com/mod/ru-planets-and-more/downloads).
В версии 2.1 перевод ориентирован на `dea-dia-system-beomyo`,
`metal-and-stars-beomyo`, `terrapalus-updated` и
`slp-dyson-sphere-reworked-fork`. Оригинальные версии модов для 2.0
и Planet Arrakis остаются в [архиве ветки 2.0](../legacy/2.0).

## Вычитка встроенного перевода в 1.14.1

Все 1 264 непустые игровые строки 17 модов сверены с английским оригиналом.
В таблице учтены изменения текста и оформления. Названия и описания
в меню модов в эти числа не входят. Остальные 712 строк по-прежнему
берутся из локализаций авторов.

| Мод | Проверено | Исправлено | Пример правки |
|---|---:|---:|---|
| [alien-biomes](../mod/locale/ru/alien-biomes.cfg) | 275 | 119 | Согласование названий биомов и цветов, замедление на разных покрытиях |
| [Better-Planets](../mod/locale/ru/better-planets.cfg) | 62 | 19 | Расположение планет, орбиты и направления переходов через врата |
| [BottleneckLite](../mod/locale/ru/bottlenecklite.cfg) | 19 | 11 | Цвета состояний машин и подсказки для буров |
| [cargo-ships-floating-electric-pole](../mod/locale/ru/cargo-ships-floating-electric-pole.cfg) | 5 | 3 | Настройки опор на Фульгоре и Аквило |
| [castra-prime](../mod/locale/ru/castra-prime.cfg) | 184 | 56 | Радар-глушитель, исследования и сообщения о действиях противника |
| [celestial-weather-additions-updated](../mod/locale/ru/celestial-weather-additions-updated.cfg) | 287 | 107 | Названия планет, интенсивность эффектов и отступы вложенных настроек |
| [ChangeInserterDropLane](../mod/locale/ru/changeinserterdroplane.cfg) | 9 | 3 | Ближняя и дальняя полосы конвейера |
| [color-coded-pipe-planner](../mod/locale/ru/color-coded-pipe-planner.cfg) | 12 | 7 | Подбор цвета и отмена заданий на окрашивание |
| [even-distribution-updated](../mod/locale/ru/even-distribution-updated.cfg) | 58 | 27 | Параметр количества магазинов, лимиты и очистка инвентаря |
| [Flare Stack](../mod/locale/ru/flare-stack.cfg) | 21 | 14 | Единицы скорости сжигания, описания установок и технологий |
| [flib](../mod/locale/ru/flib.cfg) | 8 | 1 | Пояснение к окну перевода словарей |
| [flow-config](../mod/locale/ru/flow-config.cfg) | 10 | 6 | Ошибки при соединении труб и исключения |
| [rigor-module](../mod/locale/ru/rigor-module.cfg) | 49 | 13 | Расчёт вероятности, лимит рецептов и подпись всплывающей подсказки |
| [snouz_better_substation](../mod/locale/ru/snouz-better-substation.cfg) | 4 | 2 | Название и описание технологии электроснабжения |
| [squeak-through-2](../mod/locale/ru/squeak-through-2.cfg) | 27 | 16 | Предупреждение о действии настройки на всю цепочку улучшений |
| [terrapalus-updated](../mod/locale/ru/terrapalus-updated.cfg) | 229 | 143 | УФ-оборудование, зарядные станции и генерация местности |
| [VehicleSnap](../mod/locale/ru/vehiclesnap.cfg) | 5 | 5 | Единое обозначение выравнивания курса |
| **Всего** | **1 264** | **552** | |

В Flare Stack и Cerys общие ключи названий факельной и вентиляционной
башен. Встроенный перевод у обоих модов совпадает и оставлен без изменений.
Из 41 мода, для которых пакет переводит только карточки, у 40 в переданных
файлах нет игровых строк на английском или русском. У Moshine Assets
есть 28 русских игровых строк без английского оригинала.

## Другие изменения для Factorio 2.1

- Энеас 1.0.10 получил 65 недостающих строк. Сверены 377 ключей диалогов,
  71 ключ Информатрона и 379 ключей основного файла. Учтены общие названия
  ремонтных комплектов из базовой игры и перевода Лигнумиса.
- Для Эгиды и Белликоса переведены все 229 игровых строк. В «Металле и звёздах»
  добавлены глубинное золото, настройка лабораторий и перевод 86 названий
  рецептов, оставшихся английскими в русской локали.
- Дополнены Мараксис, Мурия, Щербин, Рубия и другие планеты. В серии
  Astrarium дополнены названия в меню и уточнены настройки звёздных систем.
- Исправлены ссылки на броню МК3 и МК4 в Krastorio 2 Spaced Out, пустые
  названия рецептов и описания поездов MAGLEV при совместной загрузке
  Мошайна и Space Trains, ссылка на медные детали в Рубии без ESI.
- В описаниях лаборатории Корунда использовались разные значения расхода
  пакетов. Текст уточнён по [прототипу версии 1.0.51](https://github.com/ZacharyDK/Corrundum/blob/77d22bfbb34e3cdea0d1c043d933baed0b82bcda/corrundum/prototypes/entities.lua#L632).
- Переведены параметры Helmod, освещения лабораторий, транспорта,
  дронов, логистики и боевых технологий. В Flow Control 3.2.4 вместо
  немецкого текста в папке `ru` теперь виден русский.

## Проверка и ограничения

- Проверены 162 описания модов, 155 английских и 108 русских файлов CFG.
  В карточках используются фактические ID. В исходниках Cold Biters и
  портов Schall сохранились прежние ключи названий. Они не требуются
  для карточек установленных версий.
- Factorio 2.1.28 в режиме headless загрузила реальные метаданные и
  локализации всех 162 модов, пакет перевода и временный проверочный мод.
  Для проверки через `--dump-prototype-locale` созданы тестовые предметы
  и 32 временные привязки клавиш. Проверка 13 001 ключа прошла без
  расхождений. В проверку вошли все 4 483 ключа пакета.
  Проверены также подстановки названий предметов, сущностей и клавиш.
- В отдельной проверке со Space Age и переводом создана новая карта,
  загружена тестовая карта из Factorio 2.0.77 с переводом 1.10.1
  и выполнено 180 игровых тактов.
- С полным модом Even Distribution Updated 1.0.3 проверены 33 варианта
  подсказок о топливе и боеприпасах. Также загружена тестовая карта
  из Factorio 2.0.77 с Even Distribution 2.0.2 и выполнено 180 игровых тактов.
  Игровое сохранение пользователя и полный код всей сборки не проверялись.
- У локализаций общее пространство имён. Например, Парацельсин задаёт
  особые описания солнечной матрицы и аккумулятора, Энеас переименовывает
  строительного дрона, а Мошайн меняет названия поездов. Перевод проверен
  для указанного сочетания версий. При отключении части модов подписи могут
  измениться. Для `technology-description.legendary-quality` оставлена
  общая подсказка игры без дополнительного условия Мараксиса.
- Проверка касается строк CFG. Тексты, которые моды создают в Lua,
  размещение подписей на экране и совместимость игровой логики требуют
  проверки в игре со всей сборкой.

## Игровые тексты и исправления

| Мод | Версия | Ключей в пакете | Файлы перевода |
|---|---|---:|---|
| [Accumulator-V2](https://mods.factorio.com/mod/Accumulator-V2/downloads) | 1.0.9 | 8 | [accumulator-v2.cfg](../mod/locale/ru/accumulator-v2.cfg) |
| [alien-biomes](https://mods.factorio.com/mod/alien-biomes/downloads) | 0.8.1 | 121 | [alien-biomes.cfg](../mod/locale/ru/alien-biomes.cfg) |
| [ArmouredBiters](https://mods.factorio.com/mod/ArmouredBiters/downloads) | 2.1.0 | 4 | [armouredbiters.cfg](../mod/locale/ru/armouredbiters.cfg) |
| [AutoDeconstruct](https://mods.factorio.com/mod/AutoDeconstruct/downloads) | 1.1.4 | 3 | [autodeconstruct.cfg](../mod/locale/ru/autodeconstruct.cfg) |
| [automatic-station-painter](https://mods.factorio.com/mod/automatic-station-painter/downloads) | 2.1.0 | 4 | [automatic-station-painter.cfg](../mod/locale/ru/automatic-station-painter.cfg) |
| [automatic-underground-pipe-connectors](https://mods.factorio.com/mod/automatic-underground-pipe-connectors/downloads) | 2.1.3 | 4 | [automatic-underground-pipe-connectors.cfg](../mod/locale/ru/automatic-underground-pipe-connectors.cfg) |
| [Automatic_Train_Painter](https://mods.factorio.com/mod/Automatic_Train_Painter/downloads) | 2.1.0 | 39 | [automatic-train-painter.cfg](../mod/locale/ru/automatic-train-painter.cfg) |
| [barreling-group2](https://mods.factorio.com/mod/barreling-group2/downloads) | 0.6.0 | 3 | [barreling-group2.cfg](../mod/locale/ru/barreling-group2.cfg) |
| [bellicos-and-aegis](https://mods.factorio.com/mod/bellicos-and-aegis/downloads) | 1.0.2 | 231 | [bellicos-and-aegis.cfg](../mod/locale/ru/bellicos-and-aegis.cfg) |
| [Better-Planets](https://mods.factorio.com/mod/Better-Planets/downloads) | 2.0.1 | 20 | [better-planets.cfg](../mod/locale/ru/better-planets.cfg) |
| [Better_Starmap_Background](https://mods.factorio.com/mod/Better_Starmap_Background/downloads) | 2.4.2 | 12 | [better-starmap-background.cfg](../mod/locale/ru/better-starmap-background.cfg) |
| [birdengineer](https://mods.factorio.com/mod/birdengineer/downloads) | 1.0.2 | 6 | [birdengineer.cfg](../mod/locale/ru/birdengineer.cfg) |
| [bobinserters](https://mods.factorio.com/mod/bobinserters/downloads) | 3.0.0 | 3 | [bobinserters.cfg](../mod/locale/ru/bobinserters.cfg) |
| [BottleneckLite](https://mods.factorio.com/mod/BottleneckLite/downloads) | 1.4.1 | 13 | [bottlenecklite.cfg](../mod/locale/ru/bottlenecklite.cfg) |
| [canal-excavator](https://mods.factorio.com/mod/canal-excavator/downloads) | 1.14.6 | 2 | [canal-excavator.cfg](../mod/locale/ru/canal-excavator.cfg) |
| [cargo-ships](https://mods.factorio.com/mod/cargo-ships/downloads) | 2.1.9 | 26 | [cargo-ships.cfg](../mod/locale/ru/cargo-ships.cfg) |
| [cargo-ships-floating-electric-pole](https://mods.factorio.com/mod/cargo-ships-floating-electric-pole/downloads) | 2.1.0 | 5 | [cargo-ships-floating-electric-pole.cfg](../mod/locale/ru/cargo-ships-floating-electric-pole.cfg) |
| [cargo-ships-oil-rig](https://mods.factorio.com/mod/cargo-ships-oil-rig/downloads) | 2.1.4 | 11 | [cargo-ships-oil-rig.cfg](../mod/locale/ru/cargo-ships-oil-rig.cfg) |
| [carna](https://mods.factorio.com/mod/carna/downloads) | 0.3.35 | 55 | [carna.cfg](../mod/locale/ru/carna.cfg), [carna-aps.cfg](../mod/locale/ru/carna-aps.cfg) |
| [castra-prime](https://mods.factorio.com/mod/castra-prime/downloads) | 0.15.3 | 58 | [castra-prime.cfg](../mod/locale/ru/castra-prime.cfg) |
| [celestial-weather-additions-updated](https://mods.factorio.com/mod/celestial-weather-additions-updated/downloads) | 1.15.1 | 109 | [celestial-weather-additions-updated.cfg](../mod/locale/ru/celestial-weather-additions-updated.cfg) |
| [Cerys-Moon-of-Fulgora](https://mods.factorio.com/mod/Cerys-Moon-of-Fulgora/downloads) | 4.25.1 | 4 | [cerys-moon-of-fulgora.cfg](../mod/locale/ru/cerys-moon-of-fulgora.cfg) |
| [ChangeInserterDropLane](https://mods.factorio.com/mod/ChangeInserterDropLane/downloads) | 1.3.0 | 5 | [changeinserterdroplane.cfg](../mod/locale/ru/changeinserterdroplane.cfg) |
| [Cold_biters](https://mods.factorio.com/mod/Cold_biters/downloads) | 2.3.0 | 23 | [cold-biters.cfg](../mod/locale/ru/cold-biters.cfg) |
| [color-coded-pipe-planner](https://mods.factorio.com/mod/color-coded-pipe-planner/downloads) | 0.2.2 | 9 | [color-coded-pipe-planner.cfg](../mod/locale/ru/color-coded-pipe-planner.cfg) |
| [condensing-agricultural-tower](https://mods.factorio.com/mod/condensing-agricultural-tower/downloads) | 1.1.2 | 16 | [condensing-agricultural-tower.cfg](../mod/locale/ru/condensing-agricultural-tower.cfg) |
| [Construction_Drones_Forked](https://mods.factorio.com/mod/Construction_Drones_Forked/downloads) | 1.1.23 | 30 | [construction-drones-forked.cfg](../mod/locale/ru/construction-drones-forked.cfg) |
| [corrundum](https://mods.factorio.com/mod/corrundum/downloads) | 1.0.51 | 17 | [corrundum.cfg](../mod/locale/ru/corrundum.cfg) |
| [Cosmic-Social-Distancing](https://mods.factorio.com/mod/Cosmic-Social-Distancing/downloads) | 1.2.2 | 4 | [cosmic-social-distancing.cfg](../mod/locale/ru/cosmic-social-distancing.cfg) |
| [Crystalline-Library](https://mods.factorio.com/mod/Crystalline-Library/downloads) | 1.0.2 | 48 | [crystalline-library.cfg](../mod/locale/ru/crystalline-library.cfg) |
| [dea-dia-system-beomyo](https://mods.factorio.com/mod/dea-dia-system-beomyo/downloads) | 0.37.1 | 285 | [dea-dia-system-beomyo.cfg](../mod/locale/ru/dea-dia-system-beomyo.cfg) |
| [disco-science-lite](https://mods.factorio.com/mod/disco-science-lite/downloads) | 0.6.2 | 24 | [disco-science-lite.cfg](../mod/locale/ru/disco-science-lite.cfg) |
| [distribution-request-planner-21](https://mods.factorio.com/mod/distribution-request-planner-21/downloads) | 0.0.6 | 23 | [distribution-request-planner-21.cfg](../mod/locale/ru/distribution-request-planner-21.cfg) |
| [elevated-pipes](https://mods.factorio.com/mod/elevated-pipes/downloads) | 1.5.0 | 4 | [elevated-pipes.cfg](../mod/locale/ru/elevated-pipes.cfg) |
| [enhanced-shadows](https://mods.factorio.com/mod/enhanced-shadows/downloads) | 1.0.6 | 6 | [enhanced-shadows.cfg](../mod/locale/ru/enhanced-shadows.cfg) |
| [est-tiny-storage-tank](https://mods.factorio.com/mod/est-tiny-storage-tank/downloads) | 1.5.2 | 20 | [est-tiny-storage-tank.cfg](../mod/locale/ru/est-tiny-storage-tank.cfg) |
| [even-distribution-updated](https://mods.factorio.com/mod/even-distribution-updated/downloads) | 1.0.3 | 29 | [even-distribution-updated.cfg](../mod/locale/ru/even-distribution-updated.cfg) |
| [far-reach](https://mods.factorio.com/mod/far-reach/downloads) | 2.1.0 | 12 | [far-reach.cfg](../mod/locale/ru/far-reach.cfg) |
| [Flare Stack](https://mods.factorio.com/mod/Flare%20Stack/downloads) | 4.3.1 | 16 | [flare-stack.cfg](../mod/locale/ru/flare-stack.cfg) |
| [flib](https://mods.factorio.com/mod/flib/downloads) | 0.17.2 | 2 | [flib.cfg](../mod/locale/ru/flib.cfg) |
| [Flow Control](https://mods.factorio.com/mod/Flow%20Control/downloads) | 3.2.4 | 9 | [flow-control.cfg](../mod/locale/ru/flow-control.cfg) |
| [flow-config](https://mods.factorio.com/mod/flow-config/downloads) | 3.1.11 | 8 | [flow-config.cfg](../mod/locale/ru/flow-config.cfg) |
| [helmod](https://mods.factorio.com/mod/helmod/downloads) | 2.4.4 | 51 | [helmod.cfg](../mod/locale/ru/helmod.cfg) |
| [Igrys](https://mods.factorio.com/mod/Igrys/downloads) | 1.5.43 | 27 | [igrys.cfg](../mod/locale/ru/igrys.cfg) |
| [Immersive-Space](https://mods.factorio.com/mod/Immersive-Space/downloads) | 1.0.1 | 3 | [immersive-space.cfg](../mod/locale/ru/immersive-space.cfg) |
| [inventory-mover](https://mods.factorio.com/mod/inventory-mover/downloads) | 0.1.7 | 4 | [inventory-mover.cfg](../mod/locale/ru/inventory-mover.cfg) |
| [khaosbioprocessinggroup](https://mods.factorio.com/mod/khaosbioprocessinggroup/downloads) | 2.2.1 | 3 | [khaosbioprocessinggroup.cfg](../mod/locale/ru/khaosbioprocessinggroup.cfg) |
| [koboldengineer](https://mods.factorio.com/mod/koboldengineer/downloads) | 1.0.2 | 6 | [koboldengineer.cfg](../mod/locale/ru/koboldengineer.cfg) |
| [Krastorio2](https://mods.factorio.com/mod/Krastorio2/downloads) | 2.1.4 | 21 | [krastorio2.cfg](../mod/locale/ru/krastorio2.cfg) |
| [Krastorio2-spaced-out](https://mods.factorio.com/mod/Krastorio2-spaced-out/downloads) | 2.0.19 | 4 | [krastorio2-spaced-out.cfg](../mod/locale/ru/krastorio2-spaced-out.cfg) |
| [lamp-post](https://mods.factorio.com/mod/lamp-post/downloads) | 1.0.6 | 5 | [lamp-post.cfg](../mod/locale/ru/lamp-post.cfg) |
| [lex-aircraft](https://mods.factorio.com/mod/lex-aircraft/downloads) | 1.4.0 | 3 | [lex-aircraft.cfg](../mod/locale/ru/lex-aircraft.cfg) |
| [linox](https://mods.factorio.com/mod/linox/downloads) | 1.9.2 | 14 | [linox.cfg](../mod/locale/ru/linox.cfg) |
| [long_stack_inserter](https://mods.factorio.com/mod/long_stack_inserter/downloads) | 1.1.1 | 6 | [long-stack-inserter.cfg](../mod/locale/ru/long-stack-inserter.cfg) |
| [machine-upgrades](https://mods.factorio.com/mod/machine-upgrades/downloads) | 0.69.24 | 12 | [machine-upgrades.cfg](../mod/locale/ru/machine-upgrades.cfg) |
| [maglev-straightaways](https://mods.factorio.com/mod/maglev-straightaways/downloads) | 0.1.3 | 12 | [maglev-straightaways.cfg](../mod/locale/ru/maglev-straightaways.cfg) |
| [manual-inventory-sort](https://mods.factorio.com/mod/manual-inventory-sort/downloads) | 21.3.0 | 26 | [manual-inventory-sort.cfg](../mod/locale/ru/manual-inventory-sort.cfg) |
| [maraxsis](https://mods.factorio.com/mod/maraxsis/downloads) | 1.43.2 | 66 | [maraxsis.cfg](../mod/locale/ru/maraxsis.cfg) |
| [metal-and-stars-beomyo](https://mods.factorio.com/mod/metal-and-stars-beomyo/downloads) | 0.1.23 | 127 | [metal-and-stars-beomyo.cfg](../mod/locale/ru/metal-and-stars-beomyo.cfg) |
| [mferrari_lib](https://mods.factorio.com/mod/mferrari_lib/downloads) | 0.7.9 | 46 | [mferrari-lib.cfg](../mod/locale/ru/mferrari-lib.cfg) |
| [MilitaryMK2SciencePack](https://mods.factorio.com/mod/MilitaryMK2SciencePack/downloads) | 4.3.2 | 18 | [militarymk2sciencepack.cfg](../mod/locale/ru/militarymk2sciencepack.cfg) |
| [minimalist-rails](https://mods.factorio.com/mod/minimalist-rails/downloads) | 2.0.9 | 18 | [minimalist-rails.cfg](../mod/locale/ru/minimalist-rails.cfg) |
| [mining-patch-planner](https://mods.factorio.com/mod/mining-patch-planner/downloads) | 1.7.24 | 4 | [mining-patch-planner.cfg](../mod/locale/ru/mining-patch-planner.cfg) |
| [module-category-defaults](https://mods.factorio.com/mod/module-category-defaults/downloads) | 2.3.0 | 4 | [module-category-defaults.cfg](../mod/locale/ru/module-category-defaults.cfg) |
| [ModuleInserterSimplified](https://mods.factorio.com/mod/ModuleInserterSimplified/downloads) | 2.2.0 | 6 | [moduleinsertersimplified.cfg](../mod/locale/ru/moduleinsertersimplified.cfg) |
| [moon-eneas](https://mods.factorio.com/mod/moon-eneas/downloads) | 1.0.10 | 825 | [moon-eneas.cfg](../mod/locale/ru/moon-eneas.cfg), [moon-eneas-dialogue.cfg](../mod/locale/ru/moon-eneas-dialogue.cfg), [moon-eneas-informatron.cfg](../mod/locale/ru/moon-eneas-informatron.cfg) |
| [Moshine](https://mods.factorio.com/mod/Moshine/downloads) | 1.2.14 | 174 | [moshine.cfg](../mod/locale/ru/moshine.cfg) |
| [Muria](https://mods.factorio.com/mod/Muria/downloads) | 1.12.0 | 24 | [muria.cfg](../mod/locale/ru/muria.cfg) |
| [Paracelsin](https://mods.factorio.com/mod/Paracelsin/downloads) | 1.13.6 | 4 | [paracelsin.cfg](../mod/locale/ru/paracelsin.cfg) |
| [planet-crucible](https://mods.factorio.com/mod/planet-crucible/downloads) | 1.2.22 | 10 | [planet-crucible.cfg](../mod/locale/ru/planet-crucible.cfg) |
| [planet-muluna](https://mods.factorio.com/mod/planet-muluna/downloads) | 2.9.22 | 76 | [planet-muluna.cfg](../mod/locale/ru/planet-muluna.cfg) |
| [planetaris-arig](https://mods.factorio.com/mod/planetaris-arig/downloads) | 1.1.47 | 48 | [planetaris-arig.cfg](../mod/locale/ru/planetaris-arig.cfg) |
| [planetaris-dyes](https://mods.factorio.com/mod/planetaris-dyes/downloads) | 1.0.8 | 80 | [planetaris-dyes.cfg](../mod/locale/ru/planetaris-dyes.cfg) |
| [planetaris-hyarion](https://mods.factorio.com/mod/planetaris-hyarion/downloads) | 1.3.24 | 64 | [planetaris-hyarion.cfg](../mod/locale/ru/planetaris-hyarion.cfg) |
| [planetaris-tellus](https://mods.factorio.com/mod/planetaris-tellus/downloads) | 1.1.19 | 93 | [planetaris-tellus.cfg](../mod/locale/ru/planetaris-tellus.cfg) |
| [PlanetsLib](https://mods.factorio.com/mod/PlanetsLib/downloads) | 2.5.4 | 33 | [planetslib.cfg](../mod/locale/ru/planetslib.cfg) |
| [quality_glassware](https://mods.factorio.com/mod/quality_glassware/downloads) | 0.1.1 | 42 | [quality-glassware.cfg](../mod/locale/ru/quality-glassware.cfg) |
| [QueueToFrontLimited](https://mods.factorio.com/mod/QueueToFrontLimited/downloads) | 2.1.0 | 8 | [queue-to-front-limited.cfg](../mod/locale/ru/queue-to-front-limited.cfg) |
| [RateCalculator](https://mods.factorio.com/mod/RateCalculator/downloads) | 3.4.2 | 5 | [ratecalculator.cfg](../mod/locale/ru/ratecalculator.cfg) |
| [rec-blue-plus](https://mods.factorio.com/mod/rec-blue-plus/downloads) | 1.5.3 | 2 | [rec-blue-plus.cfg](../mod/locale/ru/rec-blue-plus.cfg) |
| [Redrawn-Space-Connections](https://mods.factorio.com/mod/Redrawn-Space-Connections/downloads) | 2.5.4 | 4 | [redrawn-space-connections.cfg](../mod/locale/ru/redrawn-space-connections.cfg) |
| [Return-Inserter](https://mods.factorio.com/mod/Return-Inserter/downloads) | 1.0.2 | 6 | [return-inserter.cfg](../mod/locale/ru/return-inserter.cfg) |
| [rigor-module](https://mods.factorio.com/mod/rigor-module/downloads) | 2.0.4 | 14 | [rigor-module.cfg](../mod/locale/ru/rigor-module.cfg) |
| [Robocharger-Updated](https://mods.factorio.com/mod/Robocharger-Updated/downloads) | 0.0.2 | 14 | [robocharger-updated.cfg](../mod/locale/ru/robocharger-updated.cfg) |
| [RocketCargoInsertion](https://mods.factorio.com/mod/RocketCargoInsertion/downloads) | 1.2.0 | 19 | [rocketcargoinsertion.cfg](../mod/locale/ru/rocketcargoinsertion.cfg) |
| [RPGsystem](https://mods.factorio.com/mod/RPGsystem/downloads) | 2.1.3 | 28 | [rpgsystem.cfg](../mod/locale/ru/rpgsystem.cfg) |
| [rubia](https://mods.factorio.com/mod/rubia/downloads) | 0.69.163 | 64 | [rubia.cfg](../mod/locale/ru/rubia.cfg) |
| [SA-AtomicTank](https://mods.factorio.com/mod/SA-AtomicTank/downloads) | 1.1.2 | 38 | [sa-atomictank.cfg](../mod/locale/ru/sa-atomictank.cfg) |
| [SchallCircuitGroup21](https://mods.factorio.com/mod/SchallCircuitGroup21/downloads) | 2.0.2 | 6 | [schallcircuitgroup21.cfg](../mod/locale/ru/schallcircuitgroup21.cfg) |
| [SchallTransportGroup21](https://mods.factorio.com/mod/SchallTransportGroup21/downloads) | 2.0.3 | 5 | [schalltransportgroup21.cfg](../mod/locale/ru/schalltransportgroup21.cfg) |
| [science-tab](https://mods.factorio.com/mod/science-tab/downloads) | 1.14.3 | 7 | [science-tab.cfg](../mod/locale/ru/science-tab.cfg) |
| [shchierbin](https://mods.factorio.com/mod/shchierbin/downloads) | 0.3.19 | 85 | [shchierbin.cfg](../mod/locale/ru/shchierbin.cfg) |
| [skewer-combustion-furnace](https://mods.factorio.com/mod/skewer-combustion-furnace/downloads) | 1.0.0 | 5 | [skewer-combustion-furnace.cfg](../mod/locale/ru/skewer-combustion-furnace.cfg) |
| [skewer-electrolyzer](https://mods.factorio.com/mod/skewer-electrolyzer/downloads) | 1.0.0 | 5 | [skewer-electrolyzer.cfg](../mod/locale/ru/skewer-electrolyzer.cfg) |
| [skewer-heating-conductor](https://mods.factorio.com/mod/skewer-heating-conductor/downloads) | 1.0.0 | 5 | [skewer-heating-conductor.cfg](../mod/locale/ru/skewer-heating-conductor.cfg) |
| [skewer_planet_vesta](https://mods.factorio.com/mod/skewer_planet_vesta/downloads) | 2.1.37 | 64 | [skewer-planet-vesta.cfg](../mod/locale/ru/skewer-planet-vesta.cfg) |
| [slp-dyson-sphere-reworked-fork](https://mods.factorio.com/mod/slp-dyson-sphere-reworked-fork/downloads) | 1.0.5 | 31 | [slp-dyson-sphere-reworked-fork.cfg](../mod/locale/ru/slp-dyson-sphere-reworked-fork.cfg) |
| [snouz-big-accumulator](https://mods.factorio.com/mod/snouz-big-accumulator/downloads) | 1.2.1 | 5 | [snouz-big-accumulator.cfg](../mod/locale/ru/snouz-big-accumulator.cfg) |
| [snouz-big-solar-panel](https://mods.factorio.com/mod/snouz-big-solar-panel/downloads) | 1.2.2 | 5 | [snouz-big-solar-panel.cfg](../mod/locale/ru/snouz-big-solar-panel.cfg) |
| [snouz_better_substation](https://mods.factorio.com/mod/snouz_better_substation/downloads) | 1.2.2 | 4 | [snouz-better-substation.cfg](../mod/locale/ru/snouz-better-substation.cfg) |
| [SolarMatrix](https://mods.factorio.com/mod/SolarMatrix/downloads) | 1.1.0 | 17 | [solarmatrix.cfg](../mod/locale/ru/solarmatrix.cfg) |
| [spidertron_grid_resize](https://mods.factorio.com/mod/spidertron_grid_resize/downloads) | 2.1.0 | 7 | [spidertron-grid-resize.cfg](../mod/locale/ru/spidertron-grid-resize.cfg) |
| [SpidertronEnhancements](https://mods.factorio.com/mod/SpidertronEnhancements/downloads) | 1.11.0 | 3 | [spidertronenhancements.cfg](../mod/locale/ru/spidertronenhancements.cfg) |
| [SpidertronPatrols](https://mods.factorio.com/mod/SpidertronPatrols/downloads) | 2.7.1 | 4 | [spidertronpatrols.cfg](../mod/locale/ru/spidertronpatrols.cfg) |
| [squeak-through-2](https://mods.factorio.com/mod/squeak-through-2/downloads) | 0.2.1 | 18 | [squeak-through-2.cfg](../mod/locale/ru/squeak-through-2.cfg) |
| [sun_heat_and_cooling](https://mods.factorio.com/mod/sun_heat_and_cooling/downloads) | 1.3.11 | 24 | [sun-heat-and-cooling.cfg](../mod/locale/ru/sun-heat-and-cooling.cfg) |
| [tenebris-prime](https://mods.factorio.com/mod/tenebris-prime/downloads) | 1.3.22 | 16 | [tenebris-prime.cfg](../mod/locale/ru/tenebris-prime.cfg) |
| [terrapalus-updated](https://mods.factorio.com/mod/terrapalus-updated/downloads) | 0.6.8 | 145 | [terrapalus-updated.cfg](../mod/locale/ru/terrapalus-updated.cfg) |
| [tile-upgrade-planner-muluna](https://mods.factorio.com/mod/tile-upgrade-planner-muluna/downloads) | 1.0.11 | 8 | [tile-upgrade-planner-muluna.cfg](../mod/locale/ru/tile-upgrade-planner-muluna.cfg) |
| [TrashChest](https://mods.factorio.com/mod/TrashChest/downloads) | 1.1.0 | 6 | [trashchest.cfg](../mod/locale/ru/trashchest.cfg) |
| [TwoMoreTurrets](https://mods.factorio.com/mod/TwoMoreTurrets/downloads) | 4.3.1 | 20 | [twomoreturrets.cfg](../mod/locale/ru/twomoreturrets.cfg) |
| [VehicleSnap](https://mods.factorio.com/mod/VehicleSnap/downloads) | 2.0.4 | 7 | [vehiclesnap.cfg](../mod/locale/ru/vehiclesnap.cfg) |
| [visible-planets](https://mods.factorio.com/mod/visible-planets/downloads) | 1.8.2 | 10 | [visible-planets.cfg](../mod/locale/ru/visible-planets.cfg) |

## Названия и описания в меню

| Мод | Версия | Ключей в пакете | Файлы перевода |
|---|---|---:|---|
| [alien-biomes-graphics](https://mods.factorio.com/mod/alien-biomes-graphics/downloads) | 0.8.0 | 2 | [alien-biomes-graphics.cfg](../mod/locale/ru/alien-biomes-graphics.cfg) |
| [assembler-group](https://mods.factorio.com/mod/assembler-group/downloads) | 1.2.0 | 2 | [assembler-group.cfg](../mod/locale/ru/assembler-group.cfg) |
| [assets-eneas](https://mods.factorio.com/mod/assets-eneas/downloads) | 1.0.2 | 2 | [assets-eneas.cfg](../mod/locale/ru/assets-eneas.cfg) |
| [bellicos-and-aegis-assets](https://mods.factorio.com/mod/bellicos-and-aegis-assets/downloads) | 1.1.3 | 2 | [bellicos-and-aegis-assets.cfg](../mod/locale/ru/bellicos-and-aegis-assets.cfg) |
| [bplib](https://mods.factorio.com/mod/bplib/downloads) | 2.1.4 | 2 | [bplib.cfg](../mod/locale/ru/bplib.cfg) |
| [canal-excavator-graphics](https://mods.factorio.com/mod/canal-excavator-graphics/downloads) | 1.7.1 | 2 | [canal-excavator-graphics.cfg](../mod/locale/ru/canal-excavator-graphics.cfg) |
| [CannonShellAstroidFix](https://mods.factorio.com/mod/CannonShellAstroidFix/downloads) | 1.0.1 | 2 | [cannonshellastroidfix.cfg](../mod/locale/ru/cannonshellastroidfix.cfg) |
| [cargo-ships-graphics](https://mods.factorio.com/mod/cargo-ships-graphics/downloads) | 2.1.0 | 2 | [cargo-ships-graphics.cfg](../mod/locale/ru/cargo-ships-graphics.cfg) |
| [carna_assets](https://mods.factorio.com/mod/carna_assets/downloads) | 0.3.0 | 2 | [carna-assets.cfg](../mod/locale/ru/carna-assets.cfg) |
| [carna_assets_2](https://mods.factorio.com/mod/carna_assets_2/downloads) | 0.3.1 | 2 | [carna-assets-2.cfg](../mod/locale/ru/carna-assets-2.cfg) |
| [carna_assets_3](https://mods.factorio.com/mod/carna_assets_3/downloads) | 0.3.0 | 2 | [carna-assets-3.cfg](../mod/locale/ru/carna-assets-3.cfg) |
| [carna_assets_enemies](https://mods.factorio.com/mod/carna_assets_enemies/downloads) | 0.1.2 | 2 | [carna-assets-enemies.cfg](../mod/locale/ru/carna-assets-enemies.cfg) |
| [castra-prime-assets](https://mods.factorio.com/mod/castra-prime-assets/downloads) | 1.2.0 | 2 | [castra-prime-assets.cfg](../mod/locale/ru/castra-prime-assets.cfg) |
| [colorful_biochamber](https://mods.factorio.com/mod/colorful_biochamber/downloads) | 1.1.5 | 2 | [colorful-biochamber.cfg](../mod/locale/ru/colorful-biochamber.cfg) |
| [factorioplus-assets-turrets](https://mods.factorio.com/mod/factorioplus-assets-turrets/downloads) | 1.0.0 | 2 | [factorioplus-assets-turrets.cfg](../mod/locale/ru/factorioplus-assets-turrets.cfg) |
| [factorioplus-assets-vehicles](https://mods.factorio.com/mod/factorioplus-assets-vehicles/downloads) | 1.0.1 | 2 | [factorioplus-assets-vehicles.cfg](../mod/locale/ru/factorioplus-assets-vehicles.cfg) |
| [FluidWagonColorMask](https://mods.factorio.com/mod/FluidWagonColorMask/downloads) | 2.1.0 | 2 | [fluidwagoncolormask.cfg](../mod/locale/ru/fluidwagoncolormask.cfg) |
| [item-request-proxy-events](https://mods.factorio.com/mod/item-request-proxy-events/downloads) | 0.4.1 | 2 | [item-request-proxy-events.cfg](../mod/locale/ru/item-request-proxy-events.cfg) |
| [k2so-assets](https://mods.factorio.com/mod/k2so-assets/downloads) | 1.0.7 | 2 | [k2so-assets.cfg](../mod/locale/ru/k2so-assets.cfg) |
| [khaoslib](https://mods.factorio.com/mod/khaoslib/downloads) | 2.2.0 | 2 | [khaoslib.cfg](../mod/locale/ru/khaoslib.cfg) |
| [Krastorio2Assets](https://mods.factorio.com/mod/Krastorio2Assets/downloads) | 2.1.0 | 2 | [krastorio2assets.cfg](../mod/locale/ru/krastorio2assets.cfg) |
| [Krastorio2MenuSimulations](https://mods.factorio.com/mod/Krastorio2MenuSimulations/downloads) | 2.1.0 | 2 | [krastorio2menusimulations.cfg](../mod/locale/ru/krastorio2menusimulations.cfg) |
| [metal-and-stars-beomyo-graphics](https://mods.factorio.com/mod/metal-and-stars-beomyo-graphics/downloads) | 0.1.21 | 2 | [metal-and-stars-beomyo-graphics.cfg](../mod/locale/ru/metal-and-stars-beomyo-graphics.cfg) |
| [Moshine-assets](https://mods.factorio.com/mod/Moshine-assets/downloads) | 1.0.2 | 2 | [moshine-assets.cfg](../mod/locale/ru/moshine-assets.cfg) |
| [muluna-graphics](https://mods.factorio.com/mod/muluna-graphics/downloads) | 1.1.19 | 2 | [muluna-graphics.cfg](../mod/locale/ru/muluna-graphics.cfg) |
| [Muria-Graphics](https://mods.factorio.com/mod/Muria-Graphics/downloads) | 1.12.0 | 2 | [muria-graphics.cfg](../mod/locale/ru/muria-graphics.cfg) |
| [Nebulae](https://mods.factorio.com/mod/Nebulae/downloads) | 1.0.0 | 1 | [nebulae.cfg](../mod/locale/ru/nebulae.cfg) |
| [Paracelsin-Graphics](https://mods.factorio.com/mod/Paracelsin-Graphics/downloads) | 1.13.0 | 2 | [paracelsin-graphics.cfg](../mod/locale/ru/paracelsin-graphics.cfg) |
| [perel](https://mods.factorio.com/mod/perel/downloads) | 1.2.5 | 2 | [perel.cfg](../mod/locale/ru/perel.cfg) |
| [pipe_plus](https://mods.factorio.com/mod/pipe_plus/downloads) | 0.3.3 | 2 | [pipe-plus.cfg](../mod/locale/ru/pipe-plus.cfg) |
| [planet-crucible-assets](https://mods.factorio.com/mod/planet-crucible-assets/downloads) | 1.0.1 | 2 | [planet-crucible-assets.cfg](../mod/locale/ru/planet-crucible-assets.cfg) |
| [planetaris-unbounded](https://mods.factorio.com/mod/planetaris-unbounded/downloads) | 1.9.1 | 2 | [planetaris-unbounded.cfg](../mod/locale/ru/planetaris-unbounded.cfg) |
| [Robot256Lib](https://mods.factorio.com/mod/Robot256Lib/downloads) | 2.1.4 | 2 | [robot256lib.cfg](../mod/locale/ru/robot256lib.cfg) |
| [rubia-assets](https://mods.factorio.com/mod/rubia-assets/downloads) | 0.69.27 | 2 | [rubia-assets.cfg](../mod/locale/ru/rubia-assets.cfg) |
| [skewer_planet_vesta_assets](https://mods.factorio.com/mod/skewer_planet_vesta_assets/downloads) | 1.0.15 | 2 | [skewer-planet-vesta-assets.cfg](../mod/locale/ru/skewer-planet-vesta-assets.cfg) |
| [skewer_planet_vesta_assets_2](https://mods.factorio.com/mod/skewer_planet_vesta_assets_2/downloads) | 1.0.7 | 2 | [skewer-planet-vesta-assets-2.cfg](../mod/locale/ru/skewer-planet-vesta-assets-2.cfg) |
| [space-exploration-graphics](https://mods.factorio.com/mod/space-exploration-graphics/downloads) | 0.7.7 | 2 | [space-exploration-graphics.cfg](../mod/locale/ru/space-exploration-graphics.cfg) |
| [space-exploration-graphics-3](https://mods.factorio.com/mod/space-exploration-graphics-3/downloads) | 0.7.3 | 2 | [space-exploration-graphics-3.cfg](../mod/locale/ru/space-exploration-graphics-3.cfg) |
| [space-exploration-graphics-4](https://mods.factorio.com/mod/space-exploration-graphics-4/downloads) | 0.7.3 | 2 | [space-exploration-graphics-4.cfg](../mod/locale/ru/space-exploration-graphics-4.cfg) |
| [space-exploration-graphics-5](https://mods.factorio.com/mod/space-exploration-graphics-5/downloads) | 0.7.5 | 2 | [space-exploration-graphics-5.cfg](../mod/locale/ru/space-exploration-graphics-5.cfg) |
| [zzzz-module-category-compatibility](https://mods.factorio.com/mod/zzzz-module-category-compatibility/downloads) | 1.0.0 | 2 | [zzzz-module-category-compatibility.cfg](../mod/locale/ru/zzzz-module-category-compatibility.cfg) |

## Моды со встроенным переводом

| Мод | Версия | Ключей в пакете | Файлы перевода |
|---|---|---:|---|
| [aai-signal-transmission](https://mods.factorio.com/mod/aai-signal-transmission/downloads) | 0.6.0 | 0 | Встроенный русский текст |
| [color-coded-pipes](https://mods.factorio.com/mod/color-coded-pipes/downloads) | 1.6.4 | 0 | Встроенный русский текст |
| [FluidMustFlow](https://mods.factorio.com/mod/FluidMustFlow/downloads) | 1.5.1 | 0 | Встроенный русский текст |
| [informatron](https://mods.factorio.com/mod/informatron/downloads) | 0.5.0 | 0 | Встроенный русский текст |
| [planet-difficulty-tiers](https://mods.factorio.com/mod/planet-difficulty-tiers/downloads) | 1.0.6 | 0 | Встроенный русский текст |
| [RecipeBook](https://mods.factorio.com/mod/RecipeBook/downloads) | 5.2.1 | 0 | Встроенный русский текст |
| [se-space-trains](https://mods.factorio.com/mod/se-space-trains/downloads) | 1.1.5 | 0 | Встроенный русский текст |
| [secretas](https://mods.factorio.com/mod/secretas/downloads) | 1.0.38 | 0 | Встроенный русский текст |

## Шесть модов вне подборки

Эта часть пакета сохранена из 1.13.0. В предоставленных файлах этих
модов нет. Для трёх из них по-прежнему нужна сверка с полными локалями
соответствующих версий.

| Версия в архиве 2.0 | Целевая версия для 2.1 | Состояние |
|---|---|---|
| 0.0.39 | [Abacayba_Moon_of_Nauvis 0.0.51](https://mods.factorio.com/mod/Abacayba_Moon_of_Nauvis/downloads) | **Частично.** Идентификаторы рецептов и настройки Space Is Fake проверены по списку ключей 0.0.51. |
| 0.16.5 | [EON-FulgoraDiscovered 0.16.5](https://mods.factorio.com/mod/EON-FulgoraDiscovered/downloads) | Сверено. |
| 2.2.0 | [exotic-space-industries 3.2.6](https://mods.factorio.com/mod/exotic-space-industries/downloads) | **Частично.** В 3.2.0 проверено наличие встроенного перевода. В пакете остались название и описание. |
| 2.7.7 | [factorioplus 2.12.9](https://mods.factorio.com/mod/factorioplus/downloads) | **Частично.** Проверен встроенный перевод 2.9.6. Старые исправления процентов и кузницы больше не применяются. |
| 2.8.1 | [lignumis 2.14.0](https://mods.factorio.com/mod/lignumis/downloads) | Сверено. |
| 0.2.2 | [planet_erimos_prime 0.2.2](https://mods.factorio.com/mod/planet_erimos_prime/downloads) | Сверено. |

Для частичной сверки использовались [списки ключей версий](https://github.com/Polar-Zero/Factorio_SimpleKoreanLocale/tree/main/locale/ko),
[материалы Exotic Space Industries](https://github.com/aleteianduskwalker/exotic-space-industries)
и [репозиторий Factorio+](https://github.com/FishyB/FactorioPlus).

## Повторная сверка

Команда `python3 tools/sources.py --links` сверяет версии в
`../original_mods` с порталом. Для сравнения нужны папки
`<имя>_<версия>/locale/en` и, при наличии, `locale/ru`.
Проверьте недостающие строки через `tools/gaps.py`, разметку и подстановки
через `tools/audit.py`, затем запустите `python3 tools/build.py`.
