"""Gera o calendário editorial de janeiro a junho de 2027 (dia a dia).
Regras: plano 2027 v2 + decisões de 01/12/2026. Proporção de temas por formato: 30/25/25/20.
Saídas: calendario_2027_s1.json, calendario_2027_s1.xlsx e resumo_mensal.md"""
import datetime as dt, json
from collections import Counter, defaultdict

INICIO, FIM = dt.date(2026, 12, 2), dt.date(2027, 6, 30)
TESTE = dt.date(2026, 12, 7)          # semana de teste: grade completa a partir de 07/12/2026
CINCO_TONS = {dt.date(2026,12,2): 'No-poach', dt.date(2026,12,4): 'Wage-fixing', dt.date(2026,12,7): 'Troca de informações', dt.date(2026,12,9): 'Non-compete', dt.date(2026,12,11): 'Non-solicitation'}
ENTRESSAFRA_INICIO = dt.date(2026, 12, 12)
PRIMEIRO_EP = dt.date(2027, 2, 16)          # 1ª terça depois do Carnaval (09/02/2027): a confirmar
N_EPISODIOS = 30
FERIADOS = {dt.date(2026, 12, 25): 'Natal', dt.date(2027, 1, 1): 'Ano-novo', dt.date(2027, 2, 8): 'Carnaval', dt.date(2027, 2, 9): 'Carnaval',
            dt.date(2027, 3, 26): 'Sexta-feira Santa', dt.date(2027, 4, 21): 'Tiradentes',
            dt.date(2027, 5, 1): 'Dia do Trabalho', dt.date(2027, 5, 27): 'Corpus Christi'}
TEMAS = {'C': 'Concorrência', 'I': 'Comércio Internacional', 'A': 'Compliance e Acordos', 'E': 'Empresarial e Disputas'}
PESOS = {'C': 30, 'I': 25, 'A': 25, 'E': 20}

FORMATOS = {
    'RP': ('Reel do podcast + Short no YouTube', 'Reaproveitamento', '11h'),
    'RD': ('Reel com dados (gravado)', 'Novo', '11h'),
    'CN': ('Carrossel de notícia', 'Novo', '11h'),
    'CR': ('Carrossel do acervo escrito (Tratado, artigos, livros)', 'Reaproveitamento', '11h'),
    'LI': ('LinkedIn foto + texto', 'Reaproveitamento', '11h'),
    'EP': ('Episódio do podcast (Spotify e YouTube)', 'Novo', '08h30'),
    'ST': ('Stories automáticos', 'Reaproveitamento', 'ao longo do dia'),
    'HU': ('Reel de humor (leve, com gancho jurídico)', 'Novo', '18h'),
    'LV': ('Live ou aula aberta (funil da pós)', 'Novo', '19h'),
    'LC': ('Lançamento: aula aberta e abertura das inscrições', 'Novo', '19h'),
    'LF': ('Lançamento: fechamento das inscrições', 'Novo', '20h'),
    'VL': ('Você já leu? (texto seu, com link para a página do site)', 'Reaproveitamento', '18h'),
    'CU': ('Carrossel de curiosidades sobre você', 'Novo', '11h'),
}
STORY = {0: 'O que vem na semana', 1: 'Card do episódio ou do Reel com dados', 2: 'Enquete ligada ao carrossel',
         3: 'Você sabia? (1 dado com fonte)', 4: 'Resposta da enquete, com fonte', 5: 'Bastidor leve', 6: 'Data do dia ou da semana'}


class Rodizio:
    """Rodízio ponderado suave: distribui os temas na proporção 30/25/25/20 sem blocos repetidos."""
    def __init__(self):
        self.atual = {k: 0 for k in PESOS}
    def proximo(self):
        for k in PESOS: self.atual[k] += PESOS[k]
        k = max(self.atual, key=lambda x: self.atual[x]); self.atual[k] -= sum(PESOS.values()); return k


def episodios():
    eps, d = [], PRIMEIRO_EP
    while len(eps) < N_EPISODIOS:
        if d.weekday() in (1, 3) and d not in FERIADOS: eps.append(d)
        d += dt.timedelta(days=1)
    return eps


def main():
    eps = episodios(); ep_num = {d: i + 1 for i, d in enumerate(eps)}
    temporada = lambda d: eps[0] <= d <= eps[-1] + dt.timedelta(days=5)
    rod = defaultdict(Rodizio)
    dias, n_humor = [], 0
    d = INICIO
    while d <= FIM:
        wd = d.weekday(); itens = []
        def add(fmt, origem=None, tema=True, extra=''):
            nome, tipo, hora = FORMATOS[fmt]
            t = rod[fmt].proximo() if tema else None
            itens.append({'formato': fmt, 'nome': nome, 'tipo': tipo, 'hora': hora,
                          'tema': t, 'tema_nome': TEMAS.get(t, ''), 'origem': origem or '', 'obs': extra})
        em_temp = temporada(d)
        # Episódios
        if d in ep_num:
            add('EP', f'Episódio da temporada 2027/1, nº {ep_num[d]} de {N_EPISODIOS}', tema=False,
                extra='Tema conforme o convidado')
        if d < TESTE or (d < ENTRESSAFRA_INICIO and d not in CINCO_TONS):
            if d in CINCO_TONS:
                nome, tipo, hora = FORMATOS['RP']
                itens.append({'formato': 'RP', 'nome': nome, 'tipo': tipo, 'hora': hora, 'tema': 'C', 'tema_nome': TEMAS['C'],
                              'origem': f'Série cinco tons (#339): {CINCO_TONS[d]}', 'obs': 'Instagram agendado; YouTube aguarda reconexão do canal'})
            if d < TESTE:
                dias.append({'data': d.isoformat(), 'dia_semana': ['seg','ter','qua','qui','sex','sáb','dom'][wd], 'feriado': FERIADOS.get(d, ''), 'temporada': False, 'itens': itens})
                d += dt.timedelta(days=1); continue
        # Reels do podcast: ep. de terça -> qua, qui, sex; ep. de quinta -> sáb, dom, seg
        if d in CINCO_TONS:
            nome, tipo, hora = FORMATOS['RP']
            itens.append({'formato': 'RP', 'nome': nome, 'tipo': tipo, 'hora': hora, 'tema': 'C', 'tema_nome': TEMAS['C'],
                          'origem': f'Série cinco tons (#339): {CINCO_TONS[d]}', 'obs': 'Instagram agendado; YouTube aguarda reconexão do canal'})
        elif wd != 1 and d >= ENTRESSAFRA_INICIO:
            if em_temp:
                ref = d - dt.timedelta(days={2: 1, 3: 2, 4: 3, 5: 2, 6: 3, 0: 4}[wd])
                origem = f'Trecho do episódio nº {ep_num[ref]}' if ref in ep_num else 'Trecho do acervo (346 episódios)'
            else:
                origem = 'Trecho do acervo (346 episódios), prioridade para autores de referência'
            add('RP', origem, extra='Mesmo vídeo no IG (Reel) e no YouTube (Short), com título próprio em cada rede')
        # Reel com dados gravado: terça
        if wd == 1 and d not in FERIADOS:
            add('RD', 'Notícia quente da semana ou tese sua', extra='Você grava em selfie; roteiro e cards prontos')
        # Carrosséis: seg e sex notícia; qua acervo escrito
        if wd in (0, 4) and d not in FERIADOS: add('CN', 'Decisão, ato ou notícia da semana', extra='Comente PALAVRA para receber a decisão (só documento público)')
        if wd == 2 and d not in FERIADOS: add('CR', 'Tratado, artigos ou livros (Drive)', extra='Linhas do tempo, mapas e teses')
        # LinkedIn: seg, qua, sex
        if wd in (0, 2, 4) and d not in FERIADOS: add('LI', 'Versão do carrossel ou do Reel da semana', extra='Só foto e texto, sem vídeo')
        # Humor: sábado, a cada 2 semanas
        if wd == 5 and d.isocalendar()[1] % 2 == 0 and d not in FERIADOS:
            n_humor += 1; add('HU', 'Trend ou meme com trocadilho jurídico', tema=False, extra='Nunca sobre clientes, casos ou a pós')
        # Lançamentos de 2027/1 (um por mês, aquecendo a pós de outubro). Datas e produtos de mar a jun: proposta
        LANC = {dt.date(2027,2,25): ('C', 'Direito Administrativo Sancionador Concorrencial no CADE'),
                dt.date(2027,3,18): ('C', 'Condutas Coordenadas (proposta)'), dt.date(2027,4,15): ('I', 'Comércio Internacional (proposta)'),
                dt.date(2027,5,20): ('A', 'Acordos Antitruste: Leniência e TCC (proposta)'), dt.date(2027,6,17): ('C', 'Condutas Unilaterais (proposta)')}
        FECHA = {dt.date(2027,3,3): dt.date(2027,2,25), dt.date(2027,3,24): dt.date(2027,3,18), dt.date(2027,4,20): dt.date(2027,4,15),
                 dt.date(2027,5,26): dt.date(2027,5,20), dt.date(2027,6,23): dt.date(2027,6,17)}
        for k, dd in (('LC', d),) if d in LANC else ():
            t, prod = LANC[d]; nome, tipo, hora = FORMATOS['LC']
            itens.append({'formato': 'LC', 'nome': nome, 'tipo': tipo, 'hora': hora, 'tema': t, 'tema_nome': TEMAS[t],
                          'origem': f'Curso {prod}', 'obs': 'Campanha começa 30 dias antes (modelo no LANCAMENTOS-E-TRAFEGO-2027.md)'})
        if d in FECHA:
            t, prod = LANC[FECHA[d]]; nome, tipo, hora = FORMATOS['LF']
            itens.append({'formato': 'LF', 'nome': nome, 'tipo': tipo, 'hora': hora, 'tema': t, 'tema_nome': TEMAS[t],
                          'origem': f'Curso {prod}', 'obs': 'Último dia; depois, conteúdo de aula para quem entrou e para quem não entrou'})
        # Você já leu? todos os dias (a partir da semana de teste)
        add('VL', 'Obra do acervo: livro, livro organizado, capítulo, artigo acadêmico ou artigo de jornal', extra='Link no story do dia e na bio, para a página certa do site (seleção sua na planilha)')
        # Curiosidades: domingo, a partir de 13/12/2026
        if wd == 6 and d >= dt.date(2026, 12, 13):
            add('CU', 'Tema escolhido por você na planilha de seleção', tema=False, extra='Gera conexão; sem filhos ou clientes identificados, salvo decisão sua')
        # Stories
        add('ST', STORY[wd], tema=False)
        dias.append({'data': d.isoformat(), 'dia_semana': ['seg', 'ter', 'qua', 'qui', 'sex', 'sáb', 'dom'][wd],
                     'feriado': FERIADOS.get(d, ''), 'temporada': em_temp, 'itens': itens})
        d += dt.timedelta(days=1)
    json.dump({'gerado_em': '2026-12-02', 'primeiro_episodio': eps[0].isoformat(), 'ultimo_episodio': eps[-1].isoformat(),
               'formatos': FORMATOS, 'temas': TEMAS, 'dias': dias}, open('calendario_2027_s1.json', 'w'), ensure_ascii=False, indent=1)
    # resumo
    meses = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho']
    linhas = []
    tot_t = Counter(); tot_f = Counter(); tot_tipo = Counter()
    for m in [12, 1, 2, 3, 4, 5, 6]:
        its = [i for x in dias if int(x['data'][5:7]) == m for i in x['itens'] if i['formato'] != 'ST']
        f = Counter(i['formato'] for i in its); t = Counter(i['tema'] for i in its if i['tema']); tp = Counter(i['tipo'] for i in its)
        if m != 12: tot_t += t; tot_f += f; tot_tipo += tp
        n = sum(t.values())
        linhas.append(('dezembro/2026' if m == 12 else meses[m - 1], f, t, tp, n))
        if m != 12: pass
    with open('resumo_mensal.md', 'w') as o:
        o.write('| Mês | Episódios | Reels do podcast + Shorts | Reels com dados | Carrosséis (notícia + acervo) | LinkedIn | Humor | Lançamentos | Você já leu? | Curiosidades | Novo x Reaproveitamento | Concorrência | Com. Internacional | Compliance e Acordos | Empresarial |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n')
        for mes, f, t, tp, n in linhas:
            pct = lambda k: f"{t[k]} ({round(100 * t[k] / n)}%)" if n else '0'
            o.write(f"| {mes} | {f['EP']} | {f['RP']} | {f['RD']} | {f['CN'] + f['CR']} ({f['CN']} + {f['CR']}) | {f['LI']} | {f['HU']} | {f['LC']} | {f['VL']} | {f['CU']} | {tp['Novo']} x {tp['Reaproveitamento']} | {pct('C')} | {pct('I')} | {pct('A')} | {pct('E')} |\n")
        n = sum(tot_t.values())
        o.write(f"| **1º semestre 2027** | {tot_f['EP']} | {tot_f['RP']} | {tot_f['RD']} | {tot_f['CN'] + tot_f['CR']} | {tot_f['LI']} | {tot_f['HU']} | {tot_f['LC']} | {tot_f['VL']} | {tot_f['CU']} | {tot_tipo['Novo']} x {tot_tipo['Reaproveitamento']} | " +
                ' | '.join(f"{tot_t[k]} ({round(100 * tot_t[k] / n)}%)" for k in 'CIAE') + ' |\n')
    # planilha
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    wb = Workbook(); ws = wb.active; ws.title = 'Calendário jan-jun 2027'
    cab = ['Data', 'Dia', 'Feriado', 'Temporada do podcast', 'Formato', 'Novo ou reaproveitamento', 'Tema', 'Horário', 'Origem do conteúdo', 'Observação']
    ws.append(cab)
    for c in ws[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='681B55')
    cores = {'C': 'F3E8EF', 'I': 'E6EEF8', 'A': 'FBF0DC', 'E': 'E8F3EC'}
    for x in dias:
        for i in x['itens']:
            ws.append([dt.date.fromisoformat(x['data']), x['dia_semana'], x['feriado'], 'sim' if x['temporada'] else 'entressafra',
                       i['nome'], i['tipo'], i['tema_nome'] or '-', i['hora'], i['origem'], i['obs']])
            if i['tema']:
                for c in ws[ws.max_row]: c.fill = PatternFill('solid', fgColor=cores[i['tema']])
    for col, w in zip('ABCDEFGHIJ', [12, 6, 16, 14, 44, 18, 24, 14, 52, 60]): ws.column_dimensions[col].width = w
    for r in ws.iter_rows(min_row=2): r[0].number_format = 'DD/MM/YYYY'
    ws.freeze_panes = 'A2'; ws.auto_filter.ref = ws.dimensions
    wb.save('calendario_2027_s1.xlsx')
    print('episódios de', eps[0], 'a', eps[-1]); print(open('resumo_mensal.md').read())


if __name__ == '__main__':
    main()
