<!-- ИСХОДНИК карточки. Правьте ЭТОТ файл и reference/listing.json,
     а не PORTAL-LISTING-FULL.md — он перезаписывается при каждой сборке.
     Подстановки: {{VERSION}} {{ARCHIVE}} {{TITLE}} {{MOD_COUNT}} {{MOD_WORD}}
                  {{FILE_COUNT}} {{SUMMARY}} {{FAQ}}
                  {{GROUP_FULL}} {{GROUP_PARTIAL}} {{GROUP_NAMEONLY}}
                  {{RELEASES}} {{LATEST_CHANGES}} {{GENERATED}} -->
# Карточка мода для mods.factorio.com — готовые поля для формы загрузки

Собрано автоматически для версии **{{VERSION}}** ({{GENERATED}}).
Архив: `{{ARCHIVE}}`.

## Title / Название
{{TITLE}}

## Summary (короткая врезка под названием, лимит 500 символов)

```
{{SUMMARY}}
```

## Description (поле Description в форме портала, поддерживает Markdown)

```
Пакет дополняет русский перевод {{MOD_COUNT}} {{MOD_WORD}} для **Factorio 2.1**. У части модов переведены только названия и описания в меню.
Для **Factorio 2.0** выберите [выпуск 1.12.0](https://mods.factorio.com/mod/ru-planets-and-more/downloads).

### Установка

1. Установите нужные вам моды и включите пакет перевода.
2. Выберите русский язык в настройках Factorio и перезапустите игру.

Все зависимости необязательны. Они задают порядок загрузки, чтобы пакет
мог дополнить встроенный перевод и исправить ошибки. Файлы модов остаются
без изменений.

С версии 1.15.0 пакет при загрузке игры также переводит некоторые подписи,
заданные прямо в Lua. Это касается Факториопедии, кнопок, настроек и описаний
объектов. Пакет не меняет рецепты, назначение клавиш или значения настроек.

### Перевод игрового текста

{{GROUP_FULL}}

### Дополнения и исправления встроенных переводов

{{GROUP_PARTIAL}}

### Названия и описания в списке модов

{{GROUP_NAMEONLY}}

### Совместимость с обновлениями

Версии из сборки для Factorio 2.1.28 проверены по файлам локализации самих модов.
При обновлении модов могут появиться новые строки. [Таблица версий и ход сверки](https://github.com/derneder/ru-planets-and-more/blob/main/docs/STATUS.md).

В Factorio 2.1 пакет рассчитан на [Dea Dia System от beomyo](https://mods.factorio.com/mod/dea-dia-system-beomyo),
[Terra Palus Next](https://mods.factorio.com/mod/terrapalus-updated)
и [SLP — Dyson Sphere Reworked от JoeWhizer](https://mods.factorio.com/mod/slp-dyson-sphere-reworked-fork).
Это отдельные моды. Пакет перевода не устанавливает их и не переносит сохранения.
Оригиналы и Planet Arrakis поддерживает прежняя версия 1.12.0.

### Благодарности

Спасибо авторам модов и переводчикам сообщества, в том числе Efremiros,
Astorin и Shadow_Man, за русскую локализацию в исходных модах.

### Обратная связь

Если заметили пропуск или неточность, напишите в Discussion. Укажите версию
мода и место в игре, где встретился текст.
```

## Что нового в {{VERSION}}

Отдельного поля Changelog на портале нет: вкладку Changelog он строит сам из
`changelog.txt` внутри архива. Этот блок — для анонса в Discussion или на форуме.

```
{{LATEST_CHANGES}}
```

## FAQ (вкладка FAQ на странице мода, Markdown)

```
{{FAQ}}
```

## Category
**Localizations** — единственная подходящая категория из фиксированного набора
портала (Content / Overhaul / Tweaks / Utilities / Scenarios / Mod packs /
Localizations / Internal).

## Tags
Не нужны. Теги вроде Mining, Power или Trains описывают игровой контент,
а не локализацию. Поле можно оставить пустым.

## License
**MIT.** Файл `LICENSE` уже лежит в архиве; при загрузке выберите MIT
в выпадающем списке, и портал сам подставит таблицу ниже.

| Permissions | Conditions | Limitations |
|---|---|---|
| Commercial use | License and copyright notice | Liability |
| Modification | | Warranty |
| Distribution | | |
| Private use | | |

## Releases

Полная история — в `changelog.txt`. Ключевые вехи:

{{RELEASES}}

При обновлении оригинальных модов стоит проверять, не появились ли новые ключи
локализации — как это случилось с Хайарионом 1.3.10.

## Gallery
Иконка (`thumbnail.png`, 288×288) уже в корне архива: планеты из переведённых
модов, на переднем плане Ариг с воткнутым флагом России как знак русификации.
Портал подхватит её сам. Скриншоты не обязательны — при желании можно добавить
пару через вкладку Gallery на странице мода.

## Homepage / Source
[Репозиторий проекта](https://github.com/derneder/ru-planets-and-more)

## Как загрузить

Портал ожидает архив, внутри которого всё лежит в одной папке с именем
`<name>_<version>` — то есть `ru-planets-and-more_{{VERSION}}`. Готовый архив
уже собран: `{{ARCHIVE}}`. Загрузите его через «Upload new mod» или
«Upload new release» на mods.factorio.com.

В пакете {{FILE_COUNT}} файлов локализации для {{MOD_COUNT}} {{MOD_WORD}}.
