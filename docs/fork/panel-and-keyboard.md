# ESQ-1 panel look, keyboard strip and app icon

This document describes three visual changes of this fork. The design follows the
Mirage remake. The changes apply to the standalone app
and to all plug-in formats.

## ESQ-1 panel look

The editor keeps the layout of the original. Only the colors and the style change. The new
style follows the front panel of the Ensoniq ESQ-1.

| Item | Original | This fork |
|---|---|---|
| Panel | Original artwork | Matte charcoal in a grey case |
| Signal flow lines | Original color | Yellow |
| Labels | Original style | White, upright |
| Oscillator area | No box | A light grey "digital waveform memory" box behind the oscillator buttons |
| Logo | Original logo | Off-white block letters, a cyan triangle between "Q" and "8", and the legend "Digital Wave Synthesizer" |
| Band | Red band | A grey stripe and a cyan stripe |
| Program number | Red digits | The colors of the vacuum fluorescent display (VFD) |
| Teal buttons | Teal | Small flat yellow caps |
| WRITE, INIT and program arrows | Red or original color | Small flat cream caps |
| All other buttons | Original style | Small flat black caps |
| Status bars | Blue-grey | Charcoal, the same as the panel |

The changes are in `src/gui/hd/HdPanel.cpp` and `src/gui/hd/HdRenderer.cpp`. The comments
in the code start with "(port)". The function `drawButton` keeps the original button style,
but the editor does not use it. The function `drawCap` draws the new caps.

## Keyboard strip

A keyboard strip is below the editor. You play it with the mouse.

| Property | Value |
|---|---|
| Keys | 61, from C2 to C7 (MIDI notes 36 to 96). This is the range of the SQ-80. |
| Velocity | 100 |
| MIDI channel | 1 |
| Notes at one time | 1 |

To play a note, push the left mouse button on a key. To play the adjacent notes, move the
mouse along the keys while you hold the button. To stop the note, release the button. The
other mouse buttons have no function on the strip.

The strip sends the notes with the DPF function `sendNote`. The notes go through the same
path as notes from MIDI.

### Window size

The strip is 84 form pixels high (`HdKeyboard::kHeight`). Thus, the default window size
changes from 626 × 430 to 626 × 514 (`DISTRHO_UI_DEFAULT_HEIGHT` in
`src/plugin/DistrhoPluginInfo.h`). OPTIONS → Zoom keeps the new aspect ratio.

The strip is drawn at the resolution of the window, the same as the other HD graphics. The
code is in `src/gui/hd/HdKeyboard.cpp` and `src/gui/hd/HdKeyboard.h`. `SQ8LUI.cpp` draws
the strip again only when the held note or the window size changes.

## App icon

`SQ8L.app` has its own icon. The icon shows these items:

- "SQ" in grey, heavy, geometric capital letters.
- A light grey stripe above a cyan stripe.
- "DIGITAL WAVE SYNTHESIZER" in small white capital letters.

| File | Purpose |
|---|---|
| `tools/make_icon.py` | Draws `resources/icon/SQ8L.png` and `resources/icon/SQ8L.icns`. |
| `tools/wordmark.py` | Draws the letters "SQ". `make_icon.py` uses it. |
| `resources/icon/SQ8L.icns` | The icon file. CMake copies it into `SQ8L.app`. |

To make the icon again, do this command. Python and Pillow are necessary.

```sh
python3 tools/make_icon.py <path to a sans-serif font> resources/icon
```
