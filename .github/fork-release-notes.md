Release of **sq80-remake**, a fork of [sq8l-revival/SQ8L](https://github.com/sq8l-revival/SQ8L). It is based on upstream commit `56a1bfc` (after `v1.0.0-beta.3`).

This release is for macOS only. The build is universal (Apple Silicon and Intel) and operates on macOS 10.15 or later.

![The SQ8L editor in this fork](https://raw.githubusercontent.com/leonardolopezchavira/sq80-remake/main/docs/images/fork_screenshot.png)

## Changes in this fork

- **Standalone app.** `SQ8L.app` operates without a host. Select **SQ8L > Settings…** (⌘,) to set the output device, the sample rate, the buffer size and the MIDI inputs. The app keeps these settings between launches.
- **SPLIT/LAYER page.** The SQ-80 SPLIT/LAYER page is the fourth sub-page of MODE. One key can play up to four programs. Older programs do not change.
- **ESQ-1 look.** The editor has the colors and the style of the ESQ-1 front panel. The layout does not change.
- **Keyboard strip.** A 61-key keyboard (C2 to C7) is below the editor. You play it with the mouse.
- **App icon.** `SQ8L.app` has its own icon.

The sound engine does not change. All 243 regression cases give the same output as the original plug-in.

For all data, refer to the [README](https://github.com/leonardolopezchavira/sq80-remake/blob/main/README.md) and [docs/fork](https://github.com/leonardolopezchavira/sq80-remake/tree/main/docs/fork).

## Install

1. Download `SQ8L-macOS-universal.zip` below.
2. Unzip the file.
3. Copy `SQ8L.app` to `/Applications`.
4. Open Terminal.
5. Remove the quarantine flag:
   ```sh
   xattr -dr com.apple.quarantine /Applications/SQ8L.app
   ```
6. Open `SQ8L.app`.

The zip file also contains the AU, VST3, VST2 and CLAP plug-ins. To install them, use the macOS procedure in the [upstream README](https://github.com/sq8l-revival/SQ8L#installation).

> **Note:** Apple did not notarize the app or the plug-ins. If you do not remove the quarantine flag, macOS stops them.
