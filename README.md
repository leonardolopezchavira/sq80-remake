# SQ-80 Remake

A native Apple Silicon (M1+) remake of the Ensoniq SQ-80 / ESQ-1 synthesizer, in the spirit of
Siegfried Kullmann's SQ8L. It will build as an **AU**, a **VST3** and a **standalone app**.

**No Ensoniq ROM data is included.** On first launch the synth asks you where your own SQ-80
wave ROM files are (`2202.bin`–`2205.bin`, or a single 256 KB `SQ80m voice rom`).

## Status
- [x] SQ-80 wave directory decoded from the OS ROM (75 waves → 151 raw waves, 16 pitch zones)
- [x] ESQ-1/SQ-80 SysEx bank framing (40 × 102-byte programs, low nibble first)
- [ ] Full program bit-field map (in progress)
- [ ] Synth engine (3 osc/voice, CEM3379-style 4-pole filter, 4 envelopes, 3 LFOs)
- [ ] JUCE plugin + GitHub Actions macOS build
- [ ] A/B against SQ8L

## Tools
- `tools/extract_waves.py`: builds `wavedir.json` and a combined wave ROM image from your ROM dumps
- `tools/analyze_waves.py`: works out cycles per table and draws a contact sheet of all 75 waves
- `tools/syx.py`: reads ESQ-1/SQ-80 single-program and bank SysEx files

See `docs/` for the reverse-engineered formats.
