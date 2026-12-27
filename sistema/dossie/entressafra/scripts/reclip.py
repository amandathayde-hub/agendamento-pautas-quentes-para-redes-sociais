import sys
sys.path.insert(0, '/home/user/dossie/scripts')
import transcrever as T
from faster_whisper import WhisperModel
n, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); pr = sys.argv[4] if len(sys.argv) > 4 else None
au = T.load(f'/home/user/dossie/entressafra/ep{n}.m4a')[int(a*16000):int(b*16000)]
m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=2)
segs, _ = m.transcribe(au, beam_size=5, language='pt', initial_prompt=pr)
print(' '.join(s.text for s in segs))
