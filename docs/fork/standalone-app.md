# Standalone macOS app (SQ8L.app)

This document describes the standalone app. The app is an addition of this fork. The
upstream project has only plug-ins.

## Summary

`SQ8L.app` operates SQ8L without a host. The app uses CoreAudio for audio output and
CoreMIDI for MIDI input. It contains the same engine and the same editor as the plug-ins.

The app has these parts:

- An app menu.
- An Audio/MIDI Settings window.
- Settings that the app keeps between launches.

The user library and `SQ8L.ini` are in the same folder as for the plug-ins:
`~/Library/Application Support/SQ8L`.

## App menu

| Menu | Item | Shortcut |
|---|---|---|
| SQ8L | About SQ8L | |
| SQ8L | Settings… | ⌘, |
| SQ8L | Hide SQ8L | ⌘H |
| SQ8L | Hide Others | ⌥⌘H |
| SQ8L | Show All | |
| SQ8L | Quit SQ8L | ⌘Q |
| Window | Minimize | ⌘M |

## Audio/MIDI Settings window

To open the window, select **SQ8L > Settings…** or push ⌘, (comma).

| Control | Function |
|---|---|
| Output device | Selects the audio output device. "System Default" uses the macOS default output. The list shows each device name without the manufacturer name. |
| Sample rate | Selects the sample rate. The list shows the rates of the device from 44.1 kHz and higher. |
| Buffer size | Selects the buffer size: 32, 64, 128, 256, 512, 1024 or 2048 samples. |
| Status line | Shows the sample rate, the buffer size and the latency in milliseconds. |
| MIDI inputs that play SQ8L | Shows one checkbox for each MIDI input. Clear a checkbox to disconnect that input. |
| Rescan MIDI | Finds MIDI inputs that you connected after the app started. |

All MIDI inputs are connected by default. A new MIDI input is also connected, unless you
cleared its checkbox before.

If the device does not accept a new setting, the app shows an alert. The app then keeps the
previous setting.

## Saved settings

The app saves the settings in the macOS user defaults. The domain is
`com.github.leonardolopezchavira.sq8l`.

| Key | Value |
|---|---|
| `AudioOutputDevice` | The device name. If the key is not there, the app uses the system default. |
| `SampleRate` | The sample rate in Hz. |
| `BufferSize` | The buffer size in samples. |
| `DisabledMIDIInputs` | The names of the MIDI inputs that you disconnected. |

The app applies the saved settings 0.3 seconds after the editor opens. If the saved device
is not connected, the app uses the system default. The app keeps the saved device name. When
you connect the device again, the app uses it at the next launch.

To go back to the default settings, quit the app and do this command:

```sh
defaults delete com.github.leonardolopezchavira.sq8l
```

## Technical description

### Base

The app is the DPF standalone program (format `jack`). On macOS, the build sets the DPF
option `FORCE_NATIVE_AUDIO_FALLBACK`. Thus, the program always uses CoreAudio and CoreMIDI.
It does not use JACK. CMake puts the program in an app bundle with the name `SQ8L.app`.

### DPF patch

Without changes, the DPF standalone program has these limits:

- It always opens the default output at 48 kHz.
- It opens no MIDI input.
- It has no menu bar.

`patches/dpf-standalone-settings.patch` adds these functions to
`DistrhoStandaloneUtils.hpp`:

| Function | Purpose |
|---|---|
| `getAudioOutputDeviceNames`, `getAudioOutputDeviceName`, `requestAudioOutputDevice` | List and select the output device by name. |
| `getSupportedSampleRates`, `getCurrentSampleRate`, `requestSampleRateChange` | List and change the sample rate. The plug-in gets the new rate through a native sample-rate callback. |
| `getMIDIInputNames` | List the MIDI inputs that are present now. |
| `getDisabledMIDIInputs`, `setDisabledMIDIInputs` | Disconnect MIDI inputs by name. |

All changes to the device, the sample rate and the buffer size use one path that opens the
audio stream again. If the new setting fails, that path goes back to the previous setting.
The patch also corrects two problems in that path: a memory leak of the audio buffer, and a
second creation of the MIDI ring buffers.

### Start-up hook

`src/plugin/StandaloneHook.h` declares the function pointer `g_sq8lStandaloneStart`. The
editor calls the function when it opens, if the pointer is not null.

Only `src/plugin/mac/StandaloneSettings.mm` sets the pointer. CMake links this file only
into `SQ8L.app`. Thus, the pointer is null in all plug-in formats, and the plug-ins do not
change.

The start-up function does these steps:

1. It installs the app menu.
2. After 0.3 seconds, it connects all MIDI inputs, except the disconnected inputs.
3. It applies the saved output device, sample rate and buffer size.

If the program uses a real JACK server, the app does not apply the saved settings. JACK
then controls the audio and MIDI settings.

### Info.plist

`src/plugin/mac/StandaloneInfo.plist.in` is the template for `Info.plist`. It sets these
values:

- The bundle identifier `com.github.leonardolopezchavira.sq8l`.
- The minimum macOS version 10.15.
- The icon file `SQ8L.icns`.
- The text for `NSMicrophoneUsageDescription`. macOS shows this text if it asks for
  microphone access. The app does not record audio.

### Self-test

If the environment variable `SQ8L_SELFTEST` is set to `1`, the app does a self-test on the
real CoreAudio system. The self-test does these checks:

- It selects an output device.
- It changes the sample rate.
- It changes the buffer size to 256 samples.
- It makes sure that the app refuses a device that is not there.
- It lists the MIDI inputs and sets the disconnected inputs.
- It opens the settings window.

The app writes each result to the standard output. At the end, it writes `SELFTEST OK` or
`SELFTEST FAILED`, and then it quits. The macOS workflow does this self-test with the
BlackHole virtual output. Refer to [build-and-release.md](build-and-release.md).
