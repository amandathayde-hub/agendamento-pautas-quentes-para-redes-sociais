"""Legendas do Café com Tese #017 a #023, no padrão novo (07/12/2026): sem emojis, primeira linha = gancho,
no máximo 3 hashtags, CTA "Salve e envie para ...". LinkedIn sem referência a carrossel e fechando com pergunta técnica.
Acrescenta as chaves '017'...'023' em legendas.json SEM alterar as existentes (legendas.py não foi modificado).
Uso: python3 legendas_017_023.py"""
import json, pathlib, re
AQUI = pathlib.Path(__file__).parent
BIO = "Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC."
URL = {'jornais': 'https://amandaathayde.com.br/artigos-de-jornais/', 'academicos': 'https://amandaathayde.com.br/artigos-academicos/',
       'capitulos': 'https://amandaathayde.com.br/capitulos-de-livros/', 'organizados': 'https://amandaathayde.com.br/livros-organizados/',
       'outras': 'https://amandaathayde.com.br/outras-publicacoes/'}
ABA = {'jornais': 'Artigos de jornais', 'academicos': 'Artigos acadêmicos', 'capitulos': 'Capítulos de livros',
       'organizados': 'Livros organizados', 'outras': 'Outras publicações'}
L = {}
L['017'] = dict(aba='outras', abre='Mais sobre o guia na aba {aba} do meu site{link}.', envie='quem atua com defesa comercial',
 gancho="Uma medida antidumping pode deixar de ser aplicada por razões de interesse público?",
 corpo="""Pode. Entre 1995 e novembro de 2019, em 57,9% das 121 avaliações de interesse público concluídas no Brasil, a medida de defesa comercial foi alterada, extinta, não aplicada ou suspensa. O dado está no Guia Consolidado de Interesse Público em Defesa Comercial, cuja coordenação geral fiz como Subsecretária de Defesa Comercial e Interesse Público (SDCOM), e cujas versões de 2019 e 2020 ajudei a redigir.

O guia reúne o Guia Processual e o Guia Material de avaliação de interesse público, traz um novo questionário e parte de uma pergunta central: a medida prejudica significativamente a dinâmica do mercado nacional, em preço, quantidade, qualidade e variedade?

É um documento histórico. Ele foi substituído, e há normas posteriores, como a Portaria SECEX 282/2023.""",
 pergunta="Que peso a avaliação de interesse público deve ter diante de uma medida de defesa comercial tecnicamente justificada?",
 ref="BRASIL. Ministério da Economia. SECINT. SECEX. Subsecretaria de Defesa Comercial e Interesse Público. Guias processual e material de interesse público em defesa comercial. 2. ed. (versão consolidada). Brasília: SDCOM, 2020.",
 tags="#defesacomercial #interessepublico #antidumping")
L['018'] = dict(aba='organizados', abre='O livro está na aba {aba} do meu site{link}.', envie='quem estuda direito da concorrência',
 gancho="13 artigos, 20 autoras: o que as mulheres do antitruste estão pesquisando?",
 corpo="""O volume V de Mulheres no Antitruste, da rede Women in Antitrust (WIA), reúne artigos inéditos selecionados por blind review. Coordenei o livro com Priscila Brolio Gonçalves, Anna Binotto, Camila Leite Contri, Débora Schwartz, Leticiá Hecktheuer e Tanise Brandão Bussmann.

São quatro partes: concentração econômica; mercados digitais e tecnologias; reparação de danos concorrenciais; e os 10 anos da Lei 12.529/2011. O prefácio é de Ana Frazão, e há uma conversa com a professora Eleanor M. Fox, conduzida por Mário André Machado Cabral. Os artigos com as maiores notas na avaliação cega foram premiados.""",
 pergunta="Quais temas da Lei 12.529/2011 ainda pedem mais pesquisa acadêmica no Brasil?",
 ref="ATHAYDE, Amanda; GONÇALVES, Priscila Brolio; BINOTTO, Anna; CONTRI, Camila Leite; SCHWARTZ, Débora; HECKTHEUER, Leticiá; BUSSMANN, Tanise Brandão (coord.). Mulheres no Antitruste. Volume V. São Paulo: Singular, 2023.",
 tags="#mulheresnoantitruste #direitoconcorrencial #antitruste")
L['019'] = dict(aba='jornais', abre='A íntegra está na aba {aba} do meu site{link}.', envie='quem redige contratos com cláusula de não concorrência',
 gancho="A cláusula de não concorrência segue a mesma régua para quem vende a empresa e para o empregado?",
 corpo="""Não. Nos contratos empresariais, o Cade exige limites de escopo, de geografia e de tempo (em regra, até cinco anos). Nos contratos de trabalho, a doutrina e a jurisprudência admitem a cláusula após o vínculo, desde que haja legítimo interesse, delimitação material, razoabilidade temporal, compensação adequada e delimitação territorial. E o Cade não tem precedentes específicos sobre cláusulas de não concorrência com trabalhadores.

No ConJur, com Manuela Mendes Prata e André Peyneau Cúrcio, comparamos esse cenário com o dos EUA, onde a FTC havia proposto tornar ilegais as cláusulas de non-compete com trabalhadores. O artigo é de fevereiro de 2024: na época, a regra da FTC era uma proposta.""",
 pergunta="O Cade deveria olhar para cláusulas de não concorrência com trabalhadores como olha para as de contratos empresariais?",
 ref="ATHAYDE, Amanda; PRATA, Manuela Mendes; CÚRCIO, André Peyneau. Cláusula de não concorrência: interfaces entre antitruste e Direito do Trabalho no Brasil e EUA. Consultor Jurídico (ConJur), 14 fev. 2024.",
 tags="#naoconcorrencia #direitodotrabalho #cade")
L['020'] = dict(aba='capitulos', abre='Mais sobre o texto na aba {aba} do meu site{link}.', envie='quem negocia acordos com o Cade',
 gancho="Em 2015, para cada acordo de leniência assinado com o Cade, cerca de duas propostas foram rejeitadas ou retiradas.",
 corpo="""O dado está no balanço que publiquei em junho de 2016 com Andressa Lin Fidelis no CPI Antitrust Chronicle, quando eu chefiava a Unidade de Leniência e era chefe de gabinete da Superintendência-Geral do Cade.

De 2003 a abril de 2016, foram 54 acordos de leniência e 17 aditivos. Na primeira fase (2000-2011), 70% envolviam cartéis internacionais ou mistos; na segunda (2012-2016), 84% envolviam cartéis total ou parcialmente domésticos. Em 2015, o Tribunal julgou 22 casos de cartel, contra uma média histórica de quatro por ano. O texto termina com cinco desafios, da leniência plus ao acesso a documentos em ações de reparação.

O artigo é de 2016. Vale conferir o cenário atual.""",
 pergunta="Uma autoridade que rejeita mais propostas de leniência fortalece ou enfraquece o seu programa?",
 ref="MARTINS, Amanda Athayde Linhares; FIDELIS, Andressa Lin. Nearly 16 years of the Leniency Program in Brazil: breakthroughs and challenges in cartel prosecution. CPI Antitrust Chronicle, June 2016 (1).",
 tags="#leniencia #cartel #cade")
L['021'] = dict(aba='jornais', abre='A íntegra está na aba {aba} do meu site{link}.', envie='quem atua no mercado de capitais',
 gancho="A CVM levou seis anos para fechar o seu primeiro acordo de leniência. Por quê?",
 corpo="""O Acordo Administrativo em Processo de Supervisão (AAPS), o "acordo de leniência da CVM", existe desde a Lei 13.506, de novembro de 2017. O primeiro só foi formalizado no fim de setembro de 2023.

No Valor Econômico, com Marcelo Pacheco e Renato Holsback, apontamos duas razões. A primeira: o acordo não vincula o Ministério Público, exige reconhecimento de culpa, e a CVM deve comunicar indícios de crime ao MP. A segunda: o Termo de Compromisso não exige colaboração, confissão nem reconhecimento de ilicitude, e por isso parecia mais vantajoso. Na leniência antitruste, o primeiro acordo também demorou a sair.""",
 pergunta="Como AAPS e Termo de Compromisso podem conviver, cada um com a sua finalidade?",
 ref="PACHECO, Marcelo; HOLSBACK, Renato; ATHAYDE, Amanda. O primeiro acordo de leniência da CVM. Valor Econômico, 2023.",
 tags="#CVM #leniencia #mercadodecapitais")
L['022'] = dict(aba='organizados', abre='O livro está na aba {aba} do meu site{link}.', envie='quem estuda arbitragem',
 gancho="Os cursos de graduação em Direito no Brasil, em regra, ainda não têm uma disciplina específica de arbitragem.",
 corpo="""Foi para suprir essa lacuna que Maria Augusta Rost e eu ministramos, na UnB, no 1º semestre de 2024, a disciplina "Arbitragem: teoria, prática e ambiente regulado", com a monitoria de Aline Rangel e Gabriel Santana Spillari. Os artigos dos alunos viraram o Volume I deste livro, que organizamos juntos.

A coletânea segue os três eixos da disciplina: arbitragem e procedimento; arbitragem temática (TCU, sociedades anônimas, agronegócio, trabalho e concorrência); e arbitragem setorial (óleo e gás, energia elétrica e telecomunicações). No capítulo de abertura, com Cynthia Ruas e Maria Augusta Rost, tratamos da experiência da ANTT com dispute boards.""",
 pergunta="Em que setores regulados a arbitragem ainda encontra mais resistência no Brasil?",
 ref="ATHAYDE, Amanda; ROST, Maria Augusta; RANGEL, Aline; SPILLARI, Gabriel Santana (org.). Arbitragem: Teoria, Prática e Ambiente Regulado. Volume I. Brasília: Universidade de Brasília, Faculdade de Direito, 2024.",
 tags="#arbitragem #disputeboards #UnB")
L['023'] = dict(aba='academicos', abre='Mais sobre o artigo na aba {aba} do meu site{link}.', envie='quem negocia ou revisa acordos de leniência',
 gancho="Revisar um acordo de leniência pode significar anular, rescindir ou repactuar. E a escolha muda as consequências.",
 corpo="""Na Revista da CGU, defendo que "revisão" é termo genérico. Há três espécies: a anulação, quando há violação dos requisitos legais ou dos princípios basilares do acordo; a rescisão, quando há violação das obrigações do acordo; e a repactuação, quando uma circunstância altera a dinâmica do acordo durante a sua vigência.

A rescisão costuma ser pensada só a partir do descumprimento do particular. Nos acordos com CGU/AGU analisados, não foi identificada cláusula de rescisão a pedido do particular por descumprimento das autoridades públicas. No artigo, enquadro a revisão dos acordos na ADPF 1.051/DF, de relatoria do Ministro André Mendonça, como repactuação.

O artigo foi aceito em julho de 2024. O andamento da ADPF pode ter mudado depois.""",
 pergunta="Quando a autoridade pública descumpre um acordo de leniência, que remédio resta ao colaborador?",
 ref="ATHAYDE, Amanda. Anulação, rescisão e repactuação de acordo de leniência: distinções incipientes mas necessárias. Revista da CGU, v. 16, n. 29, jan.-jun. 2024.",
 tags="#acordodeleniencia #anticorrupcao #compliance")


def legenda(e, rede):
    d = L[e]; aba = ABA[d['aba']]
    rodape = f"Café com Tese Jurídica #{e}. Referência: {d['ref']}"
    if rede == 'ig':
        ps = d['corpo'].split('\n\n'); k = -2 if len(ps) >= 3 else -1
        ps[k] += ' Arraste para o lado.'; corpo = '\n\n'.join(ps)
        cta = d['abre'].format(aba=aba, link=' (link na bio)') + f" Salve e envie para {d['envie']}."
        partes = [d['gancho'], corpo, rodape, cta, BIO, d['tags']]
    else:
        cta = d['abre'].format(aba=aba, link=': ' + URL[d['aba']]).rstrip('.') + f"\n\nSalve e envie para {d['envie']}."
        partes = [d['gancho'], d['corpo'], d['pergunta'], rodape, cta, BIO, d['tags']]
    return '\n\n'.join(partes)


if __name__ == '__main__':
    arq = AQUI / 'legendas.json'
    todas = json.load(open(arq))
    antes = {k: v for k, v in todas.items() if k not in L}
    for e in L:
        todas[e] = {'ig': legenda(e, 'ig'), 'li': legenda(e, 'li')}
    for k, v in antes.items():
        assert todas[k] == v
    rx = re.compile('[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]')
    for e in L:
        for r in ('ig', 'li'):
            t = todas[e][r]
            assert not rx.search(t), (e, r)
            assert len(re.findall(r'#[A-Za-zÀ-ú]', t.split('\n\n')[-1])) <= 3
            if r == 'li': assert 'rraste' not in t and 'carrossel' not in t.lower()
    json.dump(todas, open(arq, 'w'), ensure_ascii=False, indent=1)
    print(todas['020']['ig']); print('======'); print(todas['020']['li'])
