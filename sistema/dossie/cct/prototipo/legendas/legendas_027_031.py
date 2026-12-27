"""Legendas do Café com Tese #027 a #031, no mesmo padrão de legendas_024_026.py (reaproveita a função legenda()).
Acrescenta as chaves '027'...'031' em legendas.json SEM alterar as existentes.
A aba 'livros' (Livros publicados) é registrada aqui, em tempo de execução, com a mesma URL de legendas.py; nenhum outro script foi modificado.
Uso: python3 legendas_027_031.py"""
import json, pathlib, re
import legendas_017_023 as M
AQUI = pathlib.Path(__file__).parent
M.URL.setdefault('livros', 'https://amandaathayde.com.br/livros-publicados/')
M.ABA.setdefault('livros', 'Livros publicados')
L = {}
L['027'] = dict(aba='livros', abre='O livro está na aba {aba} do meu site{link}.', envie='quem estuda ou atua com Direito da Concorrência',
 gancho="Mais de uma década de artigos sobre concorrência, reunidos em um só livro.",
 corpo="""Em "Estudos em Direito da Concorrência" (2024), reuni os artigos acadêmicos e de jornais que publiquei até 2023 e que considero os mais relevantes. O livro está organizado em seis blocos: política pública de defesa da concorrência, interfaces jurídicas, atos de concentração, condutas unilaterais, condutas coordenadas e ações privadas de reparação civil.

Os temas vão de gênero e antitruste, inteligência artificial, videogames e futebol (SAF) a fusões verticais e conglomerais, gun jumping, preços predatórios, hub and spoke, no poach, leniência e TCC. O último bloco trata da reparação de danos, inclusive da Lei 14.470/2022.

Um dos textos é "As três ondas do antitruste no Brasil", de 2017: a consolidação do Cade e do controle de estruturas, o foco em cartéis e, por vir, as condutas unilaterais.""",
 pergunta="Qual tema do antitruste brasileiro mais mudou desde que esses textos foram escritos?",
 ref="ATHAYDE, Amanda. Estudos em Direito da Concorrência. Editora Expert, 2024.",
 tags="#direitodaconcorrencia #antitruste #cade")
L['028'] = dict(aba='jornais', abre='A íntegra está na aba {aba} do meu site{link}.', envie='quem cuida de compliance e integridade',
 gancho="Lei Anticorrupção: o que mudou com o Decreto 11.129/2022?",
 corpo="""Publicado em 12/07/2022, o decreto substituiu o Decreto 8.420/2015, depois de mais de sete anos, e incorporou regras que estavam em portarias, instruções normativas e entendimentos da CGU e da AGU.

No JOTA, com José Alexandre Buaiz Neto, Daniel Costa Rebello, Camila Sobrinho e Luana Graziela Alves Fernandes, destacamos as mudanças. Na investigação preliminar, o prazo passou a 180 dias, com prorrogação indefinida, e passou a ser possível pedir busca e apreensão judicial. Na multa, o decreto indica só percentuais máximos: até 5% de redução por programa de integridade e 3% de agravante por reincidência, por exemplo. Na leniência, a reparação integral da parcela incontroversa do dano virou requisito, algo que a lei não prevê.

Para nós, os parâmetros de redução da multa na leniência (art. 47) são uma iniciativa importante para dar maior segurança jurídica às negociações, já que a Lei Anticorrupção não prevê imunidade total.""",
 pergunta="Indicar só o percentual máximo da multa trouxe mais discricionariedade do que previsibilidade?",
 ref="BUAIZ NETO, José Alexandre; REBELLO, Daniel Costa; ATHAYDE, Amanda; SOBRINHO, Camila; FERNANDES, Luana Graziela Alves. Novos ventos no combate à corrupção no Brasil: o que há de novo no Decreto Federal nº 11.129/2022, que regulamenta a Lei Anticorrupção? JOTA, 13 jul. 2022.",
 tags="#leianticorrupcao #compliance #leniencia")
L['029'] = dict(aba='academicos', abre='A íntegra está na aba {aba} do meu site{link}.', envie='quem atua em disputas empresariais e reparação de danos',
 gancho="A nova lei de danos concorrenciais vale para as ações que já estavam em curso?",
 corpo="""A Lei 14.470/2022 entrou em vigor em 16/11/2022 e mudou as ações privadas de reparação de danos concorrenciais, mas não trouxe regra de transição.

Na Revista de Defesa da Concorrência, com Carolina Pagotto Trevizo, separamos as normas novas em processuais (a decisão do Cade como base para a tutela da evidência; o repasse do sobrepreço que não se presume) e materiais (prescrição de 5 anos a partir do julgamento final do Cade; ressarcimento em dobro nos cartéis). As processuais valem de imediato para os processos em curso. As materiais seguem a lei do tempo dos fatos.

Na prescrição, as ações ajuizadas até 15/11/2022 ficam com o prazo antigo de 3 anos, como decidiu a Terceira Turma do STJ no REsp 2.095.107/SP. Para nós, a maior dificuldade está nas normas materiais, nas ações em curso e nas que ainda serão ajuizadas sobre fatos anteriores à lei.""",
 pergunta="O ressarcimento em dobro deve alcançar ações ajuizadas depois da lei sobre cartéis anteriores a ela?",
 ref="ATHAYDE, Amanda; TREVIZO, Carolina Pagotto. Se, quando e como aplicar a Lei nº 14.470/2022 nas ações reparatórias por danos concorrenciais? Revista de Defesa da Concorrência, v. 11, n. 2, p. 172-191, 2023.",
 tags="#reparacaodedanos #antitruste #direitoempresarial")
L['030'] = dict(aba='organizados', abre='O livro está na aba {aba} do meu site{link}.', envie='quem negocia acordos com o poder público',
 gancho="Leniência, ANPP, TCC, bets: os acordos com o poder público em um só livro.",
 corpo="""Organizei, com Luiz Ros e Camila Monferrari, o livro "Estudos em Consensualismo e Acordos com o Poder Público" (Amanuense, 2025). Ele reúne pesquisas dos alunos da disciplina que ofertei no Programa de Pós-Graduação em Direito da UnB em 2024.1.

São onze partes: temas gerais; leniência anticorrupção na CGU e na AGU, com interfaces com TCU, Receita e Carf; whistleblowing; solução consensual no TCU; leniência do Ministério Público; leniência e TCC no Cade; APS e termo de compromisso no BC e na CVM; ANPP; ANPC; colaboração premiada; e termo de compromisso nas bets.

No capítulo de abertura, proponho distinguir acordos de natureza dúplice, que exigem colaboração e alavancagem investigativa, de acordos de natureza singular, que só encerram, suspendem ou evitam o processo. Assino também capítulos sobre whistleblowing e sobre o termo de compromisso na lei das bets.""",
 pergunta="Faz sentido exigir colaboração investigativa em acordos que só encerram o processo?",
 ref="ATHAYDE, Amanda; ROS, Luiz; MONFERRARI, Camila (org.). Estudos em Consensualismo e Acordos com o Poder Público. 1. ed. São Paulo: Amanuense, 2025.",
 tags="#acordos #leniencia #consensualidade")
L['031'] = dict(aba='jornais', abre='A íntegra está na aba {aba} do meu site{link}.', envie='quem redige contratos de trabalho e de M&A',
 gancho="Os EUA baniram a cláusula de não concorrência com trabalhadores. E as empresas brasileiras?",
 corpo="""Em 23/04/2024, a FTC aprovou, por 3 a 2, uma regra que trata a não concorrência com trabalhadores como método desleal de competição. Ficaram de fora as cláusulas já existentes de executivos seniores, a venda de empresa de boa-fé (sem participação mínima) e acordos de confidencialidade e de não solicitação que não impeçam um novo emprego.

No Migalhas, com André Peyneau Cúrcio e Maurício Fróes Guidi, lembramos que a proibição se refere aos EUA, e não ao Brasil. Ainda assim, empresas brasileiras com empregados nos EUA devem olhar para os seus expatriados e acompanhar se haverá tentativa de aplicar a regra quando o controlador tem sede lá. Sugerimos três cuidados mínimos: um quadro global de quem está sujeito à cláusula, justificativa para cada uma e assessoria jurídica em caso de dúvida.

Aqui, a cláusula é admitida com escopo limitado, prazo razoável, território e remuneração condizente. O tema pede um olhar atento no Brasil.""",
 pergunta="A decisão da FTC deve influenciar a análise do Cade sobre não concorrência em contratos de trabalho?",
 ref="ATHAYDE, Amanda; CÚRCIO, André Peyneau; GUIDI, Maurício Fróes. O que regra que bane cláusula de não concorrência sinaliza no Brasil. Migalhas, 3 maio 2024. Em inglês: Non-compete clauses ban in the US and its signal for Brazilian companies. SSRN, out. 2024.",
 tags="#naoconcorrencia #direitodotrabalho #antitruste")

if __name__ == '__main__':
    M.L = L
    arq = AQUI / 'legendas.json'
    todas = json.load(open(arq))
    antes = {k: v for k, v in todas.items() if k not in L}
    for e in L:
        todas[e] = {'ig': M.legenda(e, 'ig'), 'li': M.legenda(e, 'li')}
    for k, v in antes.items():
        assert todas[k] == v
    rx = re.compile('[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]')
    for e in L:
        for r in ('ig', 'li'):
            t = todas[e][r]
            assert not rx.search(t), (e, r)
            assert len(re.findall(r'#[A-Za-zÀ-ú]', t.split('\n\n')[-1])) <= 3
            assert 'omente' not in t
            if r == 'li': assert 'rraste' not in t and 'carrossel' not in t.lower()
    json.dump(todas, open(arq, 'w'), ensure_ascii=False, indent=1)
    print('ok', sorted(todas))
