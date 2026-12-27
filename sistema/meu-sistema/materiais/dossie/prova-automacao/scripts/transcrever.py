"""Transcreve áudios com faster-whisper (small), idioma automático. Uso: transcrever.py ARQ_AUDIO SAIDA_JSON"""
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
PROMPT = ("Amanda Athayde, Direito Empresarial Café com Leite, Pinheiro Neto, UnB, CADE, SECEX, SDCOM, "
          "antitruste, defesa comercial, antidumping, leniência, acordos sancionadores, compliance, Farofa, Mercosul, União Europeia, WIT Women Inside Trade, Migalhas, IBRAC, WICADE.")
_m = None
def model():
    global _m
    if _m is None: _m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4)
    return _m
def load(path):
    raw = subprocess.run(['ffmpeg','-nostdin','-i',path,'-f','s16le','-ac','1','-ar','16000','-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
def run(path):
    segs, info = model().transcribe(load(path), initial_prompt=PROMPT, vad_filter=True, beam_size=1)
    segs = [{'ini': round(s.start,1), 'fim': round(s.end,1), 'texto': s.text.strip()} for s in segs]
    return {'idioma': info.language, 'prob_idioma': round(info.language_probability,2), 'duracao': round(info.duration,1), 'segmentos': segs}
if __name__ == '__main__':
    for a, o in zip(sys.argv[1::2], sys.argv[2::2]):
        json.dump(run(a), open(o,'w'), ensure_ascii=False, indent=1)
