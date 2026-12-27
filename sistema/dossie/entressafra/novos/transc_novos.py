import json,sys,time
from faster_whisper import WhisperModel
import numpy as np
BASE="Amanda Athayde, Direito Empresarial Café com Leite, "
P={275:"Lucas Gabriel Walker, Luis Henrique Perroni Fernandes, cláusulas de earn-out, não concorrência, M&A, Cade, atos de concentração.",
   258:"Julia Flores Schütt, compliance, direito penal, programas de integridade, Lei Anticorrupção, privatização da tutela penal.",
   234:"Ana Frazão, Prêmio Nobel de Economia de 2024, Acemoglu, Robinson, Johnson, instituições, Por que as nações fracassam, big techs."}
MAXS=1500
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
for n in map(int,sys.argv[1:]):
    t0=time.time(); au=np.fromfile(f'ep{n}.pcm',dtype=np.int16).astype(np.float32)/32768.0
    segs,_=m.transcribe(au,initial_prompt=BASE+P[n],vad_filter=True,beam_size=1,word_timestamps=True,language='pt')
    out=[{'ini':round(s.start,2),'fim':round(s.end,2),'texto':s.text.strip(),'palavras':[{'w':w.word,'s':round(w.start,2),'e':round(w.end,2)} for w in s.words]} for s in segs]
    json.dump(out,open(f'ep{n}_full.json','w'),ensure_ascii=False); print('FIM',n,round(time.time()-t0),flush=True)
