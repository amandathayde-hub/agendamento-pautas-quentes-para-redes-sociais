import sys, json, time
sys.path.insert(0, '/home/user/dossie/scripts')
import transcrever as T
from faster_whisper import WhisperModel
BASE = "Amanda Athayde, Direito Empresarial Café com Leite, "
P = {
 259: "Guilherme Penalva, insolvência transnacional, direito internacional, Lei 11.101, capítulo VI-A, lei modelo UNCITRAL, recuperação judicial.",
 251: "Ivo Waisberg, conceito, autonomia e princípios do direito empresarial, Código Comercial, empresa, mercado.",
 314: "Fábio Ulhoa Coelho, A primeira lei, Hamurábi, história do direito, direito comercial.",
 323: "Otávio Carvalho Silva Neto, recuperação de empresa e falência, análise jurídica e econômica, regimes da crise, insolvência.",
 243: "Erasmo Valladão Azevedo e Novaes França, Herbert Wiedemann, direito societário, fundamentos, tradução, interesse social.",
 26: "Eros Roberto Grau, Por que tenho medo dos juízes, interpretação e aplicação do direito, princípios, STF, ministro, juízes, ponderação.",
 1: "Paula Andrea Forgioni, A evolução do direito comercial brasileiro, da mercancia ao mercado, atos de comércio, teoria da empresa, Código Comercial.",
 13: "Marlon Tomazette, Curso de Direito Empresarial, teoria geral, direito societário, empresário, sociedade limitada, sociedade anônima.",
 29: "Lílian Cintra de Melo, Eros Roberto Grau, A ordem econômica na Constituição de 1988, livre iniciativa, livre concorrência, artigo 170.",
 52: "Paula Andrea Forgioni, Teoria Geral dos Contratos Empresariais, contratos mercantis, boa-fé, usos e costumes, Código Civil.",
 169: "Marcelo Sacramone, recuperação judicial, falência, Lei 11.101, insolvência, credores, plano de recuperação, assembleia geral de credores.",
 2: "Ângelo Gamba Prata de Carvalho, Cesare Vivante, Tratado de Direito Comercial, Revista de Direito Mercantil, unificação do direito privado.",
 53: "Judith Martins-Costa, A boa-fé no direito privado, boa-fé objetiva, Código Civil, deveres anexos, contratos.",
 87: "Tiago Eler, Joanna Rymarowicz, Material Adverse Change, MAC clause, M&A, pandemia, fusões e aquisições, closing, signing.",
 69: "André Luiz Santa Cruz Ramos, Manual de Registro das Sociedades Limitadas, DREI, Junta Comercial, registro empresarial, sociedade limitada.",
 37: "Fábio Ulhoa Coelho, ação de dissolução parcial da sociedade, apuração de haveres, sócio, sociedade limitada, CPC, Código de Processo Civil.",
 125: "Francisco Antunes Maciel Müssnich, Chico Müssnich, Ernesto de Moraes Leme, ações preferenciais, sociedades anônimas, Lei das S.A., 1933.",
 164: "Manoel Justino Bezerra Filho, Lei de Recuperação e Falência, Lei 11.101, recuperação judicial, falência, Lei 14.112, credores.",
 199: "Renata Mota Maciel, Paulo Rogério Bonini, cláusula ipso facto, recuperação judicial, deferimento do processamento, contratos, Lei 11.101.",
}
MAXS = 1500
m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4)
for n in map(int, sys.argv[1:]):
    t0 = time.time()
    au = T.load(f'/home/user/dossie/entressafra/ep{n}.m4a')[:MAXS * 16000]
    segs, info = m.transcribe(au, initial_prompt=BASE + P[n], vad_filter=True, beam_size=1, word_timestamps=True, language='pt')
    out = [{'ini': round(s.start, 2), 'fim': round(s.end, 2), 'texto': s.text.strip(),
            'palavras': [{'w': w.word, 's': round(w.start, 2), 'e': round(w.end, 2)} for w in s.words]} for s in segs]
    json.dump(out, open(f'/home/user/dossie/entressafra/ep{n}_full.json', 'w'), ensure_ascii=False)
    print('FIM', n, round(time.time() - t0), flush=True)
