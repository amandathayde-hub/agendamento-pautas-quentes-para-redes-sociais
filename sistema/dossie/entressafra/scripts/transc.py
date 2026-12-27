import sys, json, time
sys.path.insert(0, '/home/user/dossie/scripts')
import transcrever as T
from faster_whisper import WhisperModel
BASE = "Amanda Athayde, Direito Empresarial Café com Leite, CADE, antitruste, "
P = {
 224: "Mariana de Saboya Furtado, antidumping, STJ, defesa comercial, SECEX, DECOM, SDCOM, Gecex, Camex, dumping, OMC.",
 254: "Carolina Pagotto Trevizo, desconsideração da personalidade jurídica, Lei Anticorrupção, CGU, acordo de leniência, compliance.",
 328: "João Otávio Bacchi Gutinieki, private enforcement, ação de reparação de danos, cartel, Poder Judiciário, Lei 12.529, Lei 14.470.",
 268: "Calixto Salomão Filho, Lex monopolia, monopólio, poder econômico, Marcial Pons, concorrência.",
 291: "Maria Augusta Viegas, TCU, SecexConsenso, solução consensual, acordos, consensualidade, Tribunal de Contas da União.",
 319: "Nelson Eizirik, M&A, fusões e aquisições, Quartier Latin, earn-out, due diligence, sociedade anônima, CVM.",
 331: "Ana Sofia Monteiro, litigância regulatória, plataformas digitais, big techs, Google, Apple, DMA, Digital Markets Act, CADE.",
 335: "Marcos Aurélio Paiva Mansur de Freitas, associações, sociedades empresárias, transformação, Código Civil, SAF, tese de láurea.",
 300: "Tratado de Direito dos Acordos Sancionadores, Marcial Pons, leniência, TCC, termo de compromisso de cessação, TAC, colaboração premiada, CGU, CVM, Banco Central, ANPP.",
 133: "Curso de Defesa Comercial e Interesse Público, Saraiva Jur, antidumping, medidas compensatórias, salvaguardas, interesse público, SECEX, SDCOM, Gecex, Camex, OMC.",
 162: "Paula Forgioni, Fundamentos do Antitruste, Revista dos Tribunais, CADE, Lei 12.529, Sherman Act, Ordem econômica.",
 286: "Juliana Domingues, Eduardo Molan Gaban, Direito Antitruste, Saraiva, CADE, Senacon, cartel, atos de concentração.",
}
m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4)
for n in map(int, sys.argv[1:]):
    t0 = time.time()
    segs, info = m.transcribe(T.load(f'/home/user/dossie/entressafra/ep{n}.m4a'), initial_prompt=BASE + P[n],
                              vad_filter=True, beam_size=1, word_timestamps=True, language='pt')
    out = [{'ini': round(s.start, 2), 'fim': round(s.end, 2), 'texto': s.text.strip(),
            'palavras': [{'w': w.word, 's': round(w.start, 2), 'e': round(w.end, 2)} for w in s.words]} for s in segs]
    json.dump(out, open(f'/home/user/dossie/entressafra/ep{n}_full.json', 'w'), ensure_ascii=False)
    print('FIM', n, round(time.time() - t0), flush=True)
