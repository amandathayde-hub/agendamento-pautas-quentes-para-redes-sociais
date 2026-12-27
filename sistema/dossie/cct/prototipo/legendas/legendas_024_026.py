"""Legendas do Café com Tese #024 a #026, no mesmo padrão de legendas_017_023.py (reaproveita a função legenda()).
Acrescenta as chaves '024'...'026' em legendas.json SEM alterar as existentes.
Uso: python3 legendas_024_026.py"""
import json, pathlib, re
import legendas_017_023 as M
AQUI = pathlib.Path(__file__).parent
L = {}
L['024'] = dict(aba='jornais', abre='A íntegra está na aba {aba} do meu site{link}.', envie='quem gere contratos de infraestrutura',
 gancho="E se uma disputa contratual não precisasse parar a obra?",
 corpo="""Essa é a ideia dos dispute boards (DBs): comitês que acompanham a execução de contratos complexos, de alto vulto e de longa duração. Em regra, têm três especialistas. Mesmo que uma parte discorde da decisão do comitê, a obra continua, e o tema vai depois para a arbitragem ou o Judiciário, como perdas e danos.

No ConJur, com Cynthia Ruas e Maria Augusta Rost, mostramos como os DBs se diferenciam da mediação e da arbitragem e onde está a base legal no setor público: as Leis 14.133/2021 e 8.987/1995. Os DBs surgiram em grandes obras nos EUA, nos anos 1970. Em 1995, o Banco Mundial passou a exigi-los nos contratos que financia acima de US$ 10 milhões.

Para nós, os DBs representam uma evolução na forma como o Brasil lida com disputas contratuais.""",
 pergunta="O que ainda falta para que os dispute boards virem rotina nos contratos com a Administração Pública?",
 ref="ATHAYDE, Amanda; RUAS, Cynthia; ROST, Maria Augusta. Dispute boards na forma como o país lida com disputas contratuais. Consultor Jurídico (ConJur), 6 ago. 2024.",
 tags="#disputeboards #arbitragem #infraestrutura")
L['025'] = dict(aba='organizados', abre='O livro está na aba {aba} do meu site{link}.', envie='quem atua com arbitragem e contratos públicos',
 gancho="Arbitragem privada, arbitragem com o poder público e consenso no TCU: o que pesquisam os alunos da pós em Direito da UnB?",
 corpo="""Organizei, com Maria Augusta Rost, Arthur Romano Arcuri e Vitor Veloso, o livro "Estudos em arbitragem privada e pública, consensualidade e soluções alternativas de conflitos na administração pública". Ele reúne artigos dos alunos do Programa de Pós-Graduação em Direito da UnB.

A Parte 1 trata de arbitragem privada: societário e concorrencial, recuperação judicial, esportes e terceiros. A Parte 2, de arbitragem com a Administração Pública: sanções em concessões, saneamento, reequilíbrio pós-COVID, liminares e precatórios. A Parte 3, de consensualidade: em menos de três anos, a SecexConsenso, do TCU, recebeu 42 solicitações de solução consensual, 83% delas em infraestrutura, com 19 acordos homologados.

Assino capítulos sobre arbitragem como remédio em disputas concorrenciais, sobre esportes e concorrência e sobre os acordos na SecexConsenso.""",
 pergunta="A solução consensual no TCU deve virar o caminho padrão para os conflitos em grandes contratos de infraestrutura?",
 ref="ATHAYDE, Amanda; ROST, Maria Augusta; ARCURI, Arthur Romano; VELOSO, Vitor (org.). Estudos em arbitragem privada e pública, consensualidade e soluções alternativas de conflitos na administração pública. Brasília: Universidade de Brasília, Faculdade de Direito, 2026.",
 tags="#arbitragem #consensualidade #administracaopublica")
L['026'] = dict(aba='capitulos', abre='Mais sobre o texto na aba {aba} do meu site{link}.', envie='quem atua em conselhos e diretorias',
 gancho="Acionistas podem cobrar dos diretores o prejuízo de um cartel? No Japão, já cobraram.",
 corpo="""Na ação derivada, o acionista processa os administradores em nome da companhia, e o valor recuperado vai para ela. No Japão, em 2014, um acordo mediado pela Justiça levou 22 ex-administradores de uma fabricante de cabos a pagar à companhia JPY 520 milhões, cerca de US$ 5 milhões, por não terem prevenido nem reportado cartéis. Foi o maior valor já pago numa ação desse tipo no país.

No capítulo que publiquei em 2017 na coletânea Competition Law and Policy in Latin America (Kluwer), quando chefiava a Unidade de Leniência do Cade, proponho três situações em que isso caberia no Brasil, pela Lei das S.A.: o administrador que praticou a infração; o que soube e se omitiu, inclusive sem buscar leniência ou acordo; e o que foi negligente em prevenir. As duas primeiras violam o dever de lealdade. A terceira, o de diligência, sujeito à business judgment rule.

Para administradores leais e diligentes, um programa de compliance robusto pode ser um trunfo importante na defesa. O texto é de 2017, quando não se conheciam precedentes no Brasil.""",
 pergunta="O administrador que não leva a empresa à leniência a tempo deve responder pessoalmente perante os acionistas?",
 ref="ATHAYDE, Amanda. Shareholders' Damage Claims Against Company Directors for Antitrust Violations? The Japanese Experience and Possible Lessons to Brazil and Latin America. In: SILVEIRA, Paulo Burnier da (ed.). Competition Law and Policy in Latin America: Recent Developments. Alphen aan den Rijn: Kluwer Law International, 2017. p. 239-253.",
 tags="#governancacorporativa #antitruste #compliance")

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
