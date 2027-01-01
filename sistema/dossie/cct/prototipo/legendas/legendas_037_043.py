"""Legendas do Café com Tese #037 a #043, no mesmo padrão de legendas_032_036.py (reaproveita a função legenda()).
Acrescenta as chaves '037'...'043' em legendas.json SEM alterar as existentes.
A aba 'livros' (Livros publicados) é registrada aqui, em tempo de execução, como nos scripts anteriores; nenhum outro script foi modificado.
Uso: python3 legendas_037_043.py"""
import json, pathlib, re
import legendas_017_023 as M
AQUI = pathlib.Path(__file__).parent
M.URL.setdefault('livros', 'https://amandaathayde.com.br/livros-publicados/')
M.ABA.setdefault('livros', 'Livros publicados')
L = {}
L['037'] = dict(aba='academicos', abre='O link para a íntegra está na aba {aba} do meu site{link}.', envie='quem atua com investigações no Cade',
 gancho="O Cade pode mandar suspender uma conduta antes de terminar a investigação. Mas quando isso se justifica?",
 corpo="""Em artigo na Revista de Defesa da Concorrência (2023), com Cristianne Saccab Zarzur Chaccur e Jackson de Freitas Ferreira, analisamos as medidas preventivas no antitruste.

Os critérios-chave são dois: fumus boni iuris (a probabilidade de a conduta ser anticompetitiva) e periculum in mora (a urgência para evitar um dano irreparável ou de difícil reparação, nos termos do art. 84 da Lei 12.529/2011). São cumulativos, mas a força de um pode compensar a fraqueza do outro.

Os princípios: temporariedade, reversibilidade e adaptabilidade; imediatidade e eficácia; proporcionalidade; e salvaguarda processual.

Nos 8 casos do Cade entre 2020 e 2022 que analisamos, houve indeferimento em 3, deferimento parcial em 3 e deferimento integral em 2, e um deles foi revertido na Justiça. A medida preventiva é um ato de grande poder, que deve ser usado com parcimônia, sem overenforcement e sem underenforcement.""",
 pergunta="Nos mercados digitais, as medidas preventivas deveriam ser mais frequentes?",
 ref="ATHAYDE, Amanda; CHACCUR, Cristianne; FERREIRA, Jackson. Medidas preventivas no antitruste: quando e como aplicar, à luz da experiência recente do Cade. Revista de Defesa da Concorrência, v. 11, n. 1, p. 9-24, 2023.",
 tags="#antitruste #cade #direitoconcorrencial")
L['038'] = dict(aba='jornais', abre='A íntegra está na aba {aba} do meu site{link}.', envie='quem atua com comércio internacional ou concorrência',
 gancho="Por que tantas discussões de comércio internacional estão virando discussões antitruste?",
 corpo="""No artigo "Novo onion spaguetti bowl", no ConJur, descrevo o comércio internacional em camadas.

Na camada multilateral, a OMC teve poucos resultados em novos acordos, e o Órgão de Solução de Controvérsias está paralisado. Nos acordos regionais, há temas de vanguarda (trabalho, meio ambiente, gênero), mas faltam mecanismos de enforcement.

Na camada nacional, o "efeito Bruxelas": leis europeias como a de desmatamento, o CBAM e o FSR acabam valendo para quem quer vender para a UE.

E na camada privada, a autorregulação ESG. Se as empresas de um setor quiserem metas de emissão zero para 2030, por exemplo, surge a dúvida antitruste: até que ponto concorrentes podem se alinhar em torno de objetivos ESG? Autoridades como a holandesa, a grega e a europeia tentam pautar esse debate.""",
 pergunta="Concorrentes deveriam ter um safe harbour para metas ESG conjuntas?",
 ref="ATHAYDE, Amanda. Novo onion spaguetti bowl. Consultor Jurídico (ConJur), 23 out. 2023.",
 tags="#comerciointernacional #antitruste #esg")
L['039'] = dict(aba='livros', abre='Saiba mais sobre o livro na aba {aba} do meu site{link}.', envie='quem atua com varejo ou com direito concorrencial',
 gancho="O fornecedor paga para o produto entrar ou ficar na gôndola. Quando essa cobrança vira problema concorrencial?",
 corpo="""No livro "Antitruste, varejo e infrações à ordem econômica" (Singular, 2017), o item 6.1 trata das taxas e condições de acesso para espaço em gôndola: todo pagamento, direto ou indireto, exigido como requisito para o produto entrar ou permanecer na categoria ou na gôndola.

O debate tem duas escolas. Para a da eficiência, a cobrança sinaliza a confiança no novo produto, transfere riscos e aloca um espaço escasso. Para a do poder de mercado, ela reflete o poder do varejista, favorece os grandes e pode excluir rivais menores.

A proposta do livro é que a cobrança e o pagamento excessivos possam configurar condutas anticompetitivas, em análise pela regra da razão, nos termos do art. 36, § 3º, da Lei 12.529/2011: incisos II, III e IV na ótica do mercado de venda; incisos III, IV, V e X na ótica do mercado de compra; e incisos III e IV para o fornecedor que paga em excesso.""",
 pergunta="Cobrar pelo espaço na gôndola é, em regra, eficiente ou arriscado?",
 ref="ATHAYDE, Amanda. Antitruste, varejo e infrações à ordem econômica. São Paulo: Singular, 2017. p. 246-269.",
 tags="#antitruste #varejo #direitoconcorrencial")
L['040'] = dict(aba='capitulos', abre='Saiba mais na aba {aba} do meu site{link}.', envie='quem atua com franquias e contratos empresariais',
 gancho="A franqueadora obteve descontos maiores comprando para toda a rede. Ela precisa repassá-los aos franqueados?",
 corpo="""Com Laura Schertel Mendes, escrevi um comentário ao texto de Gunther Teubner sobre profit sharing em redes de franquia, no livro "Jurisprudência Sociológica" (Saraiva, 2020).

O caso alemão: uma rede de óticas com 150 filiais próprias e 90 franqueadas obtinha descontos de até 52% dos fornecedores, mas mostrava às franqueadas uma lista "oficial" de 38%. O Tribunal Federal alemão reconheceu o direito ao repasse pela interpretação mais favorável de uma cláusula ambígua.

Para Teubner, o problema não é de interpretação: é a finalidade de rede, que combina interesse individual e coletivo e gera deveres de lealdade ampliados.

No Brasil, esses contratos híbridos aparecem em leis esparsas (franquia, representação comercial, contrato de integração, comissão e agência no Código Civil), e a discussão ainda chega aos tribunais só de forma indireta.""",
 pergunta="O Direito brasileiro precisa de uma dogmática própria para as redes contratuais?",
 ref="MENDES, Laura Schertel; ATHAYDE, Amanda. Comentário: a crise da teoria contratual e sua reinvenção em novas realidades. In: TEUBNER, Gunther; CAMPOS, Ricardo; VICTOR, Sérgio Antônio Ferreira (org.). Jurisprudência Sociológica: perspectivas teóricas e aplicações dogmáticas. São Paulo: Saraiva, 2020. p. 480.",
 tags="#direitoempresarial #franquia #contratos")
L['041'] = dict(aba='organizados', abre='O livro é gratuito e está na aba {aba} do meu site{link}.', envie='quem estuda ou atua com direito concorrencial',
 gancho="Um livro eletrônico, gratuito, com 21 artigos sobre concorrência. Foi assim que começou a série Mulheres no Antitruste.",
 corpo="""O primeiro volume de "Mulheres no Antitruste" (Singular, 2018) foi publicado em parceria com o Ibrac e é resultado do esforço coletivo de mulheres atuantes no Direito da Concorrência, como organizadoras, comissão científica ou autoras.

A organização é de Agnes Macedo de Jesus, Amanda Athayde, Isabela Maiolino, Juliana Oliveira Domingues, Leonor Cordovil e Mylena Augusto de Matos, e o prefácio é de Isabel Vaz.

O livro tem três partes: concentração econômica (contratos associativos, mercados digitais, efeitos conglomerados, remédios), infrações à ordem econômica (algoritmos, crimes ligados a cartel, tabelas de preços, leniência, cooperação internacional) e política concorrencial (acordos no Cade, compliance, inovação, acesso a documentos de leniência).""",
 pergunta="Qual desses temas de 2018 continua mais atual hoje?",
 ref="MACEDO DE JESUS, Agnes; ATHAYDE, Amanda; MAIOLINO, Isabela; DOMINGUES, Juliana Oliveira; CORDOVIL, Leonor; MATOS, Mylena Augusto de (org.). Mulheres no Antitruste. v. 1. São Paulo: Singular, 2018.",
 tags="#mulheresnoantitruste #direitoconcorrencial #antitruste")
L['042'] = dict(aba='outras', abre='Mais sobre o guia na aba {aba} do meu site{link}.', envie='quem exporta ou assessora exportadores',
 gancho="Sua empresa exporta e foi investigada por dumping em outro país. O que fazer?",
 corpo="""O Guia de Apoio ao Exportador Brasileiro Investigado em Processos de Defesa Comercial no Exterior (SDCOM, 2ª edição, versão consolidada, novembro de 2020) responde a essa pergunta. Coordenei o guia quando era subsecretária da SDCOM.

Três atores do governo apoiam o exportador: a SDCOM, o Itamaraty (DDF) e as embaixadas. Mas o apoio é técnico: responder questionários, fornecer dados, habilitar-se e aceitar verificações cabe à empresa.

Cooperar é decisão da empresa. A vantagem é uma margem individual, que tende a ser mais baixa. Os custos são tempo, consultores, tradução oficial e, às vezes, um representante local. Cooperação parcial pode ser tratada como não cooperação, e quem não coopera fica sujeito à melhor informação disponível.

Outra saída, em antidumping e subsídios, é o compromisso de preços.""",
 pergunta="Sua empresa estaria preparada para responder a um questionário antidumping estrangeiro?",
 ref="BRASIL. Ministério da Economia. SDCOM. Guia de apoio ao exportador brasileiro investigado em processos de defesa comercial no exterior. 2. ed. (versão consolidada). Brasília, nov. 2020.",
 tags="#defesacomercial #comerciointernacional #exportacao")
L['043'] = dict(aba='jornais', abre='A íntegra está na aba {aba} do meu site{link}.', envie='quem atua no setor de apostas ou com direito administrativo sancionador',
 gancho="Termo de compromisso na lei das bets: quem negocia e quais são as etapas?",
 corpo="""No terceiro artigo da série no Migalhas, com André Santa Ritta e Lucas Santos de Sousa, tratamos das autoridades e das fases da negociação.

Três autoridades no Ministério da Fazenda: a Subsecretaria de Monitoramento e Fiscalização instaura e instrui; a Subsecretaria de Ação Sancionadora julga em primeira instância e conduz as tratativas; e a SPA/MF decide e assina.

As fases: proposta (antes da decisão de primeira instância), análise inicial em 60 dias, negociação em 60 dias, decisão intermediária, decisão final da SPA/MF, assinatura (o processo fica suspenso), publicação em até 5 dias úteis e declaração de cumprimento. Se a proposta for rejeitada, não cabe nova proposta sobre o mesmo fato.

O termo é título executivo extrajudicial, não gera benefício criminal e pode ser assinado sem confissão.""",
 pergunta="O termo de compromisso vai se tornar a regra nos processos sancionadores das bets?",
 ref="ATHAYDE, Amanda; SANTA RITTA, André; SOUSA, Lucas Santos de. Termo de compromisso na lei das bets: autoridades envolvidas e fases da negociação. Migalhas, 30 abr. 2025.",
 tags="#bets #compliance #direitoadministrativo")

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
