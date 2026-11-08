import glob, os
def programs_from_file(path):
    d = open(path,'rb').read()
    out = []
    i = 0
    while True:
        s = d.find(b'\xf0\x0f\x02', i)
        if s < 0: break
        e = d.find(b'\xf7', s)
        if e < 0: break
        msg = d[s:e]; kind = msg[4] if len(msg) > 4 else None
        body = msg[5:]
        nyb = [(body[k] & 0xF) | ((body[k+1] & 0xF) << 4) for k in range(0, len(body)-1, 2)]
        if kind in (1, 2):
            for p in range(len(nyb)//102):
                out.append(bytes(nyb[p*102:(p+1)*102]))
        i = e + 1
    return out
def all_programs(root):
    progs = []
    for f in glob.glob(os.path.join(root,'**','*'), recursive=True):
        if f.lower().endswith('.syx'):
            try: progs += programs_from_file(f)
            except Exception: pass
    return progs
