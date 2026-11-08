# SQ-80 wave ROM format

Wave ROM banks 0–3 are the chips **2202, 2204, 2203, 2205** (the same data as the 256 KB SQ80m voice ROM).
Bank 0 is identical to the ESQ-1 wave ROM.

| OS offset (64 KB image = low + high) | Contents |
|---|---|
| `0x63B9` | 75 wave names, 6 characters each |
| `0x1000` | Multisample table: 75 × 16 raw-wave indices, one per pitch zone |
| `0x14B0` | Raw-wave table: 151 × `[page, wsr, tune_semi, tune_frac]` |

`wsr` bits: 7–6 bank, 5–3 table size (256 << n bytes), 2–0 address resolution.
`tune_semi` is a signed semitone offset (GLINT uses 84/72/67/60/48/43/36/24/19/12).
Sampled one-shots end with a `0x00` byte, which is where the DOC stops.
