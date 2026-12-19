# Build and release changes

This document describes the changes of this fork to the build, the tests, the packaging
and the release. For the full build procedure, refer to the
[upstream README](https://github.com/sq8l-revival/SQ8L#building-from-source).

## Build (CMake)

On macOS, `CMakeLists.txt` has these changes:

- The list of formats contains `jack`. This is the DPF standalone program.
- The DPF option `FORCE_NATIVE_AUDIO_FALLBACK` is set. Thus, the program always uses
  CoreAudio and CoreMIDI.
- The target `SQ8L-jack` is an app bundle. Its name is `SQ8L.app`, and its bundle
  identifier is `com.github.leonardolopezchavira.sq8l`.
- The target `SQ8L-jack` also compiles `src/plugin/mac/StandaloneSettings.mm` with ARC and
  links the Cocoa framework.
- After the build, CMake copies `resources/icon/SQ8L.icns` into the bundle.
- CMake applies `patches/dpf-standalone-settings.patch` to DPF, together with the upstream
  patches.

On Windows and Linux, the build does not change.

To make a universal build on macOS, do these commands:

```sh
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_OSX_ARCHITECTURES="arm64;x86_64" -DCMAKE_OSX_DEPLOYMENT_TARGET=10.15
cmake --build build
```

The build writes the app to `build/bin/SQ8L.app` and the plug-ins to `build/bin/`.

## Package

`tools/package.sh` copies `SQ8L.app` into the macOS package if the build made the app. The
script signs the app with an ad hoc signature (`codesign --deep --sign -`) and then
verifies the signature.

## Workflows

| Workflow | Start | Function |
|---|---|---|
| `mac-standalone.yml` | Each push to `main`, or manual start | Builds and tests on macOS, and publishes the `mac-latest` release. |
| `release.yml` | Manual start only | Builds and tests on macOS, and publishes a numbered release. |
| `build.yml` | Manual start only | Builds and tests on macOS, Windows and Linux. This is the upstream workflow. |

The fork runs only one macOS job on each push, because macOS minutes are expensive on
private repositories. To start `build.yml`, go to **Actions > build > Run workflow**.

`build.yml` also has a new step: `sq8l_render_check --split-layer`. Refer to
[split-layer.md](split-layer.md).

### mac-standalone.yml

The workflow uses the `macos-latest` runner. It does these steps:

1. It makes a universal build (arm64 and x86_64).
2. It makes sure that `SQ8L.app` contains the two architectures (`lipo -verify_arch`) and
   that `Info.plist` is correct (`plutil -lint`).
3. It installs the BlackHole 2ch virtual output and does the self-test of the app
   (`SQ8L_SELFTEST=1`). Refer to [standalone-app.md](standalone-app.md).
4. It compares the engine output with the original on arm64
   (`sq8l_render_check --regression tests/regression`).
5. It makes `SQ8L-macOS-universal.zip` with `tools/package.sh`.
6. It installs the Audio Unit from the zip file and validates it with
   `auval -v aumu SQ8L SQ8L`.
7. It keeps the zip file as a workflow artifact.
8. It moves the `mac-latest` tag to the new commit and uploads the zip file to the
   `mac-latest` release.

The `mac-latest` release is a pre-release. Each push to `main` replaces its zip file.

### release.yml

The workflow makes a numbered release of the macOS build. To start it, go to
**Actions > release > Run workflow**, and type the new tag (for example `v1.0.0-remake.1`).

The workflow does these steps:

1. It makes sure that the tag starts with `v` and does not exist.
2. It adds the tag to the commit before the build. Thus, the app shows the version number
   without the commit ID.
3. It makes a universal build and does the regression and SPLIT/LAYER tests.
4. It makes `SQ8L-macOS-universal.zip` and validates the Audio Unit.
5. It pushes the tag and publishes the release with the zip file.

The release text comes from `.github/fork-release-notes.md`. Before a release, update this
file.

> **Note:** The fork does not publish Windows or Linux builds.
