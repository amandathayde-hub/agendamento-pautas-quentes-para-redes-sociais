"""Calendário editorial v4 (dez/2026 a jun/2027), adaptado ao "Plano Redes Sociais 2027" da Amanda (04/12/2026).
Projetos: podcast (episódios ter/qui 6h + Shorts de cada episódio), Shorts "Você já ouviu este episódio?" na entressafra,
Café com Tese Jurídica (dias úteis, IG + LinkedIn), pautas quentes (8 por semana, 2 por tema, ela escolhe 8 de 16),
Curiosidades (Reel "causo", quinzenal a partir de 10/01/2027) e humor (quinzenal). Sem venda de cursos: só direcionamento suave.
Horários dos Shorts em rodízio para teste. Saídas: calendario_2027_s1.json e .xlsx"""
import datetime as dt, json, pathlib

INICIO, FIM = dt.date(2026, 12, 2), dt.date(2027, 6, 30)
CINCO_TONS = {dt.date(2026,12,2): 'No-poach', dt.date(2026,12,4): 'Wage-fixing', dt.date(2026,12,7): 'Troca de informações',
              dt.date(2026,12,9): 'Non-compete', dt.date(2026,12,11): 'Non-solicitation'}
ENTRESSAFRA = (dt.date(2026, 12, 12), dt.date(2027, 2, 15))
PAUTAS_INICIO = dt.date(2026, 12, 7)
FERIAS = (dt.date(2026, 12, 21), dt.date(2027, 1, 3))   # semanas de festas: pautas quentes só em carrossel
PRIMEIRO_EP = dt.date(2027, 2, 16)   # Amanda 05/12: episódios ter/qui até o fim de junho (38)
FERIADOS = {dt.date(2026, 12, 25): 'Natal', dt.date(2027, 1, 1): 'Ano-novo', dt.date(2027, 2, 8): 'Carnaval', dt.date(2027, 2, 9): 'Carnaval',
            dt.date(2027, 3, 26): 'Sexta-feira Santa', dt.date(2027, 4, 21): 'Tiradentes', dt.date(2027, 5, 1): 'Dia do Trabalho',
            dt.date(2027, 5, 27): 'Corpus Christi'}
TEMAS = {'C': 'Concorrência', 'I': 'Comércio Internacional', 'A': 'Compliance e Acordos', 'E': 'Empresarial e Disputas'}
HORAS_TESTE = ['11h', '18h', '07h', '20h', '13h']   # rodízio dos Shorts para comparar horários
FORMATOS = {
    'EP': ('Episódio do podcast (Spotify e YouTube)', 'Novo', '06h'),
    'RS': ('Short do episódio (IG Reel + YouTube Short)', 'Reaproveitamento', 'rodízio'),
    'RE': ('Short "Você já ouviu este episódio?" (entressafra)', 'Reaproveitamento', 'rodízio'),
    'CT': ('Café com Tese Jurídica (carrossel IG + LinkedIn)', 'Reaproveitamento', '08h'),
    'CN': ('Pauta quente: carrossel de notícia (IG + LinkedIn)', 'Novo', '12h'),
    'RV': ('Pauta quente: Reel seu ⚖️☕ (você publica por fora)', 'Novo', '18h'),
    'RD': ('Pauta quente: Reel com dados', 'Novo', '18h'),
    'CU': ('Curiosidades sobre mim (Reel "causo")', 'Novo', '11h'),
    'HU': ('Humor (leve, com gancho jurídico)', 'Novo', '18h'),
    'ST': ('Stories automáticos', 'Reaproveitamento', 'ao longo do dia'),
}
STORY = {0: 'O que vem na semana', 1: 'Card do episódio ou do Reel', 2: 'Enquete ligada à pauta quente',
         3: 'Você sabia? (1 dado com fonte)', 4: 'Resposta da enquete, com fonte', 5: 'Bastidor leve', 6: 'Data do dia ou da semana'}
# pautas quentes: 8 vagas por semana (2 por tema); os temas giram a cada semana
SLOTS = {0: ['CN', 'RV'], 1: ['RD'], 2: ['CN', 'RV'], 3: ['RD'], 4: ['CN', 'RV']}
BASE = ['C', 'I', 'A', 'E', 'I', 'C', 'E', 'A']
CICLO = {'C': 'I', 'I': 'A', 'A': 'E', 'E': 'C'}
CURIOSIDADES = ['Por que "Café com Leite"? A origem do nome do podcast', 'A Farofa, vira-lata e membro oficial da família',
                'A academia e eu: por que treino', 'Minha rotina de escrita: como saíram 9 livros em 10 anos']


def episodios():
    eps, d = [], PRIMEIRO_EP
    while d <= FIM:
        if d.weekday() in (1, 3) and d not in FERIADOS: eps.append(d)
        d += dt.timedelta(days=1)
    return eps


def item(fmt, tema=None, origem='', obs='', hora=None):
    nome, tipo, h = FORMATOS[fmt]
    return {'formato': fmt, 'nome': nome, 'tipo': tipo, 'hora': hora or h, 'tema': tema, 'tema_nome': TEMAS.get(tema, ''), 'origem': origem, 'obs': obs}


def main():
    cct = {x['data']: x for x in json.load(open(pathlib.Path(__file__).parent.parent / 'cct' / 'agenda_cct.json'))}
    fila = {}
    fp = pathlib.Path('/home/user/dossie/entressafra/fila_v2.json')
    if fp.exists():
        try:
            for x in json.load(open(fp)): fila[x.get('data')] = x
        except Exception: pass
    eps = episodios(); N_EPISODIOS = len(eps); ep_num = {d: i + 1 for i, d in enumerate(eps)}
    temporada = lambda d: eps[0] <= d <= eps[-1] + dt.timedelta(days=5)
    dias, n_short, n_cu = [], 0, 0
    d = INICIO
    while d <= FIM:
        wd = d.weekday(); its = []; fer = d in FERIADOS
        if d in ep_num:
            its.append(item('EP', origem=f'Episódio {ep_num[d]} de {N_EPISODIOS} da temporada 2027/1', obs='Publicação pela edição do podcast'))
        hora = lambda: HORAS_TESTE[n_short % len(HORAS_TESTE)]
        if d in CINCO_TONS:
            its.append(item('RS', 'C', f'Série cinco tons (#339): {CINCO_TONS[d]}', 'Instagram e YouTube agendados', hora='11h'))
        elif ENTRESSAFRA[0] <= d <= ENTRESSAFRA[1] and not fer:   # Amanda 05/12: terça liberada
            f = fila.get(d.isoformat(), {})
            orig = f"Short {f['nn']:02d} · ep. #{f.get('episodio', '?')} ({f.get('convidado', '')}): {f.get('titulo', '')}" if f else 'Vaga livre: sem short na fila (repetir um dos mais vistos ou deixar sem post)'
            h = '11h' if d == ENTRESSAFRA[0] else hora()
            its.append(item('RE', {'R': 'E', 'T': 'E', 'D': 'C'}.get(f.get('tema'), f.get('tema')) if f else None, orig, 'Leva para o episódio e para o site do podcast. Horário em teste', hora=h)); n_short += 1
        elif temporada(d) and wd != 1 and not fer:
            ref = d - dt.timedelta(days={2: 1, 3: 2, 4: 3, 5: 2, 6: 3, 0: 4}[wd])
            if ref in ep_num:
                its.append(item('RS', None, f'Trecho {"123"[{2: 0, 3: 1, 4: 2, 5: 0, 6: 1, 0: 2}[wd]]} do episódio {ep_num[ref]}', 'Sempre com a voz do convidado. Tema do episódio. Horário em teste', hora=hora())); n_short += 1
        if d.isoformat() in cct:
            c = cct[d.isoformat()]
            its.append(item('CT', c['tema'], f"{c['edicao']} · {c['titulo']}", (c['foco'] + ' · ' if c['foco'] else '') + 'CTA: aba Autora do site, salvar e enviar'))
        if d >= PAUTAS_INICIO and wd in SLOTS and not fer:
            semana = (d - PAUTAS_INICIO).days // 7
            temas = BASE[:]
            for _ in range(semana % 4): temas = [CICLO[t] for t in temas]
            pos = sum(len(SLOTS[k]) for k in SLOTS if k < wd)
            for j, fmt in enumerate(SLOTS[wd]):
                if FERIAS[0] <= d <= FERIAS[1] and fmt != 'CN': continue
                t = temas[pos + j]
                its.append(item(fmt, t, 'Pauta quente da semana (você escolhe 8 de 16 sugestões na sexta)',
                                'Conectar ao curso relacionado, sem venda' + (' · Reel ⚖️☕ que você grava e publica por fora' if fmt == 'RV' else ' · você grava; eu edito' if fmt == 'RD' else '')))
        if wd == 6 and d >= dt.date(2027, 1, 10) and (d - dt.date(2027, 1, 10)).days % 14 == 0:   # Amanda 04/12: Curiosidades começa em 2027
            tema_cu = CURIOSIDADES[n_cu] if n_cu < len(CURIOSIDADES) else 'Tema a escolher na planilha'
            its.append(item('CU', None, tema_cu, 'Você grava contando o causo; eu edito')); n_cu += 1
        if wd == 5 and d >= dt.date(2026, 12, 19) and (d - dt.date(2026, 12, 19)).days % 14 == 0 and not fer:
            its.append(item('HU', None, 'Trend ou meme com trocadilho jurídico', 'Nunca sobre clientes, casos ou a pós'))
        if d >= PAUTAS_INICIO: its.append(item('ST', None, STORY[wd]))
        dias.append({'data': d.isoformat(), 'dia_semana': ['seg', 'ter', 'qua', 'qui', 'sex', 'sáb', 'dom'][wd],
                     'feriado': FERIADOS.get(d, ''), 'temporada': temporada(d), 'itens': its})
        d += dt.timedelta(days=1)
    json.dump({'gerado_em': '2026-12-04', 'versao': 4, 'primeiro_episodio': eps[0].isoformat(), 'ultimo_episodio': eps[-1].isoformat(),
               'horas_teste': HORAS_TESTE, 'formatos': FORMATOS, 'temas': TEMAS, 'dias': dias},
              open('calendario_2027_s1.json', 'w'), ensure_ascii=False, indent=1)
    import openpyxl
    from openpyxl.styles import Font, PatternFill
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Calendário'
    ws.append(['Data', 'Dia', 'Feriado', 'Temporada', 'Formato', 'Novo ou reaproveitado', 'Tema', 'Horário', 'Origem', 'Observação'])
    for c in ws[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='681B55')
    for x in dias:
        for i in x['itens']:
            ws.append([dt.date.fromisoformat(x['data']), x['dia_semana'], x['feriado'], 'sim' if x['temporada'] else 'entressafra',
                       i['nome'], i['tipo'], i['tema_nome'], i['hora'], i['origem'], i['obs']])
    for col, w in zip('ABCDEFGHIJ', [12, 6, 14, 12, 44, 18, 22, 10, 70, 50]): ws.column_dimensions[col].width = w
    ws.freeze_panes = 'A2'; ws.auto_filter.ref = ws.dimensions
    wb.save('calendario_2027_s1.xlsx')
    from collections import Counter
    f = Counter(i['formato'] for x in dias for i in x['itens']); print(dict(f))
    t = Counter(i['tema'] for x in dias for i in x['itens'] if i['tema'] and x['data'] >= '2027-01-01'); n = sum(t.values())
    print({k: f'{v/n:.0%}' for k, v in t.items()})


if __name__ == '__main__':
    main()
