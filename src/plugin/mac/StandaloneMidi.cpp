// Fork addition, linked into the standalone app (SQ8L.app) only.
//
// DPF's standalone program on macOS plays through CoreAudio and receives MIDI through
// CoreMIDI, but it opens no MIDI input until the plug-in asks for it. SQ8L has no MIDI
// settings page of its own, so the editor calls this when it opens: every MIDI input
// present at launch (keyboards, controllers, the IAC bus) is connected to the synth.
#include "DistrhoStandaloneUtils.hpp"
#include "StandaloneHook.h"

START_NAMESPACE_DISTRHO

namespace {

void openAllMidiInputs()
{
    if (isUsingNativeAudio() && supportsMIDI() && !isMIDIEnabled())
        requestMIDI();
}

struct Install {
    Install() { g_sq8lStandaloneStart = openAllMidiInputs; }
} install;

}  // namespace

END_NAMESPACE_DISTRHO
