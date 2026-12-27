"""ver.py N [ini fim]  -> sem intervalo: segmentos com tempo; com intervalo: palavras com tempo"""
import sys, json
n = sys.argv[1]; segs = json.load(open(f'/home/user/dossie/entressafra/ep{n}_full.json'))
if len(sys.argv) == 2:
    for s in segs: print(f"{s['ini']:7.1f} {s['texto']}")
else:
    a, b = float(sys.argv[2]), float(sys.argv[3]); line = []
    for s in segs:
        for w in s['palavras']:
            if w['s'] >= a - 0.05 and w['e'] <= b + 0.05: line.append(f"{w['s']:.2f}:{w['w'].strip()}")
    for i in range(0, len(line), 10): print('  '.join(line[i:i+10]))
