# SPLIT/LAYER page

This document describes the SPLIT/LAYER page. The page is an addition of this fork. The
original SQ8L and the upstream port do not have it. The SQ-80 hardware has this page.

## Summary

The SPLIT/LAYER page is the fourth sub-page of the MODE page. It comes after the two EMU
sub-pages. With this page, one key can play up to four programs.

| Parameter | Display | Values | Function |
|---|---|---|---|
| LAYER | `LAYER=` | OFF, 000 to 127 | A program that plays together with this program. With SPLIT on, LAYER plays only below the split key. |
| SPLIT | `SPLIT=` | OFF, 000 to 127 | A program that plays in place of this program, from the split key and higher. |
| SPL LYR | `SPLYR=` | OFF, 000 to 127 | A program that plays together with the SPLIT program, from the split key and higher. |
| KEY | `KEY=` | C-1 to G9 | The split key. This is the lowest key of the SPLIT program. The default is C4 (MIDI note 60). |

## Rules

- A partner is a program place (000 to 127) in the same bank as the program that you play.
  The SQ-80 also refers to partners by place.
- Keep a program and its partners in the same bank. If you move a program to a different
  bank, its partners change.
- Each partner plays with its own settings, for example MONO and VSTEAL.
- Only the program that you play controls the split and the layers. The SPLIT/LAYER
  settings of the partners have no effect.
- A key with a layer uses two voices.

> **Note:** All programs from before this change have all partners OFF and the split key at
> C4. Examples are programs from the original SQ8L, library files, bank files,
> host projects and SysEx files. These programs give the same output as before.

## Program bytes

The settings use four program bytes that the original never writes. Thus, all older
programs have the value 0 in these bytes.

| Offset | Parameter index | Type | Parameter | Range | Meaning |
|---|---|---|---|---|---|
| 0x198 | 376 | u8 | LAYER | 0 to 128 | 0 = OFF. n = place n-1 in the same bank. |
| 0x199 | 377 | u8 | SPLIT | 0 to 128 | Same as LAYER. |
| 0x19a | 378 | u8 | SPL LYR | 0 to 128 | Same as LAYER. |
| 0x19b | 379 | s8 | KEY | -60 to 67 | Offset from C4 (MIDI note 60). 0 = C4. |

These rows replace the rows "(not in the GUI)" for the same offsets in
`docs/modules/program.md`.

The original parameter descriptor gives the type s8 to these three partner bytes.
`EditBuffer.cpp` changes the type to u8, because the value 128 must be possible. No other
code reads these bytes.

The code names are `ofs::Layer`, `ofs::Split`, `ofs::SplitLayer` and `ofs::SplitKey`. The
helper functions are `programLink` and `programSplitKey` in `Program.h`.

## SysEx

The SQ-80 keeps the SPLIT/LAYER page in bytes 0x60 to 0x63 of its 102-byte program
(nybbles 0xc0 to 0xc7). The original SQ8L does not read or write these bytes.

| SQ-80 byte | Content |
|---|---|
| 0x60 | Split key, bits 0 to 6 (MIDI note number). |
| 0x61 | LAYER: bit 7 = on, bits 0 to 6 = partner place. |
| 0x62 | SPLIT: bit 7 = on, bits 0 to 6 = partner place. |
| 0x63 | SPL LYR: bit 7 = on, bits 0 to 6 = partner place. |

Import (`programFromNybbles`):

- A partner without bit 7 stays OFF.
- The port reads the split key only if one or more partners are on.

Export (`programToNybbles`):

- The port writes these bytes only for a program that has a partner or a split key that is
  not C4.
- For all other programs, the export is the same, byte for byte, as the export of the
  original.

An SQ-80 place from 40 to 79 refers to its cartridge. After import, such a place refers to
the program at that place in the SQ8L bank. This is also true for a bank that you import at
a different place.

`programFromSq80Bytes` does not read these bytes. The port uses this function only to make
the factory banks, which are stored as precomputed data.

## Engine

`Master::midiNoteOn` plays a key in up to four parts:

| Part | Program | Keys |
|---|---|---|
| 0 | The current program | Below the split key. If SPLIT is OFF, all keys. |
| 1 | LAYER | Same keys as part 0. |
| 2 | SPLIT | The split key and higher. |
| 3 | SPL LYR | Same keys as part 2. |

`Synth` sets `Master::resolveLink(place)`. This function gives the library program at that
place in the bank of the edit buffer. The library is a fixed array. Thus, a voice can keep
its program pointer while it plays.

Each part goes through the note callback of the original (`playPart`, which is
LAB_00463388 for each part). Each part has these items:

- Its own program. `noteEvent` has a new `prog` argument. `startVoice` gives this program
  to `v.program` through `voiceProgram_`.
- Its own note stacks. Part 0 uses `noteStacks_`. Parts 1 to 3 use `partStacks_`. The port
  resets the two sets of stacks together.

The voices of a part keep the part number in the low half of the note ID:
`programNumber << 16 | part`. This has these results:

- The scans for retrigger and mono find only the voices of the same part.
- A mono program is mono for each part.
- The bend modes that use the newest key read the stacks of the voice's part
  (`partStacks(noteId)`).

The release compares only the low half of the note ID, as in the original. Thus, a key
release goes to all parts. This is also true after a program change.

A program without partners uses only part 0. This is the same path as in the original. The
releases of parts 1 to 3 find no voice and change only their own stacks.

## Editor

The MODE page string in `GuiLogicData.cpp` has a fourth sub-page, `[SPLIT/LAYER]`. The
parameter table is `kParams_17_3`. `kMaxSubPages` is 4. `Formatters.cpp` has two new
formatters:

- `Fmt::LinkProg`: 0 shows `OFF`. n shows the place n-1 with three digits.
- `Fmt::SplitKey`: shows the offset from C4 as a note name, from C-1 to G9.

## Tests

| Test | What it checks |
|---|---|
| `sq8l_render_check --regression tests/regression` | All 243 cases give the same output as the original. |
| `sq8l_render_check --split-layer` | The programs that a key plays, the split key, the releases (also after a program change), mono for each part, and the SysEx bytes. No input files are necessary. |
| `tests/test_gui_extensions.py` | The parameters of the SPLIT/LAYER sub-page, the display text, and the program bytes. |
