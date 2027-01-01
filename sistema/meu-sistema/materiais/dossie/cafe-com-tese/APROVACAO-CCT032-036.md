# Aprovação: Café com Tese #032 a #036

Nada foi publicado, agendado nem enviado. Após a sua aprovação: IG (carrossel) + LinkedIn (banner único) às 08h, nas datas abaixo.

**Como foi feito (mesmas regras do #017-#031):**
- Cards gerados com `gerar_cct_paleta.py` (sem emoji, paleta por edição). Nenhum gerador foi alterado e não houve ajuste manual de HTML nesta leva.
- Cores do carrossel: #032 terracota, #033 oliva, #034 marinho, #035 mostarda, #036 ameixa. Vizinhos no grid (calendário v5 e PENDENCIAS): sex 22/01 #031 mostarda; 25/01 Cofig oceano (12h); 27/01 produção antecipada de prova vinho (12h); 28/01 crédito à exportação verde-água (12h); 29/01 tubos sem costura grafite (12h). Por isso o #034 não é vermelho, o #035 não é verde e o #036 não é grafite. Nenhuma cor se repete em dias vizinhos. As cores dos Reels do podcast desses dias não foram conferidas.
- Banners gerados numa execução única de `gerar_banner_li.py --cor-inicial=verde`: verde, marinho, ameixa, grafite e petróleo. Nenhum se repete em sequência nem com o grafite do #031, e nenhum tem a mesma cor do carrossel da sua edição.
- Capas: #033 usa a imagem da capa da 2ª edição (a mesma da série OCDE), e #035 a imagem da capa na loja da editora. As duas estão em `capas/` (PNG, fora do git, como as anteriores). #034 usa o logo do ConJur, #036 o do Migalhas, e #032 um recorte de texto, porque a capa do livro da Thoth só está no site.
- Fundo da capa, continuando a rotação: #032 roxo, #033 branco, #034 rosa, #035 roxo, #036 branco.
- As legendas novas estão em `legendas/legendas.json` (chaves 032 a 036), geradas por `legendas/legendas_032_036.py`, que reaproveita a função do `legendas_017_023.py`. As chaves anteriores não foram alteradas (conferido).
- Fontes guardadas em `/tmp/claude-0/s/227199148563/scratchpad/cct032_036/<edição>/FONTE.md`.
- Todos os 40 cards foram conferidos visualmente e por um teste automático de transbordamento de texto. Nenhum transborda.

| Edição | Data | Obra | Capa | Carrossel | Banner LI | Cards |
|---|---|---|---|---|---|---|
| #032 | seg 25/01/2027 | A submissão (ou não) dos créditos oriundos de acordos sancionadores com o poder público aos efeitos da recuperação judicial | roxo | terracota | verde | 8 |
| #033 | ter 26/01/2027 | Curso de Defesa Comercial e Interesse Público no Brasil - Teoria e Prática | branco | oliva | marinho | 8 |
| #034 | qua 27/01/2027 | Reparação de danos concorrenciais e a política de acordos com o CADE | rosa | marinho | ameixa | 8 |
| #035 | qui 28/01/2027 | Direito Empresarial, Esportes e Futebol | roxo | mostarda | grafite | 8 |
| #036 | sex 29/01/2027 | Whistleblowing: Boa-fé e programas de recompensas | branco | ameixa | petroleo | 8 |

## Repetições de tema nas próximas semanas (só proposta; `agenda_cct.json` não foi alterado)

- **#037 (seg 01/02, "Revisão de acordos de leniência: anulação, rescisão ou repactuação?")** repete o tema do #023 (ter 12/01, "Anulação, rescisão e repactuação de acordo de leniência"), com uns 20 dias de intervalo. Sugestão: trocar com uma edição posterior de outra área, como a #041 (05/02, Antitruste, Varejo e Infrações à Ordem Econômica), a #044 (15/02, Mulheres no Antitruste vol. I) ou a #046 (17/02, Comércio Internacional e Concorrência vol. I).
- **#038 (ter 02/02, "Cláusula de Não Concorrência e a Reforma do Código Civil")** repete o tema do #031 (sex 22/01, não concorrência nos EUA), com 11 dias de intervalo. Sugestão: trocar com a #046 (17/02) ou com a #050/#052 (23 e 25/02, Mulheres no Antitruste vols. II e III).
- Na mesma linha, a não concorrência volta na #042 (11/02, atletas), na #045 (16/02, Non-Compete Clauses) e na #053 (26/02, o mesmo artigo da FTC do #031). Vale espaçar esse bloco.
- Whistleblowing: o #036 (29/01) é o 3º artigo da série, mas o 1º e o 2º estão na #040 (04/02) e na #043 (12/02). Veja a sugestão no #036.

---

## #032 · seg 25/01/2027 · A submissão (ou não) dos créditos oriundos de acordos sancionadores com o poder público aos efeitos da recuperação judicial

Capa: fundo roxo. Cor do carrossel: terracota. Banner LinkedIn: verde. 8 cards.
Folha no Drive: https://drive.google.com/file/d/1g_K0ke1P6gjy2raaJLbtGkgSPYFyLHXL/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT032.png` (também `aprovacao/CCT032_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT032_LI_verde.png`.

**Cards**

1. Capa: "A empresa fez acordo de leniência e depois pediu recuperação judicial. A dívida entra no plano?"
2. Tese · A pergunta: Um tema sem critério claro
3. Texto · No STF: ADI 7.613 (lista)
4. Texto · Critério 1 · Temporal: Vale a data do fato gerador (duas colunas)
5. Texto · Critérios 2 e 3 · Titularidade e natureza: Para quem vai o dinheiro? (duas colunas)
6. Tese · Critério 4 · Meio de execução: Dívida ativa e execução fiscal
7. Texto · A zona cinzenta: Crédito fazendário não inscrito (lista)
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: o texto do capítulo não foi encontrado no Drive nem em outro lugar acessível. Usei o artigo "ADIn 7.613 e créditos de acordos de leniência na recuperação judicial: uma proposta de sistematização" (Amanda Athayde e Thalita Almeida, Migalhas, 24/08/2026; PDF no Drive), que resume o capítulo e o cita na nota 7. Os cards se limitam ao que está nesse resumo.
- Card 2: "Qual deve ser o tratamento conferido aos créditos oriundos de obrigações de pagar objeto de acordos sancionadores com o Poder Público no Brasil, na hipótese de a parte devedora requerer sua recuperação judicial?" (Migalhas, seção "Proposta de sistematização", literal).
- Card 3: pedidos da ADI 7.613 (Migalhas, 2º parágrafo) e "o julgamento está pendente" (7º parágrafo).
- Cards 4 e 5: "Primeiro", "Segundo" e "Terceiro critério proposto".
- Card 6: "a distinção entre créditos tributários e não tributários é irrelevante para fins de exclusão dos efeitos da recuperação judicial, quando cobrados por meio de execução fiscal" (Migalhas, "Quarto critério proposto", literal; é a síntese das autoras sobre o REsp 1.931.633/GO e o AgInt no AREsp 2.575.699/GO).
- Card 7: seção "Tema controvertido e a relevante manifestação do STF".
- Os casos de empresas citados no artigo foram deixados de fora de propósito.

**Para você confirmar**

- O capítulo já foi publicado? Em agosto de 2026, o Migalhas dizia "no prelo", com previsão para o 2º semestre de 2026. A referência do CTA segue a nota 7 (Thoth, 2026, v. 1), sem páginas. Se tiver o PDF, confiro os critérios e acrescento as páginas.
- O título do livro coordenado aparece só como "Cortes Superiores: temas de Direito Privado: obrigações, contratos e responsabilidade civil". No card usei "Cortes Superiores: temas de Direito Privado · v. 1".
- Não verifiquei o andamento da ADI 7.613 depois de agosto de 2026 (o site do STF está bloqueado aqui). O card 3 diz "Em agosto de 2026, o julgamento estava pendente". Se houve julgamento, é preciso atualizar o card.
- Sem capa: a imagem da capa está só no site (bloqueado aqui). A capa usa um recorte de texto, como no #029. Se me mandar a imagem, eu troco.
- Dia 25/01 também tem o carrossel do Cofig (12h, compliance) e o Story da OCDE (compliance). O #032 fica em outra área (recuperação judicial e acordos), mas é o terceiro conteúdo de compliance ou acordos no dia.

**Legenda Instagram**

```
A empresa fez acordo de leniência e depois pediu recuperação judicial. A dívida do acordo entra no plano?

O tema está no STF, na ADI 7.613 (relator Min. Dias Toffoli), que defende a submissão desses créditos à recuperação judicial. Em agosto de 2026, o julgamento estava pendente.

No capítulo escrito com Thalita Almeida, propomos quatro critérios cumulativos. Temporal: vale a data do fato gerador (art. 49 da Lei 11.101/2005 e Tema 1.051 do STJ), e o acordo celebrado antes do pedido se submete, em princípio, à recuperação. Titularidade: o crédito é fazendário (ente que pune ou órgão lesado) ou não fazendário (empresas ou cidadãos lesados). Natureza: o fazendário é não tributário; o não fazendário é quirografário. Meio de execução: inscrito em dívida ativa e cobrado por execução fiscal, o crédito fazendário fica fora da recuperação e pode ser repactuado por transação. Arraste para o lado.

A zona cinzenta é o crédito fazendário não inscrito. Aí pesam as cláusulas do acordo: garantia fiduciária, cláusula resolutiva expressa e cláusula que proíbe incluir o crédito no quadro de credores.

Café com Tese Jurídica #032. Referência: ATHAYDE, Amanda; ALMEIDA, Thalita. A submissão (ou não) dos créditos oriundos de acordos sancionadores com o Poder Público aos efeitos da recuperação judicial. In: ARAÚJO, Raul; D'ALESSANDRO, Gustavo; MAZZEI, Rodrigo Reis (coord.). Cortes Superiores: temas de Direito Privado. v. 1. Londrina: Thoth, 2026.

Saiba mais na aba Capítulos de livros do meu site (link na bio). Salve e envie para quem atua com recuperação judicial ou negocia acordos com o poder público.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#recuperacaojudicial #leniencia #acordos
```

**Legenda LinkedIn**

```
A empresa fez acordo de leniência e depois pediu recuperação judicial. A dívida do acordo entra no plano?

O tema está no STF, na ADI 7.613 (relator Min. Dias Toffoli), que defende a submissão desses créditos à recuperação judicial. Em agosto de 2026, o julgamento estava pendente.

No capítulo escrito com Thalita Almeida, propomos quatro critérios cumulativos. Temporal: vale a data do fato gerador (art. 49 da Lei 11.101/2005 e Tema 1.051 do STJ), e o acordo celebrado antes do pedido se submete, em princípio, à recuperação. Titularidade: o crédito é fazendário (ente que pune ou órgão lesado) ou não fazendário (empresas ou cidadãos lesados). Natureza: o fazendário é não tributário; o não fazendário é quirografário. Meio de execução: inscrito em dívida ativa e cobrado por execução fiscal, o crédito fazendário fica fora da recuperação e pode ser repactuado por transação.

A zona cinzenta é o crédito fazendário não inscrito. Aí pesam as cláusulas do acordo: garantia fiduciária, cláusula resolutiva expressa e cláusula que proíbe incluir o crédito no quadro de credores.

O STF deve tratar a dívida de um acordo de leniência como a de qualquer credor quirografário?

Café com Tese Jurídica #032. Referência: ATHAYDE, Amanda; ALMEIDA, Thalita. A submissão (ou não) dos créditos oriundos de acordos sancionadores com o Poder Público aos efeitos da recuperação judicial. In: ARAÚJO, Raul; D'ALESSANDRO, Gustavo; MAZZEI, Rodrigo Reis (coord.). Cortes Superiores: temas de Direito Privado. v. 1. Londrina: Thoth, 2026.

Saiba mais na aba Capítulos de livros do meu site: https://amandaathayde.com.br/capitulos-de-livros/

Salve e envie para quem atua com recuperação judicial ou negocia acordos com o poder público.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#recuperacaojudicial #leniencia #acordos
```

---

## #033 · ter 26/01/2027 · Curso de Defesa Comercial e Interesse Público no Brasil - Teoria e Prática

Capa: fundo branco. Cor do carrossel: oliva. Banner LinkedIn: marinho. 8 cards.
Folha no Drive: https://drive.google.com/file/d/1f1LNSUER4KVkqNd_ZMrLMn7VxmCJtO-i/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT033.png` (também `aprovacao/CCT033_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT033_LI_marinho.png`.

**Cards**

1. Capa: "Dumping, dano e nexo causal: o caminho até uma medida antidumping"
2. Tese · O livro: Teoria e prática lado a lado
3. Texto · Antidumping: Três elementos (lista)
4. Texto · A medida: As formas possíveis (lista)
5. Texto · Depois da medida: A medida pode ser revista (lista)
6. Texto · Interesse público: Aplicar, ou não, a medida (duas colunas)
7. Texto · A 2ª edição (2024): Quase 100 páginas a mais (lista)
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: o miolo do livro não foi lido. O docx no Drive tem 11,9 MB, e o arquivo `fontes/defcom_miolo.txt` é, na verdade, do livro de partes relacionadas, não do Curso. Usei: a descrição do site (aba Livros publicados); a 4ª capa da 2ª edição ("Capa_curso de defesa comercial_P3 para validar.pdf", Drive, mar. 2024; ISBN 978-65-5362-872-4); e o "Sumário Livro Curso DC e IP.pdf" (Drive, versão de 2022).
- Card 2: "Este livro propõe um inédito enlace entre teoria e prática sobre defesa comercial e interesse público no Brasil." (site, literal). Os cinco capítulos estão na 4ª capa.
- Cards 3 a 6: títulos de seções do sumário (2.3 a 2.8; 5.4 a 5.7; 5.9.1, "manutenção, suspensão, alteração ou extinção da medida").
- Card 7: 4ª capa da 2ª edição ("quase 100 páginas adicionais", decisões de 2022 a 2024, art. 109 do Decreto Antidumping, nova regulamentação de interesse público em vigor em 2023, trustees, EUA e direitos humanos, trabalho e meio ambiente).
- Capa: a mesma imagem da capa da 2ª edição (Saraiva Jur) já usada na série OCDE (`capa_curso_dc.png`). É pequena (232x334 px) e perde um pouco de nitidez.

**Para você confirmar**

- A numeração das seções vem do sumário de 2022, anterior à 1ª edição. Confirme se continua igual na 2ª edição (2024). Se mudou, eu ajusto as referências.
- Editora: li "Saraiva Jur" na imagem da capa. O local de publicação não foi confirmado e ficou fora do CTA.
- Se tiver a capa em alta resolução, eu troco.
- O tema de 26/01 era originalmente o carrossel dos tubos sem costura (antidumping, Res. Gecex 994), que foi para sex 29/01 12h. Os dois conteúdos tratam de antidumping na mesma semana. É um reforço, não uma repetição, mas vale saber.
- O mesmo livro volta no #065 (16/03), com foco em medida compensatória. Aqui o foco é a medida antidumping.

**Legenda Instagram**

```
Dumping, dano e nexo causal: o caminho até uma medida antidumping.

No "Curso de Defesa Comercial e Interesse Público no Brasil: Teoria e Prática", proponho um enlace entre teoria e prática. São cinco capítulos: histórico e estrutura decisória, antidumping, antissubsídios, salvaguardas e avaliação de interesse público.

No antidumping, a medida exige três elementos: dumping (valor normal, preço de exportação e margem), dano à indústria doméstica e nexo de causalidade, com a não atribuição de outros fatores. A medida pode ser provisória ou definitiva, com garantias ou compromissos de preço, e pode ser revista depois: final de período, alteração das circunstâncias, novo exportador, anticircunvenção, entre outras. Arraste para o lado.

A avaliação de interesse público pode levar à manutenção, à suspensão, à alteração ou à extinção da medida. A 2ª edição (2024) traz quase 100 páginas a mais, com decisões de 2022 a 2024 e a nova regulamentação de interesse público, em vigor desde 2023.

Café com Tese Jurídica #033. Referência: ATHAYDE, Amanda. Curso de Defesa Comercial e Interesse Público no Brasil: teoria e prática. 2. ed. atual. e ampl. Saraiva Jur, 2024.

O livro está na aba Livros publicados do meu site (link na bio). Salve e envie para quem atua com comércio exterior e defesa comercial.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#defesacomercial #antidumping #comercioexterior
```

**Legenda LinkedIn**

```
Dumping, dano e nexo causal: o caminho até uma medida antidumping.

No "Curso de Defesa Comercial e Interesse Público no Brasil: Teoria e Prática", proponho um enlace entre teoria e prática. São cinco capítulos: histórico e estrutura decisória, antidumping, antissubsídios, salvaguardas e avaliação de interesse público.

No antidumping, a medida exige três elementos: dumping (valor normal, preço de exportação e margem), dano à indústria doméstica e nexo de causalidade, com a não atribuição de outros fatores. A medida pode ser provisória ou definitiva, com garantias ou compromissos de preço, e pode ser revista depois: final de período, alteração das circunstâncias, novo exportador, anticircunvenção, entre outras.

A avaliação de interesse público pode levar à manutenção, à suspensão, à alteração ou à extinção da medida. A 2ª edição (2024) traz quase 100 páginas a mais, com decisões de 2022 a 2024 e a nova regulamentação de interesse público, em vigor desde 2023.

O interesse público deveria pesar mais nas decisões sobre medidas antidumping no Brasil?

Café com Tese Jurídica #033. Referência: ATHAYDE, Amanda. Curso de Defesa Comercial e Interesse Público no Brasil: teoria e prática. 2. ed. atual. e ampl. Saraiva Jur, 2024.

O livro está na aba Livros publicados do meu site: https://amandaathayde.com.br/livros-publicados/

Salve e envie para quem atua com comércio exterior e defesa comercial.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#defesacomercial #antidumping #comercioexterior
```

---

## #034 · qua 27/01/2027 · Reparação de danos concorrenciais e a política de acordos com o CADE

Capa: fundo rosa. Cor do carrossel: marinho. Banner LinkedIn: ameixa. 8 cards.
Folha no Drive: https://drive.google.com/file/d/1Mwayy6xdn3Nd8ka_m0h243v5HcVOXM9Q/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT034.png` (também `aprovacao/CCT034_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT034_LI_ameixa.png`.

**Cards**

1. Capa: "Como indenizar as vítimas de cartel sem enfraquecer a leniência?"
2. Tese · O dilema: Public e private enforcement
3. Texto · 1 · Prescrição: Cinco anos, contados do Cade (lista)
4. Texto · 2 · Reparação em dobro: Cartel paga em dobro
5. Tese · 3 · Quem colabora: Leniência e TCC protegidos
6. Texto · 4 · Processo: Três mudanças processuais (lista)
7. Texto · O que veio depois: A Lei 14.470/2022 (duas colunas)
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: PDF do artigo no ConJur (Drive). Título publicado: "Reparação de danos concorrenciais e a política pública de acordos com o Cade". Autores, na ordem do ConJur: Leonardo Rocha e Silva, Amanda Athayde e Jackson Ferreira, 19 jul. 2022.
- Card 2: "para que haja um reforço às ações de reparação no Brasil, há que se prever, igualmente, uma maior garantia aos signatários dos acordos de leniência ou TCC com o Cade." (7º parágrafo, literal); "decolou" (2º parágrafo); CCJC em 12/7/2022 (5º parágrafo).
- Cards 3 a 6: itens 1 a 4 do artigo. Card 5: "separar o joio do trigo e garantir um regime de reparação menos gravoso aos que colaboram com a autoridade" (item 3, literal).
- Card 7: Lei 14.470, de 16/11/2022 (texto no site do Senado): arts. 46-A, 47, §§ 1º a 4º, e 47-A entraram; o § 16 do art. 85 foi vetado.

**Para você confirmar**

- O site chama o artigo de "política de acordos com o CADE" e põe a Amanda como primeira autora. Usei o título e a ordem do ConJur. Confirme.
- Card 7: a ligação entre o PL 11.275/2018 e a Lei 14.470/2022 foi feita pelo conteúdo (os dispositivos coincidem). A lei não cita o número do PL. Confirme.
- O tema é próximo do #029 (20/01, aplicação da Lei 14.470/2022 no tempo). Aqui o foco é o desenho do PL e a proteção aos lenientes. Os dois ficam a uma semana de distância.

**Legenda Instagram**

```
Como indenizar as vítimas de cartel sem enfraquecer a leniência?

Em 2022, no ConJur, com Leonardo Rocha e Silva e Jackson Ferreira, analisamos o PL 11.275/2018, aprovado pela CCJC da Câmara em 12/7/2022. Nossa leitura: para reforçar as ações de reparação, é preciso dar mais garantia a quem assina leniência ou TCC com o Cade.

Destacamos quatro pontos. Prescrição de cinco anos, contados da publicação da decisão do Cade. Reparação em dobro nos cartéis. Proteção a quem colabora: signatários de leniência e TCC não pagam em dobro nem respondem solidariamente. E mudanças processuais: o repasse do sobrepreço não se presume, a decisão do Cade fundamenta tutela da evidência e quem firma TCC aceitaria a arbitragem. Arraste para o lado.

Em 16/11/2022, as mudanças viraram a Lei 14.470/2022. A arbitragem obrigatória no TCC foi vetada.

Café com Tese Jurídica #034. Referência: ROCHA E SILVA, Leonardo; ATHAYDE, Amanda; FERREIRA, Jackson. Reparação de danos concorrenciais e a política pública de acordos com o Cade. Consultor Jurídico (ConJur), 19 jul. 2022.

A íntegra está na aba Artigos de jornais do meu site (link na bio). Salve e envie para quem atua em disputas concorrenciais.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#reparacaodedanos #antitruste #leniencia
```

**Legenda LinkedIn**

```
Como indenizar as vítimas de cartel sem enfraquecer a leniência?

Em 2022, no ConJur, com Leonardo Rocha e Silva e Jackson Ferreira, analisamos o PL 11.275/2018, aprovado pela CCJC da Câmara em 12/7/2022. Nossa leitura: para reforçar as ações de reparação, é preciso dar mais garantia a quem assina leniência ou TCC com o Cade.

Destacamos quatro pontos. Prescrição de cinco anos, contados da publicação da decisão do Cade. Reparação em dobro nos cartéis. Proteção a quem colabora: signatários de leniência e TCC não pagam em dobro nem respondem solidariamente. E mudanças processuais: o repasse do sobrepreço não se presume, a decisão do Cade fundamenta tutela da evidência e quem firma TCC aceitaria a arbitragem.

Em 16/11/2022, as mudanças viraram a Lei 14.470/2022. A arbitragem obrigatória no TCC foi vetada.

A proteção aos lenientes equilibrou bem o incentivo às ações de reparação?

Café com Tese Jurídica #034. Referência: ROCHA E SILVA, Leonardo; ATHAYDE, Amanda; FERREIRA, Jackson. Reparação de danos concorrenciais e a política pública de acordos com o Cade. Consultor Jurídico (ConJur), 19 jul. 2022.

A íntegra está na aba Artigos de jornais do meu site: https://amandaathayde.com.br/artigos-de-jornais/

Salve e envie para quem atua em disputas concorrenciais.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#reparacaodedanos #antitruste #leniencia
```

---

## #035 · qui 28/01/2027 · Direito Empresarial, Esportes e Futebol

Capa: fundo roxo. Cor do carrossel: mostarda. Banner LinkedIn: grafite. 8 cards.
Folha no Drive: https://drive.google.com/file/d/1XEWld1TETD9LycTr9mpdZmbEejVQPDaU/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT035.png` (também `aprovacao/CCT035_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT035_LI_grafite.png`.

**Cards**

1. Capa: "Da SAF às bets: o Direito Empresarial entrou em campo"
2. Tese · O livro: Uma fase de renovação
3. Texto · De onde veio: Da pós-graduação da UnB (números)
4. Texto · Os temas: Do clube-empresa às apostas (lista)
5. Tese · O balanço: Efeitos dentro e fora de campo
6. Tese · O desafio: Promissor, porém frágil
7. Texto · Para ir além: Esporte e concorrência
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: o livro publicado não foi encontrado no Drive. Usei: a descrição do site (aba Livros organizados; cards 2, 5 e 6, literais) e a página do livro na editora Amanuense (organizadores, ano, ISBN 978-65-80788-59-0, 454 páginas, a origem na disciplina da pós-graduação da UnB, a lista de articulistas e os temas da sinopse; cards 3 e 4).
- Capa: imagem da capa na loja da Amanuense (`capas/esportes_futebol_2025.png`). A capa traz só os nomes dos organizadores e dos articulistas, sem fotos.
- Card 7: o #012 ("Concorrência e Esportes", org. Amanda Athayde e Victor Oliveira Fernandes, Amanuense, 2024).

**Para você confirmar**

- Coorganizadores: Rodrigo Monteiro de Castro e Elisa Boaventura, como na capa e na página da editora. Confirme a grafia.
- O card 3 diz "24 articulistas, além dos organizadores". Contei 23 nomes na capa, além dos organizadores; a página da editora lista 24 porque inclui a Amanda. Se preferir, troco por "mais de 20 articulistas".
- O sumário final não foi obtido. O card 4 segue a sinopse da editora, não a "Proposta de Sumário" de abril de 2025 que está no Drive.
- O card 5 diz que o livro "propõe aperfeiçoamentos institucionais". Isso vem da sinopse da editora, resumida por mim.

**Legenda Instagram**

```
Da SAF às bets: o Direito Empresarial entrou em campo.

Organizei, com Rodrigo Monteiro de Castro e Elisa Boaventura, o livro "Direito Empresarial, Esportes e Futebol" (Amanuense, 2025). Ele nasce da disciplina "Direito, Empresa e Mercado dos Esportes e do Futebol", do Programa de Pós-Graduação em Direito da UnB.

A criação das SAFs, pela Lei 14.193/2021, aproximou o futebol do ambiente empresarial, do mercado de capitais e da governança. Os textos tratam de governança, transparência, financiamento, arbitragem, mercado de capitais, recuperação judicial, concorrência, fusões e apostas, com análise de casos concretos. Arraste para o lado.

O diagnóstico: o processo de transformação é promissor, porém frágil, e exige segurança jurídica, previsibilidade e diálogo entre Estado, clubes, investidores e sociedade.

Café com Tese Jurídica #035. Referência: ATHAYDE, Amanda; CASTRO, Rodrigo Monteiro de; BOAVENTURA, Elisa (org.). Direito Empresarial, Esportes e Futebol. Amanuense, 2025.

O livro está na aba Livros organizados do meu site (link na bio). Salve e envie para quem acompanha a SAF e o mercado do futebol.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#saf #direitoesportivo #direitoempresarial
```

**Legenda LinkedIn**

```
Da SAF às bets: o Direito Empresarial entrou em campo.

Organizei, com Rodrigo Monteiro de Castro e Elisa Boaventura, o livro "Direito Empresarial, Esportes e Futebol" (Amanuense, 2025). Ele nasce da disciplina "Direito, Empresa e Mercado dos Esportes e do Futebol", do Programa de Pós-Graduação em Direito da UnB.

A criação das SAFs, pela Lei 14.193/2021, aproximou o futebol do ambiente empresarial, do mercado de capitais e da governança. Os textos tratam de governança, transparência, financiamento, arbitragem, mercado de capitais, recuperação judicial, concorrência, fusões e apostas, com análise de casos concretos.

O diagnóstico: o processo de transformação é promissor, porém frágil, e exige segurança jurídica, previsibilidade e diálogo entre Estado, clubes, investidores e sociedade.

O que falta para a SAF dar segurança jurídica a clubes e investidores?

Café com Tese Jurídica #035. Referência: ATHAYDE, Amanda; CASTRO, Rodrigo Monteiro de; BOAVENTURA, Elisa (org.). Direito Empresarial, Esportes e Futebol. Amanuense, 2025.

O livro está na aba Livros organizados do meu site: https://amandaathayde.com.br/livros-organizados/

Salve e envie para quem acompanha a SAF e o mercado do futebol.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#saf #direitoesportivo #direitoempresarial
```

---

## #036 · sex 29/01/2027 · Whistleblowing: Boa-fé e programas de recompensas

Capa: fundo branco. Cor do carrossel: ameixa. Banner LinkedIn: petroleo. 8 cards.
Folha no Drive: https://drive.google.com/file/d/1hz6kAtX5ML15nxts6OTVDgMtq-6cSieL/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT036.png` (também `aprovacao/CCT036_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT036_LI_petroleo.png`.

**Cards**

1. Capa: "O denunciante precisa estar de boa-fé? E deve ganhar uma recompensa?"
2. Texto · A série: Dois pontos polêmicos (lista)
3. Texto · Boa-fé: Presumida, mas relativa (lista)
4. Texto · Boa-fé: Quatro posições (lista)
5. Texto · Recompensas: O modelo dos EUA (números)
6. Texto · O piloto do DoJ (2024): Requisitos minuciosos (lista)
7. Tese · Dinheiro basta?: Recompensa não cria cultura sozinha
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: PDF do artigo no Migalhas (Drive). "Whistleblowing: Boa-fé e programas de recompensas", Amanda Athayde e Lucas Santos de Sousa, 18 dez. 2024. Parágrafos contados no corpo do texto.
- Card 2: 1º parágrafo. Card 3: 2º e 3º parágrafos (OCDE, 2016, p. 50-51). Card 4: 3º a 5º parágrafos; "não sejam um fator relevante" (IBA) e "fundamentos plausíveis" (Diretiva UE) são literais.
- Card 5: 7º parágrafo (15% a 30%; US$ 349 milhões em 2023). Card 6: 9º a 11º parágrafos.
- Card 7: "A concessão de benefícios financeiros pode não ser suficiente, por si só, para criar uma cultura de incentivo à realização de denúncias" (13º parágrafo, literal).

**Para você confirmar**

- Coautor: o Migalhas escreve "Lucas Santos de Sousa"; o site escreve "DE SOUZA, Lucas Santos". Usei a grafia do Migalhas.
- Este é o 3º artigo da série, mas a agenda publica antes os outros dois: o 1º (evolução histórica) é o #040, em 04/02, e o 2º (melhores práticas) é o #043, em 12/02. Sugestão: publicar o #040 em 29/01 e mover o #036 para depois do #043, na vaga de outra edição de Compliance. O #030 também mencionou o capítulo de whistleblowing. Só troco se você autorizar; não mexi no `agenda_cct.json`.
- No dia 29/01, às 12h, sai o carrossel dos tubos sem costura (grafite). O #036 é ameixa.

**Legenda Instagram**

```
O denunciante precisa estar de boa-fé? E deve ganhar uma recompensa?

No terceiro artigo da série sobre whistleblowing no Migalhas, com Lucas Santos de Sousa, tratamos desses dois pontos polêmicos.

Boa-fé: segundo a OCDE, ela costuma ser presumida e só é afastada se provado que a denúncia é falsa e de má-fé. Uma denúncia que depois se prova equivocada, por si só, não costuma tirar a proteção. A Transparência Internacional defende que a lei nem mencione boa-fé, e a diretiva europeia de 2019 fala em "fundamentos plausíveis". Arraste para o lado.

Recompensas: nos EUA, o False Claims Act paga de 15% a 30% do valor recuperado, e só em 2023 foram US$ 349 milhões. Em 2024, o DoJ lançou um programa piloto, com requisitos minuciosos. Mas dinheiro, sozinho, pode não criar uma cultura de denúncia: campanhas de conscientização e reforço positivo também contam.

Café com Tese Jurídica #036. Referência: ATHAYDE, Amanda; SOUSA, Lucas Santos de. Whistleblowing: Boa-fé e programas de recompensas. Migalhas, 18 dez. 2024.

A íntegra está na aba Artigos de jornais do meu site (link na bio). Salve e envie para quem cuida de canais de denúncia e compliance.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#whistleblowing #compliance #canaldedenuncia
```

**Legenda LinkedIn**

```
O denunciante precisa estar de boa-fé? E deve ganhar uma recompensa?

No terceiro artigo da série sobre whistleblowing no Migalhas, com Lucas Santos de Sousa, tratamos desses dois pontos polêmicos.

Boa-fé: segundo a OCDE, ela costuma ser presumida e só é afastada se provado que a denúncia é falsa e de má-fé. Uma denúncia que depois se prova equivocada, por si só, não costuma tirar a proteção. A Transparência Internacional defende que a lei nem mencione boa-fé, e a diretiva europeia de 2019 fala em "fundamentos plausíveis".

Recompensas: nos EUA, o False Claims Act paga de 15% a 30% do valor recuperado, e só em 2023 foram US$ 349 milhões. Em 2024, o DoJ lançou um programa piloto, com requisitos minuciosos. Mas dinheiro, sozinho, pode não criar uma cultura de denúncia: campanhas de conscientização e reforço positivo também contam.

O Brasil deveria adotar recompensas financeiras para denunciantes?

Café com Tese Jurídica #036. Referência: ATHAYDE, Amanda; SOUSA, Lucas Santos de. Whistleblowing: Boa-fé e programas de recompensas. Migalhas, 18 dez. 2024.

A íntegra está na aba Artigos de jornais do meu site: https://amandaathayde.com.br/artigos-de-jornais/

Salve e envie para quem cuida de canais de denúncia e compliance.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#whistleblowing #compliance #canaldedenuncia
```
