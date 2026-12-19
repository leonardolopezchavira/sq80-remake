# sq80-remake

This repository is a fork of [sq8l-revival/SQ8L](https://github.com/sq8l-revival/SQ8L).
SQ8L is a 64-bit port of the SQ8L 0.91b software synthesizer by Siegfried Kullmann.

This document and the documents in [`docs/fork/`](docs/fork/) describe only the changes that
this fork adds to the upstream project. For all other information, refer to the
[upstream README](https://github.com/sq8l-revival/SQ8L#readme).

> **Unofficial project.** This fork has no relation with Siegfried Kullmann, with Ensoniq, or
> with the upstream project. For rights and credits, refer to the upstream README.

![The SQ8L editor in this fork: ESQ-1 panel look and keyboard strip](docs/images/fork_screenshot.png)

## A different look

The editor of this fork does not look like the original SQ8L or the upstream port. The
fork changes the editor in all formats (app and plug-ins). The layout and the controls do
not change.

| Item | Upstream | This fork |
|---|---|---|
| Panel | Blue-grey | Matte charcoal in a grey case |
| Top band | Red | A grey stripe and a cyan stripe |
| Buttons | Grey, red and teal | Small flat caps: black, yellow and cream |
| Signal flow lines | White | Yellow |
| Labels | Italic | Upright. "Left", "Right" and "pan" are yellow. |
| Oscillator buttons | Red, no box | Black, in a light grey box |
| Program number | Red digits | Green-cyan VFD digits |
| Logo | Grey "SQ8L" | Off-white block letters with a cyan triangle, and "Digital Wave Synthesizer" |
| Below the editor | Nothing | A 61-key keyboard strip that you play with the mouse |

For the upstream look, refer to
[`docs/images/gui_original_vs_port.png`](docs/images/gui_original_vs_port.png). For all the
data, refer to [panel-and-keyboard.md](docs/fork/panel-and-keyboard.md).

## Base of the fork

The fork starts at upstream commit
[`56a1bfc`](https://github.com/sq8l-revival/SQ8L/commit/56a1bfcfc40a6d3cd1a089d7f2b8fc3ff3850190)
(2026-11-08). The fork does not contain the upstream commits that come after it.

The files below come from upstream without changes. They describe the upstream project at
commit `56a1bfc`:

- `docs/PORTING_GUIDE.md`
- `docs/GUI_ARCHITECTURE.md`
- `docs/modules/*.md`
- `.github/release-notes.md`

If one of these files and a document in `docs/fork/` do not agree, the document in
`docs/fork/` is correct for this fork.

## Changes in this fork

| Change | Description | Document |
|---|---|---|
| Standalone macOS app | `SQ8L.app` operates without a host. It has an app menu and an Audio/MIDI Settings window. | [standalone-app.md](docs/fork/standalone-app.md) |
| SPLIT/LAYER page | The SQ-80 SPLIT/LAYER page is a fourth sub-page of the MODE page. A key can play up to four programs. | [split-layer.md](docs/fork/split-layer.md) |
| ESQ-1 panel look | The editor has the colors and the style of the ESQ-1 front panel. The layout does not change. | [panel-and-keyboard.md](docs/fork/panel-and-keyboard.md) |
| Keyboard strip | A 61-key keyboard is below the editor. You play it with the mouse. | [panel-and-keyboard.md](docs/fork/panel-and-keyboard.md) |
| App icon | `SQ8L.app` has its own icon. | [panel-and-keyboard.md](docs/fork/panel-and-keyboard.md) |
| Build and release | The macOS build makes the app. A macOS workflow publishes the `mac-latest` release. | [build-and-release.md](docs/fork/build-and-release.md) |

The sound engine does not change. All 243 regression cases give the same output as the
original plug-in.

## Install the macOS app and plug-ins

The fork publishes only a macOS build. The build is universal (Apple Silicon and Intel) and
operates on macOS 10.15 or later.

1. Download `SQ8L-macOS-universal.zip` from the
   [`mac-latest` release](../../releases/tag/mac-latest).
2. Unzip the file.
3. Copy `SQ8L.app` to `/Applications`.
4. Open Terminal.
5. Remove the quarantine flag from the app:

   ```sh
   xattr -dr com.apple.quarantine /Applications/SQ8L.app
   ```

6. Open `SQ8L.app`.

The zip file also contains the AU, VST3, VST2 and CLAP plug-ins. To install the plug-ins,
use the macOS procedure in the upstream README.

> **Note:** Apple did not notarize the app or the plug-ins. If you do not remove the
> quarantine flag, macOS stops the app.

## Build from source

The build procedure is the same as the upstream procedure. On macOS, the build also makes
`build/bin/SQ8L.app`. For more data, refer to
[build-and-release.md](docs/fork/build-and-release.md).

## Other branches

- `research-sq80-rom`: earlier research on the SQ-80 ROM by the fork author.

## Licence

Refer to [LICENSE.md](LICENSE.md) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
