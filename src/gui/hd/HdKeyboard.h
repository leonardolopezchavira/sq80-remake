// (port addition) The keyboard strip under the editor, as in the Mirage remake: 61 keys,
// C (MIDI 36) to C (MIDI 96), the SQ-80's own range. Played with the mouse; drawn at the
// window's resolution like the rest of the HD graphics.
#pragma once

#include "Bitmap.h"

namespace sq8l::gui {

struct HdKeyboard {
    static constexpr int kHeight = 84;  // the strip, form pixels (the window grows by this)
    static constexpr int kFirstNote = 36, kNumKeys = 61;

    // The note under (x, y) in strip coordinates (form pixels, y = 0 at the top of the
    // strip), or -1 between and around the keys.
    static int noteAt(float x, float y);

    // The strip at `scale` window pixels per form pixel into `out` (resized to the window's
    // width and the strip's height there); `pressed` is the note held down, or -1.
    static void render(double scale, Bitmap& out, int pressed);
};

}  // namespace sq8l::gui
