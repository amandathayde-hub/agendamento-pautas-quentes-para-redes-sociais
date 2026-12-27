import json, shutil, subprocess, datetime as dt, importlib.util
def load(p, n):
    sp = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
S = load('/home/user/dossie/entressafra/scripts/shorts2.py', 'S'); T = load('/home/user/dossie/entressafra/scripts/textos2.py', 'T')
OUT = '/home/user/meu-sistema/materiais/dossie/shorts-entressafra'
CUR = {'CC': 'Curso Condutas Coordenadas', 'CU': 'Curso Condutas Unilaterais', 'AC': 'Curso Atos de Concentração',
       'AA': 'Curso Acordos Antitruste: Leniência e TCC', 'FI': 'Curso Fundamentos e Interfaces', 'CI': 'Curso Comércio Internacional'}
TEMAS = {'C': 'Concorrência', 'I': 'Comércio Internacional', 'A': 'Compliance/Acordos', 'E': 'Societário e Empresarial',
         'R': 'Recuperação e Falência', 'T': 'Teoria Geral e Contratos', 'D': 'Direito Econômico e Interpretação'}
txt = {(e, s): (tema, cur, corpo, hs, yt) for e, s, tema, cur, corpo, hs, yt in T.NOVOS}
# ordem dos novos: primeiro short de cada episódio (figurões e mais vistos), depois os segundos
ORD = [26, 1, 37, 125, 164, 199, 13, 29, 52, 169, 2, 53, 87, 69]
novos_lista = [(e, 0) for e in ORD] + [(e, 1) for e in ORD]
# Amanda 04/12: Eros Grau falando ele mesmo no lugar dos trechos da Lílian (ep29)
novos_lista = [(26, 2) if x == (29, 0) else (26, 3) if x == (29, 1) else x for x in novos_lista]
novos = []
for nn, (e, k) in enumerate(novos_lista, start=25):
    ep = S.EPS[e]; sh = ep['shorts'][k]; tema, cur, corpo, hs, yt = txt[(e, sh['slug'])]
    src = f"/home/user/dossie/entressafra/render/ep{e}_{sh['slug']}.mp4"
    dst = f"{OUT}/{nn:02d}_ep{e}_{sh['slug']}.mp4"; shutil.copy(src, dst)
    leg = f"{sh['titulo']}\n\n{corpo}\n\nEpisódio completo: #{e} do Direito Empresarial Café com Leite.\n"
    if cur: leg += f"Para estudar o tema a fundo: {CUR[cur]}, no link da bio.\n"
    leg += f"\n{hs}"
    novos.append(dict(nn=nn, arquivo=dst, data=None, hora='11:00', tema=tema, titulo=sh['titulo'], legenda_ig=leg, titulo_yt=yt, episodio=e,
                      _conv=ep['conv'], _novo=True))
velhos = json.load(open(f'{OUT}/fila.json'))
convs = {}
for line in open(f'{OUT}/PUBLICACAO.md'):
    if line.startswith('| ') and line[2:4].isdigit():
        c = line.split('|'); convs[int(c[1])] = c[2].strip().split('(', 1)[1].rstrip(')')
for v in velhos: v['_conv'] = convs[v['nn']]; v['_novo'] = False
# datas
d, fim, slots = dt.date(2026, 12, 12), dt.date(2027, 2, 15), []
while d <= fim:
    if d.weekday() != 1: slots.append(d)
    d += dt.timedelta(days=1)
fila = [velhos[0]]; E = velhos[1:]; N = novos[:]; pe = pn = 0
while E or N:
    useN = N and (not E or (pn + 1) / len(novos) <= (pe + 1) / len(velhos[1:]))
    L = N if useN else E; prev = fila[-1]
    def ok(x, th): return x['episodio'] != prev['episodio'] and (not th or x['tema'] != prev['tema'])
    pick = next((x for x in L[:4] if ok(x, True)), None) or next((x for x in L[:4] if ok(x, False)), None) or L[0]
    L.remove(pick); fila.append(pick)
    if useN: pn += 1
    else: pe += 1
assert len(fila) <= len(slots)
# evita Forgioni em dias seguidos (16 e 17/12): troca 17/12 com 19/12
i=[x['nn'] for x in fila].index(3); j=[x['nn'] for x in fila].index(4); fila[i],fila[j]=fila[j],fila[i]
for x, s in zip(fila, slots): x['data'] = s.isoformat()
vazias = slots[len(fila):]
# Amanda 04/12: vagas de 11 a 15/02 com episódios de mais audiência e convidados de peso
EXTRA = [(259, 0), (251, 0), (314, 0), (323, 0), (243, 0)]
for nn, (e, k), s_ in zip(range(len(fila) + 1, 100), EXTRA, list(vazias)):
    ep = S.EPS[e]; sh = ep['shorts'][k]; tema, cur, corpo, hs, yt = txt[(e, sh['slug'])]
    src = f"/home/user/dossie/entressafra/render/ep{e}_{sh['slug']}.mp4"
    dst = f"{OUT}/{nn:02d}_ep{e}_{sh['slug']}.mp4"; shutil.copy(src, dst)
    leg = f"{sh['titulo']}\n\n{corpo}\n\nEpisódio completo: #{e} do Direito Empresarial Café com Leite.\n"
    if cur: leg += f"Para estudar o tema a fundo: {CUR[cur]}, no link da bio.\n"
    leg += f"\n{hs}"
    fila.append(dict(nn=nn, arquivo=dst, data=s_.isoformat(), hora='11:00', tema=tema, titulo=sh['titulo'], legenda_ig=leg, titulo_yt=yt,
                     episodio=e, _conv=ep['conv'], _novo=True))
vazias = slots[len(fila):]
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
for x in fila: x['convidado'] = x['_conv']
campos = ['nn', 'arquivo', 'data', 'hora', 'tema', 'titulo', 'legenda_ig', 'titulo_yt', 'episodio', 'convidado']
json.dump([{k: x[k] for k in campos} for x in fila], open(f'{OUT}/fila_v2.json', 'w'), ensure_ascii=False, indent=1)
DS = ['seg', 'ter', 'qua', 'qui', 'sex', 'sáb', 'dom']
md = ['# Shorts da entressafra, versão 2 (12/12/2026 a 15/02/2027)', '',
      'Status em 04/12/2026: todos os 57 shorts estão agendados no Metricool (Instagram + YouTube), com aprovação da Amanda. Publicação diária de quarta a segunda (sem terça), em horário rotativo conforme o calendário 2027. O podcast volta em 16/02/2027.', '',
      f'Fila com {len(fila)} shorts: os 24 já feitos e {len(novos)} novos (25 a {24+len(novos)}), de 14 episódios mais vistos no YouTube e com os convidados indicados (Eros Grau, Fábio Ulhoa Coelho, Francisco Müssnich, Manoel Justino Bezerra Filho, Renata Mota Maciel). Os novos se alternam com os já feitos, sem repetir episódio em dias seguidos e evitando o mesmo tema em sequência.', '',
      'Vagas sem short: ' + (', '.join(f"{DS[s.weekday()]} {s:%d/%m/%Y}" for s in vazias) or 'nenhuma') + '.', '',
      'Temas: ' + '; '.join(f'{k} = {v}' for k, v in TEMAS.items()) + '.', '',
      '| Data | NN | Episódio | Tema | Título | Duração | Novo? |', '|---|---|---|---|---|---|---|']
for x in fila:
    s = dt.date.fromisoformat(x['data'])
    md.append(f"| {DS[s.weekday()]} {s:%d/%m/%Y} 11h | {x['nn']:02d} | #{x['episodio']} ({x['_conv']}) | {TEMAS[x['tema']]} | {x['titulo']} | {dur(x['arquivo']):.0f} s | {'novo' if x['_novo'] else ''} |")
for s in vazias: md.append(f"| {DS[s.weekday()]} {s:%d/%m/%Y} 11h | | (vaga sem short) | | | | |")
md += ['', '## Legendas e títulos dos novos shorts', '', 'As legendas dos shorts 01 a 24 continuam em `PUBLICACAO.md` e também estão em `fila_v2.json`.', '']
for x in sorted([y for y in fila if y['_novo']], key=lambda y: y['data']):
    s = dt.date.fromisoformat(x['data'])
    md += [f"### {x['nn']:02d} · #{x['episodio']} · {s:%d/%m/%Y}", '', f"Arquivo: `{x['arquivo']}`", '', f"**Título YouTube:** {x['titulo_yt']}", '',
           '**Legenda Instagram:**', '', '```', x['legenda_ig'], '```', '']
open(f'{OUT}/PUBLICACAO_v2.md', 'w').write('\n'.join(md))
for x in fila: print(x['data'], f"{x['nn']:02d}", x['episodio'], x['tema'], x['_conv'][:28], '|', x['titulo'], '|', x['arquivo'].split('/')[-1])
print('vazias', [s.isoformat() for s in vazias])
