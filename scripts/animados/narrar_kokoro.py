"""Narração com Kokoro TTS (Apache-2.0), vozes pt-BR alternadas.
Uso: python3 narrar_kokoro.py <pasta_com_sN.txt> <modelo.onnx> <voices.bin> <speed> <N_cenas>
Gera kN.wav, narr_k.wav e tempos.json (inícios e durações) na pasta."""
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
pasta, mod, voc, speed, n = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5])
k = Kokoro(mod, voc); V = ['pf_dora', 'pm_alex']
d = []; sr = 24000; gap = 0.25; lead = 0.3
for i in range(n):
    s, sr = k.create(open(f'{pasta}/s{i}.txt').read(), voice=V[i % 2], speed=speed, lang='pt-br')
    idx = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, idx[0]-4000):idx[-1]+2400]
    sf.write(f'{pasta}/k{i}.wav', s, sr); d.append(len(s)/sr)
t = lead; S = []
for x in d: S.append(round(t, 3)); t += x + gap
sil = lambda x: np.zeros(int(x*sr), dtype=np.float32)
parts = [sil(lead)]
for i in range(n): parts += [sf.read(f'{pasta}/k{i}.wav', dtype='float32')[0], sil(gap)]
parts.append(sil(0.7)); sf.write(f'{pasta}/narr_k.wav', np.concatenate(parts), sr)
json.dump({'starts': S, 'durs': d, 'total': t+0.7, 'vozes': [V[i % 2] for i in range(n)]}, open(f'{pasta}/tempos.json', 'w'))
print([round(x, 1) for x in d], round(t+0.7, 1))
