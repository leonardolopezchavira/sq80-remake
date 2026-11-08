import json, sys, os, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
out = sys.argv[1]
j = json.load(open(os.path.join(out,'wavedir.json')))
rom = np.frombuffer(open(os.path.join(out,'waverom.bin'),'rb').read(), dtype=np.uint8)
for r in j['raw']:
    seg = rom[r['start']:r['start']+r['length']].astype(float)
    if r['zero_at'] >= 0: seg = seg[:r['zero_at']]
    x = seg - 128
    if len(x) < 16: r['cycles']=None; continue
    if r['zero_at'] < 0:  # looping: fundamental = strongest low harmonic bin of whole table
        sp = np.abs(np.fft.rfft(x))
        sp[0] = 0
        k = int(np.argmax(sp[1:len(sp)//2]))+1
        # fundamental is the gcd-like lowest strong bin
        strong = np.where(sp > 0.25*sp.max())[0]
        r['cycles'] = int(np.gcd.reduce(strong)) if len(strong) else k
    else:
        r['cycles'] = None
json.dump(j, open(os.path.join(out,'wavedir.json'),'w'), indent=1)
# plot each user wave's middle zone
fig, axs = plt.subplots(15,5, figsize=(20,36))
for i,(n,row) in enumerate(zip(j['names'], j['multisample'])):
    r = j['raw'][row[6]]
    seg = rom[r['start']:r['start']+r['length']].astype(float)-128
    if r['zero_at']>=0: seg=seg[:r['zero_at']]
    ax = axs[i//5][i%5]; ax.plot(seg, lw=.5); ax.set_title(f"{i} {n} raw{row[6]} cyc={r['cycles']}", fontsize=9); ax.set_xticks([]); ax.set_yticks([])
plt.tight_layout(); plt.savefig(os.path.join(out,'waves.png'), dpi=60)
for r in j['raw'][:82]: print(r['index'], r['length'], 'res', r['res'], 'cycles', r['cycles'])
