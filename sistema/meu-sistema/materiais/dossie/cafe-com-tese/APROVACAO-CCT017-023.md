# Aprovação: Café com Tese #017 a #023

Nada foi publicado, agendado nem enviado. Após a sua aprovação: IG (carrossel) + LinkedIn (banner único) às 08h, nas datas abaixo.

**O que mudou em relação às edições anteriores (regras de 07/12):**
- Sem emojis em cards, banners e legendas. Para não mexer no gerador global, criei `gerar_cct_sem_emoji.py`, que usa o `gerar_cct.py` e retira o ☕🥛 do rodapé, da capa e do card final, e os 📖 📲 🔖 da lista do CTA. O `gerar_cct.py` ficou intacto.
- Legendas: a 1ª linha é o gancho; "Café com Tese Jurídica #0xx" foi para a linha da referência (sem emoji). No máximo 3 hashtags. CTA "Salve e envie para...".
- LinkedIn: banner único, sem "arraste", com uma pergunta técnica aberta depois do texto.
- Banners gerados numa execução única de `gerar_banner_li.py --cor-inicial=marinho`. No #018, a foto cobria o título do livro na capa; movi a foto para o canto inferior só no HTML desse banner e regerei o PNG (o gerador não foi alterado).
- As legendas novas estão em `legendas/legendas.json` (chaves 017 a 023), geradas por `legendas/legendas_017_023.py`. As chaves 002 a 016 não foram alteradas.

| Edição | Data | Obra | Capa | Banner LI | Cards |
|---|---|---|---|---|---|
| #017 | seg 04/01/2027 | Guias Processual e Material de Interesse Público em Defesa Comercial (versão consolidada) | roxo | marinho | 8 |
| #018 | ter 05/01/2027 | Mulheres no Antitruste – Volume V | branco | ameixa | 8 |
| #019 | qua 06/01/2027 | Cláusula de não concorrência: interfaces entre antitruste e Direito do Trabalho no Brasil e EUA | rosa | grafite | 8 |
| #020 | qui 07/01/2027 | Nearly 16 years of the Leniency Program in Brazil: breakthroughs and challenges in cartel prosecution | roxo | petróleo | 8 |
| #021 | sex 08/01/2027 | O primeiro acordo de leniência da CVM | branco | terracota | 7 |
| #022 | seg 11/01/2027 | Arbitragem: Teoria, Prática e Ambiente Regulado – Volume I | rosa | verde | 7 |
| #023 | ter 12/01/2027 | Anulação, rescisão e repactuação de acordo de leniência: distinções incipientes mas necessárias | roxo | marinho | 8 |

---

## #017 · seg 04/01/2027 · Guias Processual e Material de Interesse Público em Defesa Comercial (versão consolidada)

Capa: fundo roxo. Banner LinkedIn: marinho. 8 cards.
Folha de contato: `dossie/cct/prototipo/sheet_CCT017.png` (também `aprovacao/CCT017_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT017_LI_marinho.png`.

**Cards**

1. Capa: "Uma medida antidumping pode deixar de ser aplicada por interesse público?"
2. Texto · De onde falo: Coordenei e redigi este guia
3. Tese · A pergunta central: O que a avaliação quer responder
4. Texto · Como chegamos aqui: De interesse nacional a interesse público
5. Texto · Os dados do guia: 135 avaliações, de 1995 a nov. 2019
6. Tese · O resultado: Em mais da metade dos casos, a medida mudou
7. Texto · Para ler hoje: Um documento histórico
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: PDF oficial do MDIC (guia-ip-antigo, 168 p.), conferido por mim no texto extraído.
- Card 3: "a imposição da medida de defesa comercial impacta a oferta do produto sob análise no mercado interno, de modo a prejudicar significativamente a dinâmica do mercado nacional?" (p. 10, literal).
- Card 6: "em 57,9% houve a alteração, extinção, não aplicação ou suspensão da medida de defesa comercial por razões de interesse público" (p. 74, literal). 42,1% / 51 x 70 decisões: p. 74 e 76.
- Card 7: "não são vinculativos e não possuem caráter de norma" (p. 11, literal).
- Card 2 (papel da Amanda): ficha técnica, p. 2-3 (Coordenação Geral: Amanda Athayde Linhares Martins Rivera, Subsecretária de Defesa Comercial e Interesse Público – SDCOM; redação das versões preliminar e consolidada). Datas: p. 8.
- Card 4 (linha do tempo): p. 7-8. Card 5 (números): p. 71-77 (135 processos; 121 concluídos; 33 até 2011; 99 de 2012 a nov./2019; 90,4% antidumping definitivo; China 36 casos, 26,7%).

**Para você confirmar**

- Formulação do papel: "fiz a coordenação geral e integrei a redação, como Subsecretária da SDCOM" (e não "quando estava no DECOM", como dizia o foco da agenda). Confirme se é assim que quer se apresentar.
- Portaria SECEX 282/2023 citada como norma posterior (card 7 e legenda), por orientação recebida e pelo levantamento da fonte. Não conferi o texto da portaria: confirme se é a referência correta e se quer citar outra.
- Capa: extraída da 1ª página do PDF oficial (capas/guia_ip_2020.png), traz o logo do governo federal da época. Confirme se pode usar.
- Aba do site: "Outras publicações" (https://amandaathayde.com.br/outras-publicacoes/), conforme a agenda. Não verifiquei se o guia está nessa página.

**Legenda Instagram**

```
Uma medida antidumping pode deixar de ser aplicada por razões de interesse público?

Pode. Entre 1995 e novembro de 2019, em 57,9% das 121 avaliações de interesse público concluídas no Brasil, a medida de defesa comercial foi alterada, extinta, não aplicada ou suspensa. O dado está no Guia Consolidado de Interesse Público em Defesa Comercial, cuja coordenação geral fiz como Subsecretária de Defesa Comercial e Interesse Público (SDCOM), e cujas versões de 2019 e 2020 ajudei a redigir.

O guia reúne o Guia Processual e o Guia Material de avaliação de interesse público, traz um novo questionário e parte de uma pergunta central: a medida prejudica significativamente a dinâmica do mercado nacional, em preço, quantidade, qualidade e variedade? Arraste para o lado.

É um documento histórico. Ele foi substituído, e há normas posteriores, como a Portaria SECEX 282/2023.

Café com Tese Jurídica #017. Referência: BRASIL. Ministério da Economia. SECINT. SECEX. Subsecretaria de Defesa Comercial e Interesse Público. Guias processual e material de interesse público em defesa comercial. 2. ed. (versão consolidada). Brasília: SDCOM, 2020.

Mais sobre o guia na aba Outras publicações do meu site (link na bio). Salve e envie para quem atua com defesa comercial.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#defesacomercial #interessepublico #antidumping
```

**Legenda LinkedIn**

```
Uma medida antidumping pode deixar de ser aplicada por razões de interesse público?

Pode. Entre 1995 e novembro de 2019, em 57,9% das 121 avaliações de interesse público concluídas no Brasil, a medida de defesa comercial foi alterada, extinta, não aplicada ou suspensa. O dado está no Guia Consolidado de Interesse Público em Defesa Comercial, cuja coordenação geral fiz como Subsecretária de Defesa Comercial e Interesse Público (SDCOM), e cujas versões de 2019 e 2020 ajudei a redigir.

O guia reúne o Guia Processual e o Guia Material de avaliação de interesse público, traz um novo questionário e parte de uma pergunta central: a medida prejudica significativamente a dinâmica do mercado nacional, em preço, quantidade, qualidade e variedade?

É um documento histórico. Ele foi substituído, e há normas posteriores, como a Portaria SECEX 282/2023.

Que peso a avaliação de interesse público deve ter diante de uma medida de defesa comercial tecnicamente justificada?

Café com Tese Jurídica #017. Referência: BRASIL. Ministério da Economia. SECINT. SECEX. Subsecretaria de Defesa Comercial e Interesse Público. Guias processual e material de interesse público em defesa comercial. 2. ed. (versão consolidada). Brasília: SDCOM, 2020.

Mais sobre o guia na aba Outras publicações do meu site: https://amandaathayde.com.br/outras-publicacoes/

Salve e envie para quem atua com defesa comercial.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#defesacomercial #interessepublico #antidumping
```

---

## #018 · ter 05/01/2027 · Mulheres no Antitruste – Volume V

Capa: fundo branco. Banner LinkedIn: ameixa. 8 cards.
Folha de contato: `dossie/cct/prototipo/sheet_CCT018.png` (também `aprovacao/CCT018_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT018_LI_ameixa.png`.

**Cards**

1. Capa: "13 artigos, 20 autoras: o que as mulheres do antitruste estão pesquisando?"
2. Tese · O livro: O quinto volume da série da WIA
3. Texto · Partes 1 e 2: Concentração e tecnologia
4. Texto · Partes 3 e 4: Reparação de danos e os 10 anos da Lei 12.529
5. Tese · Prefácio e entrevista: Ana Frazão e Eleanor Fox
6. Texto · Premiação: As maiores notas na avaliação cega
7. Tese · Um objetivo declarado: Mais mulheres citadas
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: PDF do livro (Drive), extração conferida por mim.
- Card 2: "encontramos 13 artigos minuciosamente redigidos, objeto da pesquisa de 20 autoras que tiveram seus trabalhos analisados e aprovados para publicação em processo de blind review" (Apresentação, p. 26, literal).
- Card 5: "Nada representa melhor esses esforços do que as publicações organizadas pelo WIA, projeto que já se encontra em seu quinto volume" (Prefácio de Ana Frazão, p. 23, literal).
- Card 7: "Que tantas mulheres possam ser citadas a partir da presente publicação, reduzindo também esse viés inconsciente tantas vezes presente na citação dos trabalhos acadêmicos" (Apresentação, p. 27, literal).
- Cards 3-4 (partes e capítulos): Sumário. Card 6 (premiação): p. 20. Eleanor Fox (NYU): "Sobre as colaboradoras".

**Para você confirmar**

- As páginas vêm da numeração impressa que aparece no texto extraído; não comparei com o PDF diagramado página a página.
- Títulos dos capítulos foram resumidos nos cards 3 e 4 (não são títulos literais).
- Card 2 e legenda: "Coordenei o volume com..." (as 7 coordenadoras da ficha). Confirme a formulação (a agenda dizia "organizei").

**Legenda Instagram**

```
13 artigos, 20 autoras: o que as mulheres do antitruste estão pesquisando?

O volume V de Mulheres no Antitruste, da rede Women in Antitrust (WIA), reúne artigos inéditos selecionados por blind review. Coordenei o livro com Priscila Brolio Gonçalves, Anna Binotto, Camila Leite Contri, Débora Schwartz, Leticiá Hecktheuer e Tanise Brandão Bussmann.

São quatro partes: concentração econômica; mercados digitais e tecnologias; reparação de danos concorrenciais; e os 10 anos da Lei 12.529/2011. O prefácio é de Ana Frazão, e há uma conversa com a professora Eleanor M. Fox, conduzida por Mário André Machado Cabral. Os artigos com as maiores notas na avaliação cega foram premiados. Arraste para o lado.

Café com Tese Jurídica #018. Referência: ATHAYDE, Amanda; GONÇALVES, Priscila Brolio; BINOTTO, Anna; CONTRI, Camila Leite; SCHWARTZ, Débora; HECKTHEUER, Leticiá; BUSSMANN, Tanise Brandão (coord.). Mulheres no Antitruste. Volume V. São Paulo: Singular, 2023.

O livro está na aba Livros organizados do meu site (link na bio). Salve e envie para quem estuda direito da concorrência.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#mulheresnoantitruste #direitoconcorrencial #antitruste
```

**Legenda LinkedIn**

```
13 artigos, 20 autoras: o que as mulheres do antitruste estão pesquisando?

O volume V de Mulheres no Antitruste, da rede Women in Antitrust (WIA), reúne artigos inéditos selecionados por blind review. Coordenei o livro com Priscila Brolio Gonçalves, Anna Binotto, Camila Leite Contri, Débora Schwartz, Leticiá Hecktheuer e Tanise Brandão Bussmann.

São quatro partes: concentração econômica; mercados digitais e tecnologias; reparação de danos concorrenciais; e os 10 anos da Lei 12.529/2011. O prefácio é de Ana Frazão, e há uma conversa com a professora Eleanor M. Fox, conduzida por Mário André Machado Cabral. Os artigos com as maiores notas na avaliação cega foram premiados.

Quais temas da Lei 12.529/2011 ainda pedem mais pesquisa acadêmica no Brasil?

Café com Tese Jurídica #018. Referência: ATHAYDE, Amanda; GONÇALVES, Priscila Brolio; BINOTTO, Anna; CONTRI, Camila Leite; SCHWARTZ, Débora; HECKTHEUER, Leticiá; BUSSMANN, Tanise Brandão (coord.). Mulheres no Antitruste. Volume V. São Paulo: Singular, 2023.

O livro está na aba Livros organizados do meu site: https://amandaathayde.com.br/livros-organizados/

Salve e envie para quem estuda direito da concorrência.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#mulheresnoantitruste #direitoconcorrencial #antitruste
```

---

## #019 · qua 06/01/2027 · Cláusula de não concorrência: interfaces entre antitruste e Direito do Trabalho no Brasil e EUA

Capa: fundo rosa. Banner LinkedIn: grafite. 8 cards.
Folha de contato: `dossie/cct/prototipo/sheet_CCT019.png` (também `aprovacao/CCT019_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT019_LI_grafite.png`.

**Cards**

1. Capa: "Não concorrência: a mesma régua para quem vende a empresa e para o empregado?"
2. Texto · O conceito: Uma cláusula, dois contextos
3. Texto · Contratos empresariais: Os três limites do Cade
4. Texto · Contratos de trabalho: Depois do vínculo, com requisitos
5. Tese · E o Cade?: Sem precedente específico
6. Texto · Nos EUA: A proposta da FTC
7. Tese · Conclusão: Cautela com o transplante
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: página pública do ConJur (14/02/2024), baixada e conferida por mim nesta etapa (sem paginação; localização por seção).
- Card 5: "o Cade não possui precedentes específicos no que se refere aos efeitos das cláusulas de não concorrência envolvendo contratos com trabalhadores" (seção "Migração vedada", literal).
- Card 7: "Proibir uma cláusula contratual que possui racionalidade econômica, objetivo legítimo e razoabilidade pode impactar negativamente o desenvolvimento dos negócios no Brasil e representar um transplante açodado de discussões estrangeiras, cujos efeitos ainda são ambíguos" (Conclusão, literal).
- Card 3 (três limites, art. 1.147 CC, exceções de 10 e 2 anos): seção "Proteção de investimento". Card 4 (requisitos trabalhistas): "Migração vedada". Card 6 (30 milhões, 20%, 26.813 comentários até 20/4/2023, US$ 300 bi para empregados, US$ 148 bi em saúde para consumidores): "Contexto norte-americano".

**Para você confirmar**

- FTC: card 6 e legenda dizem que, na época do artigo (fev. 2024), a regra era uma proposta. Não mencionei o desfecho posterior.
- Nomes das partes dos casos do Cade e do TJ-SP (notas de rodapé) ficaram de fora; uso só a descrição setorial.

**Legenda Instagram**

```
A cláusula de não concorrência segue a mesma régua para quem vende a empresa e para o empregado?

Não. Nos contratos empresariais, o Cade exige limites de escopo, de geografia e de tempo (em regra, até cinco anos). Nos contratos de trabalho, a doutrina e a jurisprudência admitem a cláusula após o vínculo, desde que haja legítimo interesse, delimitação material, razoabilidade temporal, compensação adequada e delimitação territorial. E o Cade não tem precedentes específicos sobre cláusulas de não concorrência com trabalhadores.

No ConJur, com Manuela Mendes Prata e André Peyneau Cúrcio, comparamos esse cenário com o dos EUA, onde a FTC havia proposto tornar ilegais as cláusulas de non-compete com trabalhadores. O artigo é de fevereiro de 2024: na época, a regra da FTC era uma proposta. Arraste para o lado.

Café com Tese Jurídica #019. Referência: ATHAYDE, Amanda; PRATA, Manuela Mendes; CÚRCIO, André Peyneau. Cláusula de não concorrência: interfaces entre antitruste e Direito do Trabalho no Brasil e EUA. Consultor Jurídico (ConJur), 14 fev. 2024.

A íntegra está na aba Artigos de jornais do meu site (link na bio). Salve e envie para quem redige contratos com cláusula de não concorrência.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#naoconcorrencia #direitodotrabalho #cade
```

**Legenda LinkedIn**

```
A cláusula de não concorrência segue a mesma régua para quem vende a empresa e para o empregado?

Não. Nos contratos empresariais, o Cade exige limites de escopo, de geografia e de tempo (em regra, até cinco anos). Nos contratos de trabalho, a doutrina e a jurisprudência admitem a cláusula após o vínculo, desde que haja legítimo interesse, delimitação material, razoabilidade temporal, compensação adequada e delimitação territorial. E o Cade não tem precedentes específicos sobre cláusulas de não concorrência com trabalhadores.

No ConJur, com Manuela Mendes Prata e André Peyneau Cúrcio, comparamos esse cenário com o dos EUA, onde a FTC havia proposto tornar ilegais as cláusulas de non-compete com trabalhadores. O artigo é de fevereiro de 2024: na época, a regra da FTC era uma proposta.

O Cade deveria olhar para cláusulas de não concorrência com trabalhadores como olha para as de contratos empresariais?

Café com Tese Jurídica #019. Referência: ATHAYDE, Amanda; PRATA, Manuela Mendes; CÚRCIO, André Peyneau. Cláusula de não concorrência: interfaces entre antitruste e Direito do Trabalho no Brasil e EUA. Consultor Jurídico (ConJur), 14 fev. 2024.

A íntegra está na aba Artigos de jornais do meu site: https://amandaathayde.com.br/artigos-de-jornais/

Salve e envie para quem redige contratos com cláusula de não concorrência.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#naoconcorrencia #direitodotrabalho #cade
```

---

## #020 · qui 07/01/2027 · Nearly 16 years of the Leniency Program in Brazil: breakthroughs and challenges in cartel prosecution

Capa: fundo roxo. Banner LinkedIn: petróleo. 8 cards.
Folha de contato: `dossie/cct/prototipo/sheet_CCT020.png` (também `aprovacao/CCT020_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT020_LI_petroleo.png`.

**Cards**

1. Capa: "Quase 16 anos de leniência no Brasil: o que funcionou e o que faltava?"
2. Texto · De onde falo: Um balanço feito de dentro
3. Texto · Linha do tempo: Do primeiro acordo ao balanço
4. Texto · Duas fases: De cartéis internacionais a domésticos
5. Texto · 2015 em números: O ano da virada
6. Tese · Qualidade, não quantidade: Leniências fortes
7. Texto · Os desafios de 2016: Cinco frentes em aberto
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: PDF do CPI Antitrust Chronicle (Drive), conferido na etapa de levantamento (FONTE.md). O PDF não estava na pasta local, por isso NÃO reconferi a citação nesta etapa.
- Card 6: "So much so that for each Leniency Agreement signed with Cade in 2015, there were around two leniency applications rejected and/or withdrawn" (p. 6, literal em inglês, com tradução livre em nota).
- Card 2: credencial da nota 1, p. 1 ("Head of the Leniency Unit ... serving as the Chief of Staff in the General Superintendence ... (SG/Cade)").
- Card 3: p. 1-2 (2000, 2003, 54 acordos e 17 aditivos até abr./2016; 28 de 70 processos de 2011-2015). Card 4: p. 4-5. Card 5: p. 5-6 (22 casos, R$ 4,3 bi, mais de R$ 500 milhões, 10x 2012, 90% com TCC). Card 7: p. 7-9.

**Para você confirmar**

- Tipo corrigido: é artigo do CPI Antitrust Chronicle (jun. 2016), com Andressa Lin Fidelis, e não capítulo de livro. Selo do card: "Artigo internacional".
- Credencial usada: "eu chefiava a Unidade de Leniência e era chefe de gabinete da Superintendência-Geral do Cade" (tradução da nota 1). Em outras bios aparece "Coordenadora do Programa de Leniência". Confirme a formulação.
- A agenda aponta a aba "Capítulos de livros" do site. Como é artigo, confirme se o texto está mesmo nessa aba ou se deve ser outra (ex.: Artigos acadêmicos).
- Nome do caso em que a leniência plus foi concedida pela 1ª vez em 2015 ficou de fora (nomearia empresa).
- Na referência, a autora aparece como MARTINS, Amanda Athayde Linhares (nome da época, como no #011).

**Legenda Instagram**

```
Em 2015, para cada acordo de leniência assinado com o Cade, cerca de duas propostas foram rejeitadas ou retiradas.

O dado está no balanço que publiquei em junho de 2016 com Andressa Lin Fidelis no CPI Antitrust Chronicle, quando eu chefiava a Unidade de Leniência e era chefe de gabinete da Superintendência-Geral do Cade.

De 2003 a abril de 2016, foram 54 acordos de leniência e 17 aditivos. Na primeira fase (2000-2011), 70% envolviam cartéis internacionais ou mistos; na segunda (2012-2016), 84% envolviam cartéis total ou parcialmente domésticos. Em 2015, o Tribunal julgou 22 casos de cartel, contra uma média histórica de quatro por ano. O texto termina com cinco desafios, da leniência plus ao acesso a documentos em ações de reparação. Arraste para o lado.

O artigo é de 2016. Vale conferir o cenário atual.

Café com Tese Jurídica #020. Referência: MARTINS, Amanda Athayde Linhares; FIDELIS, Andressa Lin. Nearly 16 years of the Leniency Program in Brazil: breakthroughs and challenges in cartel prosecution. CPI Antitrust Chronicle, June 2016 (1).

Mais sobre o texto na aba Capítulos de livros do meu site (link na bio). Salve e envie para quem negocia acordos com o Cade.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#leniencia #cartel #cade
```

**Legenda LinkedIn**

```
Em 2015, para cada acordo de leniência assinado com o Cade, cerca de duas propostas foram rejeitadas ou retiradas.

O dado está no balanço que publiquei em junho de 2016 com Andressa Lin Fidelis no CPI Antitrust Chronicle, quando eu chefiava a Unidade de Leniência e era chefe de gabinete da Superintendência-Geral do Cade.

De 2003 a abril de 2016, foram 54 acordos de leniência e 17 aditivos. Na primeira fase (2000-2011), 70% envolviam cartéis internacionais ou mistos; na segunda (2012-2016), 84% envolviam cartéis total ou parcialmente domésticos. Em 2015, o Tribunal julgou 22 casos de cartel, contra uma média histórica de quatro por ano. O texto termina com cinco desafios, da leniência plus ao acesso a documentos em ações de reparação.

O artigo é de 2016. Vale conferir o cenário atual.

Uma autoridade que rejeita mais propostas de leniência fortalece ou enfraquece o seu programa?

Café com Tese Jurídica #020. Referência: MARTINS, Amanda Athayde Linhares; FIDELIS, Andressa Lin. Nearly 16 years of the Leniency Program in Brazil: breakthroughs and challenges in cartel prosecution. CPI Antitrust Chronicle, June 2016 (1).

Mais sobre o texto na aba Capítulos de livros do meu site: https://amandaathayde.com.br/capitulos-de-livros/

Salve e envie para quem negocia acordos com o Cade.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#leniencia #cartel #cade
```

---

## #021 · sex 08/01/2027 · O primeiro acordo de leniência da CVM

Capa: fundo branco. Banner LinkedIn: terracota. 7 cards.
Folha de contato: `dossie/cct/prototipo/sheet_CCT021.png` (também `aprovacao/CCT021_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT021_LI_terracota.png`.

**Cards**

1. Capa: "A CVM levou seis anos para fechar o seu primeiro acordo de leniência. Por quê?"
2. Texto · O fato: Seis anos depois da lei
3. Texto · Como funciona: O AAPS em quatro pontos
4. Tese · A pergunta: Por que demorou?
5. Tese · Maturação: Um processo orgânico
6. Tese · O que pode mudar: AAPS e Termo de Compromisso
7. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: impressão da página do Valor (Drive, 2 p.), conferida na etapa de levantamento (FONTE.md). O PDF não estava na pasta local e o site do Valor bloqueia acesso automatizado, por isso NÃO reconferi as citações nesta etapa.
- Card 4: "Por que, então, a CVM levou seis anos para celebrar o primeiro acordo desse tipo?" (p. 1/2, literal).
- Card 5: "Por tais razões, acreditamos que esse primeiro acordo de leniência da CVM pode ser resultado de um processo orgânico de maturação do conceito do AAPS" (p. 2/2, literal).
- Card 6: "Com isso, podemos ter uma mudança efetiva de paradigma, definindo-se parâmetros mais claros - e incentivos - à adoção de AAPS, com sua finalidade própria, que pode coexistir com os Termos de Compromisso" (p. 2/2, literal, trecho inicial da frase).

**Para você confirmar**

- DATA INCERTA: a publicação no Valor ficou entre 19/10 e 28/11/2023. Referência como "Valor Econômico, 2023". Se souber o dia, eu ajusto.
- Nome do primeiro autor: "Marcelo Pacheco" (como no jornal); no rascunho aparece "João Marcelo Pacheco". Confirme.
- A companhia investigada no caso NÃO é citada em nenhum lugar.
- Sem logo do Valor no recorte (não havia arquivo de logo na pasta; não baixei).

**Legenda Instagram**

```
A CVM levou seis anos para fechar o seu primeiro acordo de leniência. Por quê?

O Acordo Administrativo em Processo de Supervisão (AAPS), o "acordo de leniência da CVM", existe desde a Lei 13.506, de novembro de 2017. O primeiro só foi formalizado no fim de setembro de 2023.

No Valor Econômico, com Marcelo Pacheco e Renato Holsback, apontamos duas razões. A primeira: o acordo não vincula o Ministério Público, exige reconhecimento de culpa, e a CVM deve comunicar indícios de crime ao MP. A segunda: o Termo de Compromisso não exige colaboração, confissão nem reconhecimento de ilicitude, e por isso parecia mais vantajoso. Na leniência antitruste, o primeiro acordo também demorou a sair. Arraste para o lado.

Café com Tese Jurídica #021. Referência: PACHECO, Marcelo; HOLSBACK, Renato; ATHAYDE, Amanda. O primeiro acordo de leniência da CVM. Valor Econômico, 2023.

A íntegra está na aba Artigos de jornais do meu site (link na bio). Salve e envie para quem atua no mercado de capitais.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#CVM #leniencia #mercadodecapitais
```

**Legenda LinkedIn**

```
A CVM levou seis anos para fechar o seu primeiro acordo de leniência. Por quê?

O Acordo Administrativo em Processo de Supervisão (AAPS), o "acordo de leniência da CVM", existe desde a Lei 13.506, de novembro de 2017. O primeiro só foi formalizado no fim de setembro de 2023.

No Valor Econômico, com Marcelo Pacheco e Renato Holsback, apontamos duas razões. A primeira: o acordo não vincula o Ministério Público, exige reconhecimento de culpa, e a CVM deve comunicar indícios de crime ao MP. A segunda: o Termo de Compromisso não exige colaboração, confissão nem reconhecimento de ilicitude, e por isso parecia mais vantajoso. Na leniência antitruste, o primeiro acordo também demorou a sair.

Como AAPS e Termo de Compromisso podem conviver, cada um com a sua finalidade?

Café com Tese Jurídica #021. Referência: PACHECO, Marcelo; HOLSBACK, Renato; ATHAYDE, Amanda. O primeiro acordo de leniência da CVM. Valor Econômico, 2023.

A íntegra está na aba Artigos de jornais do meu site: https://amandaathayde.com.br/artigos-de-jornais/

Salve e envie para quem atua no mercado de capitais.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#CVM #leniencia #mercadodecapitais
```

---

## #022 · seg 11/01/2027 · Arbitragem: Teoria, Prática e Ambiente Regulado – Volume I

Capa: fundo rosa. Banner LinkedIn: verde. 7 cards.
Folha de contato: `dossie/cct/prototipo/sheet_CCT022.png` (também `aprovacao/CCT022_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT022_LI_verde.png`.

**Cards**

1. Capa: "Por que a graduação em Direito quase não ensina arbitragem?"
2. Tese · A lacuna: Do curso ao livro
3. Texto · A estrutura: Três eixos
4. Texto · Em sala: Convidados e seminários abertos
5. Tese · O capítulo de abertura: Dispute boards na ANTT
6. Texto · Alguns capítulos: Da teoria aos setores regulados
7. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: PDF do livro (Drive), extração conferida por mim.
- Card 2: "Em descompasso com sua crescente importância, os cursos de graduação em Direito no Brasil tipicamente ainda não contam com uma disciplina específica para tratar desse assunto" (Apresentação, p. 13, literal).
- Card 5: "Os DBs podem ser entendidos como comitês de acompanhamento da execução de contratos, em regra, complexos, de alto vulto e de longa duração" (capítulo de abertura, p. 19, literal).
- Card 3: Apresentação p. 13 e Sumário. Card 4 (convidados e seminários abertos): Apresentação, p. 14-16. Card 6: títulos do Sumário (o último foi encurtado para "Arbitragem e Anatel").

**Para você confirmar**

- Sem capa no material (PDF sem ficha/ISBN/editora): usei o recorte de texto. Se houver arte de capa, eu troco.
- Referência sem editora/ISBN: "Brasília: Universidade de Brasília, Faculdade de Direito, 2024". Confirme.
- Casos discutidos em aula com nomes de empresas e o capítulo cujo título nomeia uma empresa ficaram de fora.

**Legenda Instagram**

```
Os cursos de graduação em Direito no Brasil, em regra, ainda não têm uma disciplina específica de arbitragem.

Foi para suprir essa lacuna que Maria Augusta Rost e eu ministramos, na UnB, no 1º semestre de 2024, a disciplina "Arbitragem: teoria, prática e ambiente regulado", com a monitoria de Aline Rangel e Gabriel Santana Spillari. Os artigos dos alunos viraram o Volume I deste livro, que organizamos juntos.

A coletânea segue os três eixos da disciplina: arbitragem e procedimento; arbitragem temática (TCU, sociedades anônimas, agronegócio, trabalho e concorrência); e arbitragem setorial (óleo e gás, energia elétrica e telecomunicações). No capítulo de abertura, com Cynthia Ruas e Maria Augusta Rost, tratamos da experiência da ANTT com dispute boards. Arraste para o lado.

Café com Tese Jurídica #022. Referência: ATHAYDE, Amanda; ROST, Maria Augusta; RANGEL, Aline; SPILLARI, Gabriel Santana (org.). Arbitragem: Teoria, Prática e Ambiente Regulado. Volume I. Brasília: Universidade de Brasília, Faculdade de Direito, 2024.

O livro está na aba Livros organizados do meu site (link na bio). Salve e envie para quem estuda arbitragem.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#arbitragem #disputeboards #UnB
```

**Legenda LinkedIn**

```
Os cursos de graduação em Direito no Brasil, em regra, ainda não têm uma disciplina específica de arbitragem.

Foi para suprir essa lacuna que Maria Augusta Rost e eu ministramos, na UnB, no 1º semestre de 2024, a disciplina "Arbitragem: teoria, prática e ambiente regulado", com a monitoria de Aline Rangel e Gabriel Santana Spillari. Os artigos dos alunos viraram o Volume I deste livro, que organizamos juntos.

A coletânea segue os três eixos da disciplina: arbitragem e procedimento; arbitragem temática (TCU, sociedades anônimas, agronegócio, trabalho e concorrência); e arbitragem setorial (óleo e gás, energia elétrica e telecomunicações). No capítulo de abertura, com Cynthia Ruas e Maria Augusta Rost, tratamos da experiência da ANTT com dispute boards.

Em que setores regulados a arbitragem ainda encontra mais resistência no Brasil?

Café com Tese Jurídica #022. Referência: ATHAYDE, Amanda; ROST, Maria Augusta; RANGEL, Aline; SPILLARI, Gabriel Santana (org.). Arbitragem: Teoria, Prática e Ambiente Regulado. Volume I. Brasília: Universidade de Brasília, Faculdade de Direito, 2024.

O livro está na aba Livros organizados do meu site: https://amandaathayde.com.br/livros-organizados/

Salve e envie para quem estuda arbitragem.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#arbitragem #disputeboards #UnB
```

---

## #023 · ter 12/01/2027 · Anulação, rescisão e repactuação de acordo de leniência: distinções incipientes mas necessárias

Capa: fundo roxo. Banner LinkedIn: marinho. 8 cards.
Folha de contato: `dossie/cct/prototipo/sheet_CCT023.png` (também `aprovacao/CCT023_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT023_LI_marinho.png`.

**Cards**

1. Capa: "Revisar um acordo de leniência: anular, rescindir ou repactuar?"
2. Tese · A tese: “Revisão” é termo genérico
3. Texto · Em resumo: O que dispara cada hipótese
4. Texto · As consequências: O que acontece depois
5. Texto · O ponto cego: E se quem descumpre é o Estado?
6. Tese · O Judiciário: A ADPF 1.051 como repactuação
7. Tese · Para o colaborador: A via possivelmente mais benéfica
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: PDF da Revista da CGU (Drive), extração conferida por mim (hifenizações de quebra de linha removidas).
- Card 2: "Tecnicamente, parece-nos necessário diferenciar as hipóteses de “revisão” dos acordos em suas três espécies: (i) anulação, (ii) rescisão e (iii) repactuação. Tais hipóteses não se confundem" (p. 55, literal, trecho inicial).
- Card 3: termos do quadro da seção 3 (p. 55, "Fonte: elaboração própria"), reproduzidos como texto, sem aspas.
- Card 6: "Esse, nos parece, é o cenário em que se insere a revisão dos acordos de leniência no âmbito da ADPF nº 1.051/DF, de relatoria do Ministro André Mendonça, no STF, que a nosso ver tecnicamente se enquadra como repactuação dos acordos" (p. 66, literal). Nota sobre o Min. Dias Toffoli: p. 58 e 66.
- Card 7: "Trata-se, assim, da alternativa possivelmente mais benéfica para os colaboradores que queiram rediscutir os termos em sede dos acordos de leniência" (p. 65, literal).
- Card 4: p. 58-66 (art. 53 do Decreto 11.129/2022 pelo levantamento da fonte). Card 5: p. 63-64.

**Para você confirmar**

- Páginas inferidas pelos cabeçalhos da extração (layout em duas colunas). Na minha contagem, a citação da ADPF fica na p. 66 (o levantamento dizia p. 65-66).
- Ano: fascículo jan.-jun. 2024, publicado online em 31/12/2024. Usei 2024.
- Os nomes das empresas lenientes (citados no artigo) ficaram de fora. O Ministro Dias Toffoli é citado na nota do card 6, como autoridade pública. Confirme se prefere tirar.
- O artigo reflete o cenário até meados de 2024; card 7 e legenda trazem essa ressalva.

**Legenda Instagram**

```
Revisar um acordo de leniência pode significar anular, rescindir ou repactuar. E a escolha muda as consequências.

Na Revista da CGU, defendo que "revisão" é termo genérico. Há três espécies: a anulação, quando há violação dos requisitos legais ou dos princípios basilares do acordo; a rescisão, quando há violação das obrigações do acordo; e a repactuação, quando uma circunstância altera a dinâmica do acordo durante a sua vigência.

A rescisão costuma ser pensada só a partir do descumprimento do particular. Nos acordos com CGU/AGU analisados, não foi identificada cláusula de rescisão a pedido do particular por descumprimento das autoridades públicas. No artigo, enquadro a revisão dos acordos na ADPF 1.051/DF, de relatoria do Ministro André Mendonça, como repactuação. Arraste para o lado.

O artigo foi aceito em julho de 2024. O andamento da ADPF pode ter mudado depois.

Café com Tese Jurídica #023. Referência: ATHAYDE, Amanda. Anulação, rescisão e repactuação de acordo de leniência: distinções incipientes mas necessárias. Revista da CGU, v. 16, n. 29, jan.-jun. 2024.

Mais sobre o artigo na aba Artigos acadêmicos do meu site (link na bio). Salve e envie para quem negocia ou revisa acordos de leniência.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#acordodeleniencia #anticorrupcao #compliance
```

**Legenda LinkedIn**

```
Revisar um acordo de leniência pode significar anular, rescindir ou repactuar. E a escolha muda as consequências.

Na Revista da CGU, defendo que "revisão" é termo genérico. Há três espécies: a anulação, quando há violação dos requisitos legais ou dos princípios basilares do acordo; a rescisão, quando há violação das obrigações do acordo; e a repactuação, quando uma circunstância altera a dinâmica do acordo durante a sua vigência.

A rescisão costuma ser pensada só a partir do descumprimento do particular. Nos acordos com CGU/AGU analisados, não foi identificada cláusula de rescisão a pedido do particular por descumprimento das autoridades públicas. No artigo, enquadro a revisão dos acordos na ADPF 1.051/DF, de relatoria do Ministro André Mendonça, como repactuação.

O artigo foi aceito em julho de 2024. O andamento da ADPF pode ter mudado depois.

Quando a autoridade pública descumpre um acordo de leniência, que remédio resta ao colaborador?

Café com Tese Jurídica #023. Referência: ATHAYDE, Amanda. Anulação, rescisão e repactuação de acordo de leniência: distinções incipientes mas necessárias. Revista da CGU, v. 16, n. 29, jan.-jun. 2024.

Mais sobre o artigo na aba Artigos acadêmicos do meu site: https://amandaathayde.com.br/artigos-academicos/

Salve e envie para quem negocia ou revisa acordos de leniência.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#acordodeleniencia #anticorrupcao #compliance
```
