"""Junta tempos.json (narrar_kokoro.py) e legendas.txt (uma cena por linha) num HTML pronto.
Uso: python3 montar.py <template.html> <pasta_narracao> <saida.html> <timing_saida.json>"""
import sys, json, re
tpl, pasta, out, tj = sys.argv[1:5]
T = json.load(open(f'{pasta}/tempos.json')); S, d = T['starts'], T['durs']
W = [l.strip() for l in open(f'{pasta}/legendas.txt') if l.strip()]
sp = lambda x: [s for s in re.split(r'(?<=[.:?])\s+', x) if s]
caps = []
for i in range(len(S)):
    ws = sp(W[i]); ss = sp(open(f'{pasta}/s{i}.txt').read())
    assert len(ws) == len(ss), (i, ws, ss)
    L = sum(map(len, ss)); t = S[i]
    for a, b in zip(ws, ss):
        du = d[i]*len(b)/L; caps.append([round(t, 2), round(t+du, 2), a]); t += du
T['caps'] = caps; json.dump(T, open(tj, 'w'), ensure_ascii=False)
open(out, 'w').write(open(tpl).read().replace('__TIMING__', json.dumps(T, ensure_ascii=False)))
print(T['total'])
