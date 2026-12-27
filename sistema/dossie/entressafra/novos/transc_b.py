import json,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
au=np.fromfile('ep275b.pcm',dtype=np.int16).astype(np.float32)/32768.0
segs,_=m.transcribe(au,initial_prompt="Amanda Athayde, Luis Henrique Perroni Fernandes, cláusula de não concorrência, Cade, Lei 12.529, atos de concentração, earn-out, STJ, cinco anos.",vad_filter=True,beam_size=1,word_timestamps=True,language='pt')
O=1440
out=[{'ini':round(s.start+O,2),'fim':round(s.end+O,2),'texto':s.text.strip(),'palavras':[{'w':w.word,'s':round(w.start+O,2),'e':round(w.end+O,2)} for w in s.words]} for s in segs]
json.dump(out,open('ep275b_full.json','w'),ensure_ascii=False)
for x in out: print(int(x['ini']),x['texto'])
