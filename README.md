# Каталог приложений / Application directory

[Открыть каталог](https://ikalmykia.github.io/) · [English](https://ikalmykia.github.io/en/)

Общий каталог независимых приложений. WireGuard Atlas и Guitar Atlas остаются в собственных репозиториях.

## Как добавить приложение

Отредактируйте `apps.json` в ветке `main`. Добавьте объект по образцу существующих: уникальный id, name и description на RU/EN, category, features, url, необязательный url_en, repository, icon. Категории: network, music, media, other (новые можно добавить в assets/labels.json). Иконки: network, guitar, download, other.

GitHub Actions автоматически генерирует русскую и английскую статические страницы и публикует их. Для первоначальной настройки: Settings → Pages → Source → GitHub Actions, затем Actions → Publish app directory → Run workflow (main).

Локальная сборка: `python3 scripts/build.py`, затем `python3 -m http.server 8000`. Не требуется npm или сторонний API. Поиск и темы работают локально.

## Проекты

- [WireGuard Atlas](https://github.com/ikalmykia/wireguard-atlas)
- [Guitar Atlas](https://github.com/ikalmykia/guitar-atlas)

- [YT-DLP Atlas](https://github.com/ikalmykia/yt-dlp-atlas)
