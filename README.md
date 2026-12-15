# Iceborn Clock

[![Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/imkyril)

Keep an eye on the real time while you hunt. Iceborn Clock shows your PC's clock on the HUD in 12- or 24-hour format, with its own position, size and opacity.

![The clock in 24-hour format with the default dark background. HUD preview with sample data.](assets/readme/hud-detail.png)

**0.1.0-dev.1 — DX11/DX12 beta.** Each Iceborn Clock ZIP includes [Iceborn Suite Core](https://github.com/EnzoAlzueta/IcebornSuiteCore) dev.24 and can be installed on its own. [GitHub releases](https://github.com/EnzoAlzueta/IcebornClock/releases).
The mod is also available on [Nexus Mods](https://www.nexusmods.com/monsterhunterworld/mods/9089).

[Install](#install) · [Controls](#default-controls) · [Validation](#validation) · [Build](#build-and-contribute)

## Features

- Shows the Windows local time in the hub, on expeditions and during quests.
- Switch between 24-hour (14:05) and 12-hour (2:05 PM) format.
- Move and scale the clock, adjust foreground and background opacity independently, and hide the gold side bar to show only the time.
- Reads no game memory. Core checks the time once per second on its background thread and redraws the HUD only when the minute changes.

## Install

Close the game. From Steam, choose **Manage → Browse local files**. Extract the ZIP into the folder containing `MonsterHunterWorld.exe` and keep the directory structure.

| Your setup | What to copy from the ZIP |
|---|---|
| Clean game folder with no root loader | Copy `nativePC` and `xinput9_1_0.dll`. |
| Stracker already loads plugins, or the suite bootstrap works | Copy only `nativePC`. |
| Adding the clock to other Iceborn Suite trackers | Copy only `nativePC`, and update the other trackers to their Core dev.23 or newer downloads. |

An older tracker download that contains Core dev.22 replaces the adapter and starts Core dev.22, which does not load the clock. Reinstall this ZIP if that happens.

## Default controls

Open Settings (F6 by default) and select Clock. Switch 24-hour format on or off, drag Scale (%), Opacity (%) and Background opacity (%) to preview the changes, and use Move HUD (M) to position the clock. Turn off Show side bar to remove the gold bar, and set Background opacity (%) to 0 to show only the time. Turn off Show clock to hide it. The clock starts in the upper-right corner. Settings are stored under `[clock]` in `nativePC/IcebornSuite/user/core.ini`.

## Requirements and limits

Monster Hunter: World / Iceborne on Windows x64, supported Steam executable build 421810 and DirectX 11 or DirectX 12. Requires Iceborn Suite Core dev.23 or newer.

The clock shows your PC's time zone. It is not hidden automatically during cutscenes or loading screens.

## Validation

Isolated DX11 and DX12 rendering tests passed in both attachment orders, including the Clock settings tab, the 12/24-hour and side-bar switches and redrawing only when the displayed time changes. Package loader tests passed on a clean install and on top of a Core dev.22 install. The player confirmed the clock, its settings and the side-bar switch in the real game.

## Troubleshooting and removal

Check `nativePC/IcebornSuite/user/core-dev5.log`: it should list Core 0.1.0-dev.24 and `Module ready: clock 0.1.0-dev.1`.

To remove the clock, close the game and remove `nativePC/IcebornSuite/modules/clock/0.1.0-dev.1/module.dll`. Keep Core for the other trackers. To disable loading temporarily, set `clock=0` under `[modules]` in `core.ini` and restart.

## Build and contribute

Requires [IcebornSuiteCore](https://github.com/EnzoAlzueta/IcebornSuiteCore) dev.23 or newer in game. Run `build-module.cmd` with Visual Studio C++ x64 and Python to build `build/module.dll` and run its tests. The contract is `dependencies/core/clock-dev.1/iceborn_clock.h`.

Include your Core and module versions, loader, game language and reproduction steps in [bug reports](https://github.com/EnzoAlzueta/IcebornClock/issues).

## License and notices

Iceborn Suite by Enzo. The shared runtime includes code from Iceborn Damage Meter (MIT) and MinHook (BSD 2-Clause). The package includes the third-party notices.

## AI disclosure

Claude (Anthropic) helped write the module, the Core integration and the documentation. The preview uses the suite's HUD renderer and sample data.
