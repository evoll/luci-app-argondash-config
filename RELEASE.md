# Release Notes

## v1.0.5 — 2026-12-22

- Synchronize this configurator release with luci-theme-argondash v1.0.5.
- Fix API-key field sizing and alignment and prevent the system-time action buttons from overlapping the input.
- Keep the release matrix limited to OpenWrt 23.05, 24.10, and 25.12; Snapshot is not a release target.
- Match the theme's UI and documentation updates for dark/light mode, network status, and semantic action colors.

## v1.0.4 — 2026-12-21

- Synchronize the configurator package version with luci-theme-argondash v1.0.4.

## v1.0.3 — 2026-12-21

- Install the configurator rpcd service with executable permissions so rpcd exposes `luci.argondash` methods.
- Read `PKG_RELEASE` from the checked-out source and fail the release job when it is missing, preventing silent `r1` asset names.
- Build and publish the versioned release when the main-branch package version changes.
- Add a regression check for rpcd script permissions and shell syntax.

## v1.0.2 — 2026-12-21

- Validate background upload names in the UI and rpcd, remove staged files when uploads fail, and filter supported image/video extensions.
- Synchronize and validate the Simplified Chinese translation catalog.
- Add light/dark desktop/mobile visual checks and OpenWrt package builds.

## v1.0.1 — 2026-04-27

Initial public release of `luci-app-argondash-config`.

Current release targets are OpenWrt **23.05** and **24.10** (`.ipk`) plus **25.12** (`.apk`). Snapshot packages are not published.
