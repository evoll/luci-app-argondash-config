# ArgonDash Theme Configurator

Configure the ArgonDash theme's light and dark colors, login-panel blur and transparency, online wallpaper sources, and local background images and videos. Optional Wallhaven tags and Unsplash collections are supported.

**Release:** [v1.0.5](https://github.com/evoll/luci-app-argondash-config/releases/tag/v1.0.5)  
**Related theme:** [luci-theme-argondash](https://github.com/evoll/luci-theme-argondash/releases/tag/v1.0.5)

## Compatibility

| OpenWrt | Package format |
|---|---|
| 23.05.x | `.ipk` (opkg) |
| 24.10.x | `.ipk` (opkg) |
| 25.12.x | `.apk` (apk) |

Snapshot is not a release target.

## Features

- Follow system, always light, or always dark mode.
- Background sources: local files, Bing, Unsplash, and Wallhaven.
- Optional Unsplash collection ID; optional Wallhaven tag and API key.
- Separate light/dark accent color, login panel opacity and blur.
- Sidebar and page-header gradient controls.
- Upload and remove jpg, png, gif, webp, mp4, and webm files; shows available storage.
- Russian interface package; English is built in.

## Install

Download the configurator package and matching Russian translation package, when needed, from the [v1.0.5 release](https://github.com/evoll/luci-app-argondash-config/releases/tag/v1.0.5). Use the files matching the device's OpenWrt version and architecture.

```sh
# OpenWrt 23.05 / 24.10
opkg install ./luci-app-argondash-config_*.ipk
opkg install ./luci-i18n-argondash-config-ru_*.ipk

# OpenWrt 25.12
apk add --allow-untrusted ./luci-app-argondash-config-*.apk
apk add --allow-untrusted ./luci-i18n-argondash-config-ru-*.apk
```

Alternatively, add the repository as an OpenWrt feed:

```text
src-git argondash-config https://github.com/evoll/luci-app-argondash-config.git
```

```sh
./scripts/feeds update argondash-config
./scripts/feeds install luci-app-argondash-config
make package/feeds/argondash-config/luci-app-argondash-config/compile V=s
```

## Build

Clone this repository into an OpenWrt package tree or SDK, select **LuCI → Applications → luci-app-argondash-config**, then build the package. The release workflow builds 23.05, 24.10, and 25.12 packages.

## Visual regression checks

The workflow runs source checks and captures the paired ArgonDash configurator preview in light/dark desktop/mobile variants. The preview fixture is not a live LuCI render. Download the `argondash-configurator-visual-screenshots` artifact from the workflow run.

## Related projects

- [ArgonDash theme](https://github.com/evoll/luci-theme-argondash)
- [Release notes](RELEASE.md)
