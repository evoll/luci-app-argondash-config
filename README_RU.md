# Конфигуратор темы ArgonDash

Настраивайте светлую и тёмную палитры темы, размытие и прозрачность панели входа, сетевые источники обоев, локальные изображения и видео. Поддерживаются необязательные теги Wallhaven и коллекции Unsplash.

**Релиз:** [v1.0.5](https://github.com/evoll/luci-app-argondash-config/releases/tag/v1.0.5)  
**Связанная тема:** [luci-theme-argondash v1.0.5](https://github.com/evoll/luci-theme-argondash/releases/tag/v1.0.5)

## Совместимость

| OpenWrt | Формат пакета |
|---|---|
| 23.05.x | `.ipk` (opkg) |
| 24.10.x | `.ipk` (opkg) |
| 25.12.x | `.apk` (apk) |

Snapshot не является целью релизных сборок.

## Возможности

- Режим темы: системный, всегда светлый или всегда тёмный.
- Источники фона: локальные файлы, Bing, Unsplash и Wallhaven.
- Необязательные ID коллекций Unsplash и тегов Wallhaven; API-ключ Wallhaven.
- Отдельные акцентные цвета, прозрачность и размытие для светлой и тёмной тем.
- Настройка градиентов боковой панели и заголовка страницы.
- Загрузка и удаление jpg, png, gif, webp, mp4 и webm с отображением свободного места.
- Русский интерфейс доступен отдельным пакетом; английский встроен.

## Установка

Скачайте пакет конфигуратора и при необходимости подходящий пакет русского перевода из [релиза v1.0.5](https://github.com/evoll/luci-app-argondash-config/releases/tag/v1.0.5). Выберите файлы для версии OpenWrt и архитектуры устройства.

```sh
# OpenWrt 23.05 / 24.10
opkg install ./luci-app-argondash-config_*.ipk
opkg install ./luci-i18n-argondash-config-ru_*.ipk

# OpenWrt 25.12
apk add --allow-untrusted ./luci-app-argondash-config-*.apk
apk add --allow-untrusted ./luci-i18n-argondash-config-ru-*.apk
```

Также можно подключить репозиторий как feed:

```text
src-git argondash-config https://github.com/evoll/luci-app-argondash-config.git
```

```sh
./scripts/feeds update argondash-config
./scripts/feeds install luci-app-argondash-config
make package/feeds/argondash-config/luci-app-argondash-config/compile V=s
```

## Сборка

Клонируйте репозиторий в дерево пакетов или SDK OpenWrt, выберите **LuCI → Applications → luci-app-argondash-config** и соберите пакет. Релизная матрица включает 23.05, 24.10 и 25.12.

## Визуальные проверки

Workflow запускает проверки исходников и создаёт снимки связанного интерфейса конфигуратора в светлом и тёмном оформлении для desktop/mobile. Это тестовый макет, а не снимок работающего LuCI. Архив снимков доступен в артефактах workflow под именем `argondash-configurator-visual-screenshots`.

## Связанные материалы

- [Тема ArgonDash](https://github.com/evoll/luci-theme-argondash)
- [История изменений](RELEASE_RU.md)
