"""Decode the SQ-80 wave directory from the OS ROM and pull the raw waves from the wave ROMs.
Usage: python3 extract_waves.py <os_low> <os_high> <2202> <2204> <2203> <2205> <outdir>"""
import sys, json, struct, os
lo, hi, *chips, out = sys.argv[1:]
osr = open(lo,'rb').read() + open(hi,'rb').read()
wave_rom = b''.join(open(c,'rb').read() for c in chips)  # bank order: 2202,2204,2203,2205
NAMES_AT, MS_AT, RAW_AT, NWAVES = 0x63b9, 0x1000, 0x14b0, 75
names = [osr[NAMES_AT+i*6:NAMES_AT+i*6+6].decode().strip() for i in range(NWAVES)]
ms = [list(osr[MS_AT+i*16:MS_AT+i*16+16]) for i in range(NWAVES)]
nraw = max(max(r) for r in ms) + 1
raw = []
for i in range(nraw):
    page, wsr, p2, p3 = osr[RAW_AT+i*4:RAW_AT+i*4+4]
    bank, size_code, res = wsr >> 6, (wsr >> 3) & 7, wsr & 7
    length = 256 << size_code
    start = bank*65536 + page*256
    data = wave_rom[start:start+length]
    z = data.find(b'\x00')  # DOC halts/loops at a zero sample
    raw.append(dict(index=i, page=page, wsr=wsr, bank=bank, size_code=size_code, res=res,
                    length=length, start=start, p2=p2, p3=p3, zero_at=z))
os.makedirs(out, exist_ok=True)
json.dump(dict(names=names, multisample=ms, raw=raw), open(os.path.join(out,'wavedir.json'),'w'), indent=1)
open(os.path.join(out,'waverom.bin'),'wb').write(wave_rom)
print(len(names), 'waves,', nraw, 'raw waves')
