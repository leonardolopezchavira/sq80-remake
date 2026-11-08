// Fork addition: lets the standalone app run start-up code from inside the editor.
// The pointer is null in every plug-in format; only the standalone program
// (src/plugin/mac/StandaloneSettings.mm, linked into SQ8L.app alone) sets it.
#pragma once

#include "DistrhoUtils.hpp"

START_NAMESPACE_DISTRHO

extern void (*g_sq8lStandaloneStart)();

END_NAMESPACE_DISTRHO
