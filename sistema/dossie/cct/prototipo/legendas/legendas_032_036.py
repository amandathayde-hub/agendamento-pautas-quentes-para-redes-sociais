"""Legendas do Café com Tese #032 a #036, no mesmo padrão de legendas_027_031.py (reaproveita a função legenda()).
Acrescenta as chaves '032'...'036' em legendas.json SEM alterar as existentes.
A aba 'livros' (Livros publicados) é registrada aqui, em tempo de execução, como no legendas_027_031.py; nenhum outro script foi modificado.
Uso: python3 legendas_032_036.py"""
import json, pathlib, re
import legendas_017_023 as M
AQUI = pathlib.Path(__file__).parent
M.URL.setdefault('livros', 'https://amandaathayde.com.br/livros-publicados/')
M.ABA.setdefault('livros', 'Livros publicados')
L = {}
L['032'] = dict(aba='capitulos', abre='Saiba mais na aba {aba} do meu site{link}.', envie='quem atua com recuperação judicial ou negocia acordos com o poder público',
 gancho="A empresa fez acordo de leniência e depois pediu recuperação judicial. A dívida do acordo entra no plano?",
 corpo="""O tema está no STF, na ADI 7.613 (relator Min. Dias Toffoli), que defende a submissão desses créditos à recuperação judicial. Em agosto de 2026, o julgamento estava pendente.

No capítulo escrito com Thalita Almeida, propomos quatro critérios cumulativos. Temporal: vale a data do fato gerador (art. 49 da Lei 11.101/2005 e Tema 1.051 do STJ), e o acordo celebrado antes do pedido se submete, em princípio, à recuperação. Titularidade: o crédito é fazendário (ente que pune ou órgão lesado) ou não fazendário (empresas ou cidadãos lesados). Natureza: o fazendário é não tributário; o não fazendário é quirografário. Meio de execução: inscrito em dívida ativa e cobrado por execução fiscal, o crédito fazendário fica fora da recuperação e pode ser repactuado por transação.

A zona cinzenta é o crédito fazendário não inscrito. Aí pesam as cláusulas do acordo: garantia fiduciária, cláusula resolutiva expressa e cláusula que proíbe incluir o crédito no quadro de credores.""",
 pergunta="O STF deve tratar a dívida de um acordo de leniência como a de qualquer credor quirografário?",
 ref="ATHAYDE, Amanda; ALMEIDA, Thalita. A submissão (ou não) dos créditos oriundos de acordos sancionadores com o Poder Público aos efeitos da recuperação judicial. In: ARAÚJO, Raul; D'ALESSANDRO, Gustavo; MAZZEI, Rodrigo Reis (coord.). Cortes Superiores: temas de Direito Privado. v. 1. Londrina: Thoth, 2026.",
 tags="#recuperacaojudicial #leniencia #acordos")
L['033'] = dict(aba='livros', abre='O livro está na aba {aba} do meu site{link}.', envie='quem atua com comércio exterior e defesa comercial',
 gancho="Dumping, dano e nexo causal: o caminho até uma medida antidumping.",
 corpo="""No "Curso de Defesa Comercial e Interesse Público no Brasil: Teoria e Prática", proponho um enlace entre teoria e prática. São cinco capítulos: histórico e estrutura decisória, antidumping, antissubsídios, salvaguardas e avaliação de interesse público.

No antidumping, a medida exige três elementos: dumping (valor normal, preço de exportação e margem), dano à indústria doméstica e nexo de causalidade, com a não atribuição de outros fatores. A medida pode ser provisória ou definitiva, com garantias ou compromissos de preço, e pode ser revista depois: final de período, alteração das circunstâncias, novo exportador, anticircunvenção, entre outras.

A avaliação de interesse público pode levar à manutenção, à suspensão, à alteração ou à extinção da medida. A 2ª edição (2024) traz quase 100 páginas a mais, com decisões de 2022 a 2024 e a nova regulamentação de interesse público, em vigor desde 2023.""",
 pergunta="O interesse público deveria pesar mais nas decisões sobre medidas antidumping no Brasil?",
 ref="ATHAYDE, Amanda. Curso de Defesa Comercial e Interesse Público no Brasil: teoria e prática. 2. ed. atual. e ampl. Saraiva Jur, 2024.",
 tags="#defesacomercial #antidumping #comercioexterior")
L['034'] = dict(aba='jornais', abre='A íntegra está na aba {aba} do meu site{link}.', envie='quem atua em disputas concorrenciais',
 gancho="Como indenizar as vítimas de cartel sem enfraquecer a leniência?",
 corpo="""Em 2022, no ConJur, com Leonardo Rocha e Silva e Jackson Ferreira, analisamos o PL 11.275/2018, aprovado pela CCJC da Câmara em 12/7/2022. Nossa leitura: para reforçar as ações de reparação, é preciso dar mais garantia a quem assina leniência ou TCC com o Cade.

Destacamos quatro pontos. Prescrição de cinco anos, contados da publicação da decisão do Cade. Reparação em dobro nos cartéis. Proteção a quem colabora: signatários de leniência e TCC não pagam em dobro nem respondem solidariamente. E mudanças processuais: o repasse do sobrepreço não se presume, a decisão do Cade fundamenta tutela da evidência e quem firma TCC aceitaria a arbitragem.

Em 16/11/2022, as mudanças viraram a Lei 14.470/2022. A arbitragem obrigatória no TCC foi vetada.""",
 pergunta="A proteção aos lenientes equilibrou bem o incentivo às ações de reparação?",
 ref="ROCHA E SILVA, Leonardo; ATHAYDE, Amanda; FERREIRA, Jackson. Reparação de danos concorrenciais e a política pública de acordos com o Cade. Consultor Jurídico (ConJur), 19 jul. 2022.",
 tags="#reparacaodedanos #antitruste #leniencia")
L['035'] = dict(aba='organizados', abre='O livro está na aba {aba} do meu site{link}.', envie='quem acompanha a SAF e o mercado do futebol',
 gancho="Da SAF às bets: o Direito Empresarial entrou em campo.",
 corpo="""Organizei, com Rodrigo Monteiro de Castro e Elisa Boaventura, o livro "Direito Empresarial, Esportes e Futebol" (Amanuense, 2025). Ele nasce da disciplina "Direito, Empresa e Mercado dos Esportes e do Futebol", do Programa de Pós-Graduação em Direito da UnB.

A criação das SAFs, pela Lei 14.193/2021, aproximou o futebol do ambiente empresarial, do mercado de capitais e da governança. Os textos tratam de governança, transparência, financiamento, arbitragem, mercado de capitais, recuperação judicial, concorrência, fusões e apostas, com análise de casos concretos.

O diagnóstico: o processo de transformação é promissor, porém frágil, e exige segurança jurídica, previsibilidade e diálogo entre Estado, clubes, investidores e sociedade.""",
 pergunta="O que falta para a SAF dar segurança jurídica a clubes e investidores?",
 ref="ATHAYDE, Amanda; CASTRO, Rodrigo Monteiro de; BOAVENTURA, Elisa (org.). Direito Empresarial, Esportes e Futebol. Amanuense, 2025.",
 tags="#saf #direitoesportivo #direitoempresarial")
L['036'] = dict(aba='jornais', abre='A íntegra está na aba {aba} do meu site{link}.', envie='quem cuida de canais de denúncia e compliance',
 gancho="O denunciante precisa estar de boa-fé? E deve ganhar uma recompensa?",
 corpo="""No terceiro artigo da série sobre whistleblowing no Migalhas, com Lucas Santos de Sousa, tratamos desses dois pontos polêmicos.

Boa-fé: segundo a OCDE, ela costuma ser presumida e só é afastada se provado que a denúncia é falsa e de má-fé. Uma denúncia que depois se prova equivocada, por si só, não costuma tirar a proteção. A Transparência Internacional defende que a lei nem mencione boa-fé, e a diretiva europeia de 2019 fala em "fundamentos plausíveis".

Recompensas: nos EUA, o False Claims Act paga de 15% a 30% do valor recuperado, e só em 2023 foram US$ 349 milhões. Em 2024, o DoJ lançou um programa piloto, com requisitos minuciosos. Mas dinheiro, sozinho, pode não criar uma cultura de denúncia: campanhas de conscientização e reforço positivo também contam.""",
 pergunta="O Brasil deveria adotar recompensas financeiras para denunciantes?",
 ref="ATHAYDE, Amanda; SOUSA, Lucas Santos de. Whistleblowing: Boa-fé e programas de recompensas. Migalhas, 18 dez. 2024.",
 tags="#whistleblowing #compliance #canaldedenuncia")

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
