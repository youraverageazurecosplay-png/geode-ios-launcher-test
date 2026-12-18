# Geode iOS Launcher test build

This test repository builds the upstream [Geode iOS Launcher](https://github.com/geode-sdk/ios-launcher) with one change: the launcher's own first-run **Verify GD** prompt no longer tries to open Geometry Dash before continuing. The launcher's internal `GDVerified` flag is set instead.

This does **not** disable iOS code-signing, developer trust, or app-installation checks. You still need a valid sideloading method and a compatible, installed copy of Geometry Dash.

## Build and release

The **Build test IPA** workflow runs only when manually started from **Actions → Build test IPA → Run workflow**. Each run resolves the current upstream `main`, clones it and its submodules, applies `patches/skip-gd-verification.patch`, builds the IPA and TrollStore TIPA, publishes both as a GitHub Release, and updates `altsource.json` to the new IPA. There are no scheduled or push-triggered builds.

After making this repository public, add this source in AltStore or SideStore:

`https://raw.githubusercontent.com/youraverageazurecosplay-png/geode-ios-launcher-test/main/altsource.json`

The upstream workflow uses private secrets for its in-app Geometry Dash download feature. This test workflow deliberately does not copy or define those secrets; use an already-installed Geometry Dash to test the launcher.
