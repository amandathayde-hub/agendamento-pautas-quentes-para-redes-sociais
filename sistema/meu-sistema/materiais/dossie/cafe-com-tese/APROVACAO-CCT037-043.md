# Aprovação: Café com Tese #037 a #043

Nada foi publicado, agendado nem enviado. Após a sua aprovação: IG (carrossel) + LinkedIn (banner único) às 08h, nas datas abaixo. Com isso, o Café com Tese fica pronto até 12/02, e as suas férias (26/01 a 09/02) ficam cobertas.

**Como foi feito (mesmas regras do #017-#036):**
- Cards gerados com `gerar_cct_paleta.py` (sem emoji, paleta por edição). Nenhum gerador foi alterado e não houve ajuste manual de HTML.
- Cores do carrossel: #037 vinho, #038 grafite, #039 terracota, #040 marinho, #041 mostarda, #042 oliva, #043 petróleo. Nenhuma cor se repete em dias vizinhos, e a sequência continua a partir do #036 (ameixa, 29/01). As cores dos Reels de fevereiro não foram conferidas.
- Banners gerados numa execução única de `gerar_banner_li.py --cor-inicial=terracota`, continuando depois do petróleo do #036: terracota, verde, marinho, ameixa, grafite, petróleo e terracota. Nenhum banner tem a cor do carrossel da sua edição.
- Capas: #039 usa a imagem da capa do livro (`capas/varejo.png`), #038 o logo do ConJur e #043 o do Migalhas. As outras quatro usam um recorte de texto, porque não há imagem da capa no repositório.
- Fundo da capa, continuando a rotação depois do #036 (branco): #037 rosa, #038 roxo, #039 branco, #040 rosa, #041 roxo, #042 branco, #043 rosa.
- As legendas novas estão em `legendas/legendas.json` (chaves 037 a 043), geradas por `legendas/legendas_037_043.py`, que reaproveita a função do `legendas_017_023.py`. As chaves anteriores não foram alteradas (conferido).
- Fontes guardadas em `/tmp/claude-0/s/227199148563/scratchpad/cct037_045/<edição>/FONTE.md`.
- Todos os 56 cards foram conferidos visualmente e por um teste automático de transbordamento de texto. Nenhum transborda.

| Edição | Data | Obra (nº original na agenda) | Área | Capa | Carrossel | Banner LI | Cards |
|---|---|---|---|---|---|---|---|
| #037 | seg 01/02/2027 | Medidas preventivas no antitruste: quando e como aplicar, à luz da experiência recente do Cade (era #055 (02/03)) | Concorrência | rosa | vinho | terracota | 8 |
| #038 | ter 02/02/2027 | Novo onion spaguetti bowl: comércio internacional e antitruste (era #079 (06/04)) | Comércio Internacional | roxo | grafite | verde | 8 |
| #039 | qua 03/02/2027 | Antitruste, Varejo e Infrações à Ordem Econômica (item 6.1, taxas de acesso à gôndola) (era #041 (05/02)) | Concorrência | branco | terracota | marinho | 8 |
| #040 | qui 04/02/2027 | Comentário a Teubner: a crise da teoria contratual e sua reinvenção em novas realidades (era #110 (20/05)) | Empresarial e Disputas | rosa | marinho | ameixa | 8 |
| #041 | sex 05/02/2027 | Mulheres no Antitruste, Volume I (2018) (era #044 (15/02)) | Concorrência | roxo | mostarda | grafite | 8 |
| #042 | qui 11/02/2027 | Guia Consolidado de Apoio ao Exportador Brasileiro Investigado em Processos de Defesa Comercial no Exterior (era #039 (03/02)) | Comércio Internacional | branco | oliva | petroleo | 8 |
| #043 | sex 12/02/2027 | Termo de Compromisso na lei das bets: autoridades envolvidas e fases da negociação (era #077 (02/04)) | Compliance e Acordos | rosa | petroleo | terracota | 8 |

## Nova ordem proposta (trocas de tema; `agenda_cct.json` não foi alterado)

A agenda original para 01 a 12/02 tinha três repetições de tema:
- #037 (revisão de acordos de leniência) repetia o #023 (12/01).
- #038 e #042 (não concorrência) repetiam o #031 (22/01).
- #040 e #043 (whistleblowing, 1º e 2º artigos) viriam logo depois do #036 (29/01, 3º artigo).

Também havia 3 edições de Compliance e Acordos em 7, e nenhuma de Concorrência além do #041.

A leva foi produzida na ordem abaixo. A numeração segue a ordem de publicação (#037 a #043), como nas levas anteriores. A coluna "era" indica o número da obra na agenda.

| Data | Nova edição | Obra | Área | Era |
|---|---|---|---|---|
| seg 01/02 | #037 | Medidas preventivas no antitruste | Concorrência | #055 (02/03) |
| ter 02/02 | #038 | Novo onion spaguetti bowl | Comércio Internacional | #079 (06/04) |
| qua 03/02 | #039 | Antitruste, Varejo e Infrações (item 6.1) | Concorrência | #041 (05/02) |
| qui 04/02 | #040 | Comentário a Teubner (redes de franquia) | Empresarial e Disputas | #110 (20/05) |
| sex 05/02 | #041 | Mulheres no Antitruste, Volume I | Concorrência | #044 (15/02) |
| qui 11/02 | #042 | Guia de Apoio ao Exportador | Comércio Internacional | #039 (03/02) |
| sex 12/02 | #043 | Termo de compromisso na lei das bets | Compliance e Acordos | #077 (02/04) |

Nenhuma delas repete tema publicado entre 18 e 29/01 nem fica a menos de 15 dias de um tema igual. Sobre o mesmo tema, a mais próxima é a #043: 15 dias depois do #035, que só mencionou as bets.

**Para onde vão as cinco obras deslocadas (proposta, nas vagas liberadas):**

| Obra | Era | Vaga proposta | Observação |
|---|---|---|---|
| Whistleblowing: evolução histórica (1º artigo) | #040 (04/02) | seg 15/02 (vaga do Mulheres I) | 17 dias depois do #036 |
| Whistleblowing: melhores práticas (2º artigo) | #043 (12/02) | ter 02/03 (vaga das medidas preventivas) | 15 dias depois do 1º; o #063 (12/03, whistleblowing em inglês) fica 10 dias depois |
| Não concorrência de atletas | #042 (11/02) | sex 02/04 (vaga das bets) | 35 dias depois do #053 (26/02, não concorrência); fica entre edições de esportes (25/03 e 08/04) |
| Revisão de acordos de leniência | #037 (01/02) | ter 06/04 (vaga do onion) | quase 3 meses depois do #023 |
| Não concorrência e Reforma do Código Civil | #038 (02/02) | qui 20/05 (vaga do comentário a Teubner) | 16 dias depois do #098 (04/05, earn-out e não concorrência) |

Se aprovar, a `agenda_cct.json` precisa ser atualizada com essas trocas. As obras deslocadas assumiriam os números das vagas que ocupam (#044, #055, #077, #079 e #110), e as datas de 01 a 12/02 passariam a ter as obras desta leva.

O bloco de não concorrência segue denso em fevereiro: #045 (16/02) e #053 (26/02, o mesmo artigo da FTC do #031). Vale pensar em espaçar também esse par.

---

## #037 · seg 01/02/2027 · Medidas preventivas no antitruste: quando e como aplicar, à luz da experiência recente do Cade

Capa: fundo rosa. Cor do carrossel: vinho. Banner LinkedIn: terracota. 8 cards. Na agenda: #055 (02/03).
Folha no Drive: https://drive.google.com/file/d/14kGwKOQNsX_h7GaKhpE_0RJKnxFH1oQY/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT037.png` (também `aprovacao/CCT037_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT037_LI_terracota.png`.

**Cards**

1. Capa: "Quando o Cade pode agir antes de terminar a investigação?"
2. Tese · O instituto: Urgência, mas com cautela
3. Texto · Critérios-chave: Os dois requisitos (duas colunas)
4. Texto · Princípios gerais: Quatro linhas mestras (lista)
5. Tese · Proporcionalidade: Nem excesso, nem juízo antecipado
6. Texto · No Cade, de 2020 a 2022: Oito casos analisados (números)
7. Tese · Política pública: Nem overenforcement, nem underenforcement
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: PDF do artigo (Drive), lido por inteiro. Revista de Defesa da Concorrência, v. 11, n. 1, p. 9-24, 2023 (DOI 10.52896/rdc.v11i1.1019). Autores como publicados: Amanda Athayde Linhares Martins, Cristianne Saccab Zarzur Chaccur e Jackson de Freitas Ferreira.
- Card 2: "podem ser instrumentos essenciais para combater os efeitos de condutas anticompetitivas quando não se pode aguardar o desfecho de uma investigação completa" (resumo e introdução, literal).
- Card 3: seção 2 (OCDE, 2022): "a força de um dos requisitos pode eventualmente compensar a fraqueza do outro"; art. 84 da Lei 12.529/2011 na nota 8.
- Card 4: seção 3 (os quatro princípios). Card 5: seção 3.3 (citação literal).
- Card 6: resumo e conclusões: 8 casos de 2020 a 2022; 3 (37,5%) indeferidos, 3 (37,5%) deferidos em parte, 2 (25%) deferidos por inteiro, um deles revertido na Justiça.
- Card 7: conclusões ("Trata-se de um equilíbrio nada fácil de se manter...", literal); erros tipo 1 e 2 na seção 4.1.
- Os nomes das empresas dos casos analisados ficaram de fora.

**Para você confirmar**

- Título: o cabeçalho traz "Medidas preventivas no antitruste: quando e como aplicar, à luz da experiência recente do Cade", mas o cabeçalho corrido e a referência sugerida trazem "Medidas preventivas no antitruste no Brasil: critérios-chave de aplicação, princípios gerais e aspectos de política pública à luz da experiência recente do Cade". Usei o primeiro, que é o da agenda. Confirme.
- Na referência do CTA, os coautores estão abreviados como no cabeçalho corrido (CHACCUR, Cristianne; FERREIRA, Jackson). No card de capa, os nomes estão completos.
- Sem imagem da capa da revista: a capa usa um recorte de texto.
- Cor: vinho vem logo depois do ameixa do #036 (29/01). As cores são diferentes, mas os tons são próximos. Se preferir mais contraste, troco o #037 por oliva (e o #042 por vinho).
- O tema volta na #114 (26/05, "Da busca crescente pelas medidas preventivas em matéria concorrencial"). Com a antecipação, as duas ficam quase 4 meses distantes, em vez de 12 semanas.

**Legenda Instagram**

```
O Cade pode mandar suspender uma conduta antes de terminar a investigação. Mas quando isso se justifica?

Em artigo na Revista de Defesa da Concorrência (2023), com Cristianne Saccab Zarzur Chaccur e Jackson de Freitas Ferreira, analisamos as medidas preventivas no antitruste.

Os critérios-chave são dois: fumus boni iuris (a probabilidade de a conduta ser anticompetitiva) e periculum in mora (a urgência para evitar um dano irreparável ou de difícil reparação, nos termos do art. 84 da Lei 12.529/2011). São cumulativos, mas a força de um pode compensar a fraqueza do outro.

Os princípios: temporariedade, reversibilidade e adaptabilidade; imediatidade e eficácia; proporcionalidade; e salvaguarda processual. Arraste para o lado.

Nos 8 casos do Cade entre 2020 e 2022 que analisamos, houve indeferimento em 3, deferimento parcial em 3 e deferimento integral em 2, e um deles foi revertido na Justiça. A medida preventiva é um ato de grande poder, que deve ser usado com parcimônia, sem overenforcement e sem underenforcement.

Café com Tese Jurídica #037. Referência: ATHAYDE, Amanda; CHACCUR, Cristianne; FERREIRA, Jackson. Medidas preventivas no antitruste: quando e como aplicar, à luz da experiência recente do Cade. Revista de Defesa da Concorrência, v. 11, n. 1, p. 9-24, 2023.

O link para a íntegra está na aba Artigos acadêmicos do meu site (link na bio). Salve e envie para quem atua com investigações no Cade.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#antitruste #cade #direitoconcorrencial
```

**Legenda LinkedIn**

```
O Cade pode mandar suspender uma conduta antes de terminar a investigação. Mas quando isso se justifica?

Em artigo na Revista de Defesa da Concorrência (2023), com Cristianne Saccab Zarzur Chaccur e Jackson de Freitas Ferreira, analisamos as medidas preventivas no antitruste.

Os critérios-chave são dois: fumus boni iuris (a probabilidade de a conduta ser anticompetitiva) e periculum in mora (a urgência para evitar um dano irreparável ou de difícil reparação, nos termos do art. 84 da Lei 12.529/2011). São cumulativos, mas a força de um pode compensar a fraqueza do outro.

Os princípios: temporariedade, reversibilidade e adaptabilidade; imediatidade e eficácia; proporcionalidade; e salvaguarda processual.

Nos 8 casos do Cade entre 2020 e 2022 que analisamos, houve indeferimento em 3, deferimento parcial em 3 e deferimento integral em 2, e um deles foi revertido na Justiça. A medida preventiva é um ato de grande poder, que deve ser usado com parcimônia, sem overenforcement e sem underenforcement.

Nos mercados digitais, as medidas preventivas deveriam ser mais frequentes?

Café com Tese Jurídica #037. Referência: ATHAYDE, Amanda; CHACCUR, Cristianne; FERREIRA, Jackson. Medidas preventivas no antitruste: quando e como aplicar, à luz da experiência recente do Cade. Revista de Defesa da Concorrência, v. 11, n. 1, p. 9-24, 2023.

O link para a íntegra está na aba Artigos acadêmicos do meu site: https://amandaathayde.com.br/artigos-academicos/

Salve e envie para quem atua com investigações no Cade.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#antitruste #cade #direitoconcorrencial
```

---

## #038 · ter 02/02/2027 · Novo onion spaguetti bowl: comércio internacional e antitruste

Capa: fundo roxo. Cor do carrossel: grafite. Banner LinkedIn: verde. 8 cards. Na agenda: #079 (06/04).
Folha no Drive: https://drive.google.com/file/d/12hRBAZ4mpEYauCye2HnhSU2zBs8ytwL0/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT038.png` (também `aprovacao/CCT038_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT038_LI_verde.png`.

**Cards**

1. Capa: "Por que o comércio internacional virou assunto antitruste?"
2. Texto · Camada 1 · Multilateral: A OMC perdeu tração (lista)
3. Texto · Camada 2 · Regional: Acordos regionais, com limites
4. Texto · Camada 3 · Nacional, com efeitos externos: O efeito Bruxelas (lista)
5. Tese · Camada 4 · Privada: ESG e a pergunta antitruste
6. Texto · Influxos recíprocos: Sem respostas prontas (lista)
7. Tese · A tese: Um onion spaghetti bowl
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: PDF da página do ConJur (Drive), 23/10/2023, áreas Comercial e Internacional. Autora única.
- Cards 2 a 4: as camadas multilateral, regional e nacional ("efeito Bruxelas"; desmatamento, CBAM e FSR; "Nuances.").
- Card 5: "Autoridades antitruste ao redor do mundo têm debatido se e em qual medida concorrentes podem se alinhar estrategicamente com objetivos ESG mais amplos." (literal).
- Card 6: no texto, a isenção antitruste aparece como pergunta ("Seria um safe harbour? Não há isenção antitruste, ainda que o objetivo seja legítimo?"). O card a mantém como pergunta.
- Card 7: "Cada uma das camadas do comércio internacional (multilateral, plurilateral, regional, nacional com efeitos externos) acaba sendo "descascada" e acaba desaguando em novas discussões antitruste." (literal).

**Para você confirmar**

- Grafia: o título publicado é "Novo onion spaguetti bowl" (com "spaguetti"), mas o corpo do texto escreve "spaghetti". Mantive a grafia publicada no título.
- A agenda chama o texto de "Novo onion spaguetti bowl: comércio internacional e antitruste". O subtítulo não aparece no ConJur, então usei só o título publicado.
- Fica 7 dias depois do #033 (26/01, Curso de Defesa Comercial). É a mesma área, mas o tema é outro (ESG e antitruste, não antidumping).

**Legenda Instagram**

```
Por que tantas discussões de comércio internacional estão virando discussões antitruste?

No artigo "Novo onion spaguetti bowl", no ConJur, descrevo o comércio internacional em camadas.

Na camada multilateral, a OMC teve poucos resultados em novos acordos, e o Órgão de Solução de Controvérsias está paralisado. Nos acordos regionais, há temas de vanguarda (trabalho, meio ambiente, gênero), mas faltam mecanismos de enforcement.

Na camada nacional, o "efeito Bruxelas": leis europeias como a de desmatamento, o CBAM e o FSR acabam valendo para quem quer vender para a UE. Arraste para o lado.

E na camada privada, a autorregulação ESG. Se as empresas de um setor quiserem metas de emissão zero para 2030, por exemplo, surge a dúvida antitruste: até que ponto concorrentes podem se alinhar em torno de objetivos ESG? Autoridades como a holandesa, a grega e a europeia tentam pautar esse debate.

Café com Tese Jurídica #038. Referência: ATHAYDE, Amanda. Novo onion spaguetti bowl. Consultor Jurídico (ConJur), 23 out. 2023.

A íntegra está na aba Artigos de jornais do meu site (link na bio). Salve e envie para quem atua com comércio internacional ou concorrência.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#comerciointernacional #antitruste #esg
```

**Legenda LinkedIn**

```
Por que tantas discussões de comércio internacional estão virando discussões antitruste?

No artigo "Novo onion spaguetti bowl", no ConJur, descrevo o comércio internacional em camadas.

Na camada multilateral, a OMC teve poucos resultados em novos acordos, e o Órgão de Solução de Controvérsias está paralisado. Nos acordos regionais, há temas de vanguarda (trabalho, meio ambiente, gênero), mas faltam mecanismos de enforcement.

Na camada nacional, o "efeito Bruxelas": leis europeias como a de desmatamento, o CBAM e o FSR acabam valendo para quem quer vender para a UE.

E na camada privada, a autorregulação ESG. Se as empresas de um setor quiserem metas de emissão zero para 2030, por exemplo, surge a dúvida antitruste: até que ponto concorrentes podem se alinhar em torno de objetivos ESG? Autoridades como a holandesa, a grega e a europeia tentam pautar esse debate.

Concorrentes deveriam ter um safe harbour para metas ESG conjuntas?

Café com Tese Jurídica #038. Referência: ATHAYDE, Amanda. Novo onion spaguetti bowl. Consultor Jurídico (ConJur), 23 out. 2023.

A íntegra está na aba Artigos de jornais do meu site: https://amandaathayde.com.br/artigos-de-jornais/

Salve e envie para quem atua com comércio internacional ou concorrência.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#comerciointernacional #antitruste #esg
```

---

## #039 · qua 03/02/2027 · Antitruste, Varejo e Infrações à Ordem Econômica (item 6.1, taxas de acesso à gôndola)

Capa: fundo branco. Cor do carrossel: terracota. Banner LinkedIn: marinho. 8 cards. Na agenda: #041 (05/02).
Folha no Drive: https://drive.google.com/file/d/14Y5aDnFAZSuO19eQ8xU0qoHtRoPqIRAl/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT039.png` (também `aprovacao/CCT039_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT039_LI_marinho.png`.

**Cards**

1. Capa: "Pagar para estar na gôndola: quando a taxa de acesso vira problema concorrencial?"
2. Tese · O conceito: Pagar para entrar ou para ficar
3. Texto · Na prática: Alguns exemplos (lista)
4. Texto · O debate: Duas escolas (duas colunas)
5. Texto · Lá fora: O tema chamou atenção (lista)
6. Tese · A proposta: Regra da razão
7. Texto · Quem pode ser investigado: Quem cobra e quem paga (duas colunas)
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: `fontes/varejo_boneco.pdf` (boneco de 480 páginas, de 15/03/2017), lido por inteiro. Páginas do boneco.
- Card 2: definição de taxas e condições de acesso, p. 247 (repete a da p. 234).
- Card 3: "as 10 seguintes, destacadas com o símbolo", p. 247-249 (quatro delas estão no card).
- Card 4: escolas da eficiência e do poder de mercado (Bloom, Cannon e Gundlach), p. 250-251.
- Card 5: FTC (workshop de 2000, relatório de 2001, estudo de 2003 em cinco categorias), Comissão Europeia (2000 e 2010), Austrália (2008, "ambíguo impacto"), Espanha (2011, "não seriam, via de regra, problemáticas", salvo cobranças retroativas ou não transparentes) e "mais assertivas, como a Europa, a Finlândia e a Noruega", p. 254-258.
- Card 6: proposta, p. 246 (literal). Card 7: enquadramentos, p. 262-269 (resumo na p. 269); "ROB + 1", p. 267.
- O #006 (14/12/2026) já usou o livro (gôndolas, p. 157, e dependência econômica). Esta edição usa outro trecho, o item 6.1. Os nomes das empresas dos casos citados no livro ficaram de fora.

**Para você confirmar**

- A paginação vem do boneco. Confirme com a edição impressa se as páginas 246-269 se mantiveram.
- A agenda indicava foco na p. 157, que já foi usada no #006. Troquei para o item 6.1. Se preferir outro trecho, eu refaço.
- O livro volta na agenda em 05/04 (#078), 06/05 (#100) e 18/05 (#108). Sugiro variar o trecho também nessas edições.

**Legenda Instagram**

```
O fornecedor paga para o produto entrar ou ficar na gôndola. Quando essa cobrança vira problema concorrencial?

No livro "Antitruste, varejo e infrações à ordem econômica" (Singular, 2017), o item 6.1 trata das taxas e condições de acesso para espaço em gôndola: todo pagamento, direto ou indireto, exigido como requisito para o produto entrar ou permanecer na categoria ou na gôndola.

O debate tem duas escolas. Para a da eficiência, a cobrança sinaliza a confiança no novo produto, transfere riscos e aloca um espaço escasso. Para a do poder de mercado, ela reflete o poder do varejista, favorece os grandes e pode excluir rivais menores. Arraste para o lado.

A proposta do livro é que a cobrança e o pagamento excessivos possam configurar condutas anticompetitivas, em análise pela regra da razão, nos termos do art. 36, § 3º, da Lei 12.529/2011: incisos II, III e IV na ótica do mercado de venda; incisos III, IV, V e X na ótica do mercado de compra; e incisos III e IV para o fornecedor que paga em excesso.

Café com Tese Jurídica #039. Referência: ATHAYDE, Amanda. Antitruste, varejo e infrações à ordem econômica. São Paulo: Singular, 2017. p. 246-269.

Saiba mais sobre o livro na aba Livros publicados do meu site (link na bio). Salve e envie para quem atua com varejo ou com direito concorrencial.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#antitruste #varejo #direitoconcorrencial
```

**Legenda LinkedIn**

```
O fornecedor paga para o produto entrar ou ficar na gôndola. Quando essa cobrança vira problema concorrencial?

No livro "Antitruste, varejo e infrações à ordem econômica" (Singular, 2017), o item 6.1 trata das taxas e condições de acesso para espaço em gôndola: todo pagamento, direto ou indireto, exigido como requisito para o produto entrar ou permanecer na categoria ou na gôndola.

O debate tem duas escolas. Para a da eficiência, a cobrança sinaliza a confiança no novo produto, transfere riscos e aloca um espaço escasso. Para a do poder de mercado, ela reflete o poder do varejista, favorece os grandes e pode excluir rivais menores.

A proposta do livro é que a cobrança e o pagamento excessivos possam configurar condutas anticompetitivas, em análise pela regra da razão, nos termos do art. 36, § 3º, da Lei 12.529/2011: incisos II, III e IV na ótica do mercado de venda; incisos III, IV, V e X na ótica do mercado de compra; e incisos III e IV para o fornecedor que paga em excesso.

Cobrar pelo espaço na gôndola é, em regra, eficiente ou arriscado?

Café com Tese Jurídica #039. Referência: ATHAYDE, Amanda. Antitruste, varejo e infrações à ordem econômica. São Paulo: Singular, 2017. p. 246-269.

Saiba mais sobre o livro na aba Livros publicados do meu site: https://amandaathayde.com.br/livros-publicados/

Salve e envie para quem atua com varejo ou com direito concorrencial.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#antitruste #varejo #direitoconcorrencial
```

---

## #040 · qui 04/02/2027 · Comentário a Teubner: a crise da teoria contratual e sua reinvenção em novas realidades

Capa: fundo rosa. Cor do carrossel: marinho. Banner LinkedIn: ameixa. 8 cards. Na agenda: #110 (20/05).
Folha no Drive: https://drive.google.com/file/d/1F7qOXbNfvTqTe3efcXCZ4Md3_ctBb2jE/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT040.png` (também `aprovacao/CCT040_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT040_LI_ameixa.png`.

**Cards**

1. Capa: "A franqueadora negociou descontos para a rede. Precisa repassá-los aos franqueados?"
2. Texto · O caso: Uma rede de óticas na Alemanha (números)
3. Texto · A decisão: O BGH mandou repassar
4. Texto · Nem mercado, nem sociedade: Um espaço intermediário (lista)
5. Tese · A chave de Teubner: A finalidade de rede
6. Texto · E no Brasil?: Leis esparsas e dúvidas
7. Tese · Conclusão: Problemas concretos
8. CTA com referência e bio

**Fontes e páginas das citações**

- Publicação: sumário do livro (PDF no Drive): "Comentário: A crise da teoria contratual e sua reinvenção em novas realidades (Laura Schertel Mendes e Amanda Athayde)", p. 480. Está em "Jurisprudência Sociológica: perspectivas teóricas e aplicações dogmáticas", org. Gunther Teubner, Ricardo Campos e Sérgio Antônio Ferreira Victor, 2020. Comenta o cap. 12 do livro, "Profit sharing como dever associativo (Verbundpflicht)? Da transferência de vantagens de rede em sistemas de franquia", p. 453.
- O PDF do livro no Drive para na p. 479. O conteúdo dos cards veio do manuscrito final ("Comentário Laura e Amanda final.doc", Drive). As citações dos cards 5 e 7 são literais do manuscrito.
- Card 2: 150 filiais próprias, 90 franqueadas, descontos de até 52% e lista "oficial" de 38% (3º e 4º parágrafos). Card 3: decisão do BGH e crítica de Teubner (5º e 6º). Card 4: quadro com as nomenclaturas (9º). Card 6: leis esparsas, TRF1 e STF (RE 737.937), do 12º parágrafo em diante.
- O nome da rede de óticas ficou de fora.

**Para você confirmar**

- O comentário publicado não foi lido, só o manuscrito. Se o texto mudou na edição, as citações podem ter mudado também. Se tiver o PDF das p. 480 em diante, eu confiro.
- Editora: o site diz Saraiva, 2020. O excerto lido não mostra a editora.
- Ordem dos autores: o livro põe Laura Schertel Mendes primeiro; o site lista "ATHAYDE; MENDES". Segui o livro.
- O manuscrito cita a Lei de Franquias antiga (Lei 8.955/94), substituída pela Lei 13.966/2019. Os cards e a legenda não citam o número da lei.

**Legenda Instagram**

```
A franqueadora obteve descontos maiores comprando para toda a rede. Ela precisa repassá-los aos franqueados?

Com Laura Schertel Mendes, escrevi um comentário ao texto de Gunther Teubner sobre profit sharing em redes de franquia, no livro "Jurisprudência Sociológica" (Saraiva, 2020).

O caso alemão: uma rede de óticas com 150 filiais próprias e 90 franqueadas obtinha descontos de até 52% dos fornecedores, mas mostrava às franqueadas uma lista "oficial" de 38%. O Tribunal Federal alemão reconheceu o direito ao repasse pela interpretação mais favorável de uma cláusula ambígua.

Para Teubner, o problema não é de interpretação: é a finalidade de rede, que combina interesse individual e coletivo e gera deveres de lealdade ampliados. Arraste para o lado.

No Brasil, esses contratos híbridos aparecem em leis esparsas (franquia, representação comercial, contrato de integração, comissão e agência no Código Civil), e a discussão ainda chega aos tribunais só de forma indireta.

Café com Tese Jurídica #040. Referência: MENDES, Laura Schertel; ATHAYDE, Amanda. Comentário: a crise da teoria contratual e sua reinvenção em novas realidades. In: TEUBNER, Gunther; CAMPOS, Ricardo; VICTOR, Sérgio Antônio Ferreira (org.). Jurisprudência Sociológica: perspectivas teóricas e aplicações dogmáticas. São Paulo: Saraiva, 2020. p. 480.

Saiba mais na aba Capítulos de livros do meu site (link na bio). Salve e envie para quem atua com franquias e contratos empresariais.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#direitoempresarial #franquia #contratos
```

**Legenda LinkedIn**

```
A franqueadora obteve descontos maiores comprando para toda a rede. Ela precisa repassá-los aos franqueados?

Com Laura Schertel Mendes, escrevi um comentário ao texto de Gunther Teubner sobre profit sharing em redes de franquia, no livro "Jurisprudência Sociológica" (Saraiva, 2020).

O caso alemão: uma rede de óticas com 150 filiais próprias e 90 franqueadas obtinha descontos de até 52% dos fornecedores, mas mostrava às franqueadas uma lista "oficial" de 38%. O Tribunal Federal alemão reconheceu o direito ao repasse pela interpretação mais favorável de uma cláusula ambígua.

Para Teubner, o problema não é de interpretação: é a finalidade de rede, que combina interesse individual e coletivo e gera deveres de lealdade ampliados.

No Brasil, esses contratos híbridos aparecem em leis esparsas (franquia, representação comercial, contrato de integração, comissão e agência no Código Civil), e a discussão ainda chega aos tribunais só de forma indireta.

O Direito brasileiro precisa de uma dogmática própria para as redes contratuais?

Café com Tese Jurídica #040. Referência: MENDES, Laura Schertel; ATHAYDE, Amanda. Comentário: a crise da teoria contratual e sua reinvenção em novas realidades. In: TEUBNER, Gunther; CAMPOS, Ricardo; VICTOR, Sérgio Antônio Ferreira (org.). Jurisprudência Sociológica: perspectivas teóricas e aplicações dogmáticas. São Paulo: Saraiva, 2020. p. 480.

Saiba mais na aba Capítulos de livros do meu site: https://amandaathayde.com.br/capitulos-de-livros/

Salve e envie para quem atua com franquias e contratos empresariais.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#direitoempresarial #franquia #contratos
```

---

## #041 · sex 05/02/2027 · Mulheres no Antitruste, Volume I (2018)

Capa: fundo roxo. Cor do carrossel: mostarda. Banner LinkedIn: grafite. 8 cards. Na agenda: #044 (15/02).
Folha no Drive: https://drive.google.com/file/d/1SAkJPhGxq6k4Exu3ovILkcZdXGRDMQs8/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT041.png` (também `aprovacao/CCT041_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT041_LI_grafite.png`.

**Cards**

1. Capa: "Concentrações, cartéis e política concorrencial em 21 artigos: o volume que abriu a série"
2. Tese · O livro: Um esforço coletivo
3. Texto · Organização e prefácio: Seis organizadoras
4. Texto · Parte 1: Concentração econômica (lista)
5. Texto · Parte 2: Infrações à ordem econômica (lista)
6. Texto · Parte 3: Política concorrencial (lista)
7. Tese · O prefácio: Igualdade de oportunidades
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: PDF do livro (Drive). Li a capa, a ficha catalográfica, o sumário e o prefácio.
- Organizadoras (ficha catalográfica): Agnes Macedo de Jesus, Amanda Athayde, Isabela Maiolino, Juliana Oliveira Domingues, Leonor Cordovil e Mylena Augusto de Matos. São Paulo: Editora Singular, 2018. Livro digital, ISBN 978-85-53066-12-4.
- Card 2: citação do site (aba Livros organizados), não do livro. A parceria com o Ibrac também vem do site.
- Card 3: o prefácio de Isabel Vaz é a palestra do 1º Seminário Women in Antitrust (10/05/2018).
- Cards 4 a 6: as três partes do sumário (21 capítulos). Os títulos foram resumidos por mim.
- Card 7: item 2 do prefácio (literal).

**Para você confirmar**

- A capa do livro escreve "Agnes Macedo"; a ficha catalográfica escreve "Agnes Macedo de Jesus". Usei a forma da ficha.
- O gancho não diz "escritos por mulheres", porque há pelo menos um coautor homem no volume (cap. 11).
- Sem imagem da capa no repositório: a capa usa um recorte de texto. Se quiser a capa real, me mande a imagem.
- O Volume II (#050) entra em 23/02 e o III (#052) em 25/02. Com a antecipação do Volume I para 05/02, a série fica mais espaçada.

**Legenda Instagram**

```
Um livro eletrônico, gratuito, com 21 artigos sobre concorrência. Foi assim que começou a série Mulheres no Antitruste.

O primeiro volume de "Mulheres no Antitruste" (Singular, 2018) foi publicado em parceria com o Ibrac e é resultado do esforço coletivo de mulheres atuantes no Direito da Concorrência, como organizadoras, comissão científica ou autoras.

A organização é de Agnes Macedo de Jesus, Amanda Athayde, Isabela Maiolino, Juliana Oliveira Domingues, Leonor Cordovil e Mylena Augusto de Matos, e o prefácio é de Isabel Vaz. Arraste para o lado.

O livro tem três partes: concentração econômica (contratos associativos, mercados digitais, efeitos conglomerados, remédios), infrações à ordem econômica (algoritmos, crimes ligados a cartel, tabelas de preços, leniência, cooperação internacional) e política concorrencial (acordos no Cade, compliance, inovação, acesso a documentos de leniência).

Café com Tese Jurídica #041. Referência: MACEDO DE JESUS, Agnes; ATHAYDE, Amanda; MAIOLINO, Isabela; DOMINGUES, Juliana Oliveira; CORDOVIL, Leonor; MATOS, Mylena Augusto de (org.). Mulheres no Antitruste. v. 1. São Paulo: Singular, 2018.

O livro é gratuito e está na aba Livros organizados do meu site (link na bio). Salve e envie para quem estuda ou atua com direito concorrencial.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#mulheresnoantitruste #direitoconcorrencial #antitruste
```

**Legenda LinkedIn**

```
Um livro eletrônico, gratuito, com 21 artigos sobre concorrência. Foi assim que começou a série Mulheres no Antitruste.

O primeiro volume de "Mulheres no Antitruste" (Singular, 2018) foi publicado em parceria com o Ibrac e é resultado do esforço coletivo de mulheres atuantes no Direito da Concorrência, como organizadoras, comissão científica ou autoras.

A organização é de Agnes Macedo de Jesus, Amanda Athayde, Isabela Maiolino, Juliana Oliveira Domingues, Leonor Cordovil e Mylena Augusto de Matos, e o prefácio é de Isabel Vaz.

O livro tem três partes: concentração econômica (contratos associativos, mercados digitais, efeitos conglomerados, remédios), infrações à ordem econômica (algoritmos, crimes ligados a cartel, tabelas de preços, leniência, cooperação internacional) e política concorrencial (acordos no Cade, compliance, inovação, acesso a documentos de leniência).

Qual desses temas de 2018 continua mais atual hoje?

Café com Tese Jurídica #041. Referência: MACEDO DE JESUS, Agnes; ATHAYDE, Amanda; MAIOLINO, Isabela; DOMINGUES, Juliana Oliveira; CORDOVIL, Leonor; MATOS, Mylena Augusto de (org.). Mulheres no Antitruste. v. 1. São Paulo: Singular, 2018.

O livro é gratuito e está na aba Livros organizados do meu site: https://amandaathayde.com.br/livros-organizados/

Salve e envie para quem estuda ou atua com direito concorrencial.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#mulheresnoantitruste #direitoconcorrencial #antitruste
```

---

## #042 · qui 11/02/2027 · Guia Consolidado de Apoio ao Exportador Brasileiro Investigado em Processos de Defesa Comercial no Exterior

Capa: fundo branco. Cor do carrossel: oliva. Banner LinkedIn: petroleo. 8 cards. Na agenda: #039 (03/02).
Folha no Drive: https://drive.google.com/file/d/1pEzVhfQRtqhCEKJ3NaOxxZBp6zdFTjAb/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT042.png` (também `aprovacao/CCT042_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT042_LI_petroleo.png`.

**Cards**

1. Capa: "Exportador brasileiro investigado por dumping lá fora: o que fazer?"
2. Tese · O guia: Para quem exporta
3. Texto · Quem apoia: Três atores do governo (lista)
4. Texto · Só a empresa pode fazer: O que não dá para delegar (lista)
5. Texto · Cooperar ou não?: Uma decisão da empresa (duas colunas)
6. Texto · Se não cooperar: A melhor informação disponível
7. Texto · Outra saída: O compromisso de preços
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: PDF consolidado do guia (Drive), lido por inteiro. 2ª edição (versão consolidada), novembro de 2020. Coordenação geral: Amanda Athayde Linhares Martins Rivera.
- Card 2: apresentação do guia (citação literal).
- Card 3: pergunta 3.1 (SDCOM/CGSA, DDF/MRE e embaixadas) e pergunta 3.4 (o governo não substitui advogados e consultores).
- Card 4: pergunta 3.4 (responder questionários, fornecer dados, habilitar-se, aceitar verificações in loco e participar de audiências).
- Card 5: perguntas 5.7 (margem individual; cooperação parcial) e 5.9 (custos).
- Card 6: perguntas 4.8 e 5.10 (melhor informação disponível; art. 6.8 e Anexo II do AAD, art. 12.7 do ASMC). Card 7: pergunta 5.11.

**Para você confirmar**

- A imagem da capa do guia está no Drive, mas não consegui baixá-la para cá. A capa usa um recorte de texto. Se quiser a capa real, salve a imagem em `capas/`.
- A legenda diz "Coordenei o guia quando era subsecretária da SDCOM", em primeira pessoa, como nas legendas anteriores. Os cards usam a terceira pessoa.
- Movido de 03/02 para 11/02 para não cair no mesmo dia do Reel "Exportador: a nova declaração anticorrupção" (03/02, 18h). Em 11/02 sai o Reel da OCDE (compliance, 18h), de outra área.

**Legenda Instagram**

```
Sua empresa exporta e foi investigada por dumping em outro país. O que fazer?

O Guia de Apoio ao Exportador Brasileiro Investigado em Processos de Defesa Comercial no Exterior (SDCOM, 2ª edição, versão consolidada, novembro de 2020) responde a essa pergunta. Coordenei o guia quando era subsecretária da SDCOM.

Três atores do governo apoiam o exportador: a SDCOM, o Itamaraty (DDF) e as embaixadas. Mas o apoio é técnico: responder questionários, fornecer dados, habilitar-se e aceitar verificações cabe à empresa.

Cooperar é decisão da empresa. A vantagem é uma margem individual, que tende a ser mais baixa. Os custos são tempo, consultores, tradução oficial e, às vezes, um representante local. Cooperação parcial pode ser tratada como não cooperação, e quem não coopera fica sujeito à melhor informação disponível. Arraste para o lado.

Outra saída, em antidumping e subsídios, é o compromisso de preços.

Café com Tese Jurídica #042. Referência: BRASIL. Ministério da Economia. SDCOM. Guia de apoio ao exportador brasileiro investigado em processos de defesa comercial no exterior. 2. ed. (versão consolidada). Brasília, nov. 2020.

Mais sobre o guia na aba Outras publicações do meu site (link na bio). Salve e envie para quem exporta ou assessora exportadores.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#defesacomercial #comerciointernacional #exportacao
```

**Legenda LinkedIn**

```
Sua empresa exporta e foi investigada por dumping em outro país. O que fazer?

O Guia de Apoio ao Exportador Brasileiro Investigado em Processos de Defesa Comercial no Exterior (SDCOM, 2ª edição, versão consolidada, novembro de 2020) responde a essa pergunta. Coordenei o guia quando era subsecretária da SDCOM.

Três atores do governo apoiam o exportador: a SDCOM, o Itamaraty (DDF) e as embaixadas. Mas o apoio é técnico: responder questionários, fornecer dados, habilitar-se e aceitar verificações cabe à empresa.

Cooperar é decisão da empresa. A vantagem é uma margem individual, que tende a ser mais baixa. Os custos são tempo, consultores, tradução oficial e, às vezes, um representante local. Cooperação parcial pode ser tratada como não cooperação, e quem não coopera fica sujeito à melhor informação disponível.

Outra saída, em antidumping e subsídios, é o compromisso de preços.

Sua empresa estaria preparada para responder a um questionário antidumping estrangeiro?

Café com Tese Jurídica #042. Referência: BRASIL. Ministério da Economia. SDCOM. Guia de apoio ao exportador brasileiro investigado em processos de defesa comercial no exterior. 2. ed. (versão consolidada). Brasília, nov. 2020.

Mais sobre o guia na aba Outras publicações do meu site: https://amandaathayde.com.br/outras-publicacoes/

Salve e envie para quem exporta ou assessora exportadores.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#defesacomercial #comerciointernacional #exportacao
```

---

## #043 · sex 12/02/2027 · Termo de Compromisso na lei das bets: autoridades envolvidas e fases da negociação

Capa: fundo rosa. Cor do carrossel: petroleo. Banner LinkedIn: terracota. 8 cards. Na agenda: #077 (02/04).
Folha no Drive: https://drive.google.com/file/d/1eqe0VQRAZ2-Glih_u_ppSeam6lGC0Xa8/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT043.png` (também `aprovacao/CCT043_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT043_LI_terracota.png`.

**Cards**

1. Capa: "Termo de compromisso nas bets: quem negocia e quais são as fases?"
2. Texto · A série: O terceiro artigo (lista)
3. Texto · Autoridades: Três papéis no Ministério da Fazenda (lista)
4. Texto · Fases 1 a 3: Da proposta à negociação (lista)
5. Texto · Fases 4 a 6: Da decisão à assinatura (lista)
6. Texto · Depois da assinatura: Publicidade e cumprimento (lista)
7. Tese · Primeiras conclusões: Incentivos para negociar
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: PDF da página do Migalhas (Drive). Migalhas de Peso, 30/04/2025. Amanda Athayde, André Santa Ritta e Lucas Santos de Sousa. É o 3º artigo da série.
- Card 3: seção 1 (Decreto 11.907/2024). Cards 4 a 6: seção 2, fases 1 a 8 (Portaria SPA/MF 1.233/2024, art. 41 a 46; Lei 14.790/2023, art. 43).
- Card 7: "fica nítido que o legislador criou incentivos significativos para fomentar esse tipo de acordo com a SPA/MF" (seção 3, literal).

**Para você confirmar**

- O artigo diz haver "6 fases" na negociação, mas descreve 8: as fases 7 (publicação) e 8 (declaração de cumprimento) vêm depois da assinatura. Os cards mostram as fases 1 a 6 como negociação e tratam da 7 e da 8 como "Depois da assinatura".
- Os dois primeiros artigos da série não estão na agenda como edições próprias. Este pode ser lido sozinho.
- O tema das bets apareceu no #035 (28/01), 15 dias antes, mas lá o foco era esportes. O #097 (03/05, Settlement Agreements under the Brazilian Betting Law) trata do mesmo tema em inglês. Com a antecipação, os dois ficam quase 3 meses distantes, em vez de um.

**Legenda Instagram**

```
Termo de compromisso na lei das bets: quem negocia e quais são as etapas?

No terceiro artigo da série no Migalhas, com André Santa Ritta e Lucas Santos de Sousa, tratamos das autoridades e das fases da negociação.

Três autoridades no Ministério da Fazenda: a Subsecretaria de Monitoramento e Fiscalização instaura e instrui; a Subsecretaria de Ação Sancionadora julga em primeira instância e conduz as tratativas; e a SPA/MF decide e assina.

As fases: proposta (antes da decisão de primeira instância), análise inicial em 60 dias, negociação em 60 dias, decisão intermediária, decisão final da SPA/MF, assinatura (o processo fica suspenso), publicação em até 5 dias úteis e declaração de cumprimento. Se a proposta for rejeitada, não cabe nova proposta sobre o mesmo fato. Arraste para o lado.

O termo é título executivo extrajudicial, não gera benefício criminal e pode ser assinado sem confissão.

Café com Tese Jurídica #043. Referência: ATHAYDE, Amanda; SANTA RITTA, André; SOUSA, Lucas Santos de. Termo de compromisso na lei das bets: autoridades envolvidas e fases da negociação. Migalhas, 30 abr. 2025.

A íntegra está na aba Artigos de jornais do meu site (link na bio). Salve e envie para quem atua no setor de apostas ou com direito administrativo sancionador.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#bets #compliance #direitoadministrativo
```

**Legenda LinkedIn**

```
Termo de compromisso na lei das bets: quem negocia e quais são as etapas?

No terceiro artigo da série no Migalhas, com André Santa Ritta e Lucas Santos de Sousa, tratamos das autoridades e das fases da negociação.

Três autoridades no Ministério da Fazenda: a Subsecretaria de Monitoramento e Fiscalização instaura e instrui; a Subsecretaria de Ação Sancionadora julga em primeira instância e conduz as tratativas; e a SPA/MF decide e assina.

As fases: proposta (antes da decisão de primeira instância), análise inicial em 60 dias, negociação em 60 dias, decisão intermediária, decisão final da SPA/MF, assinatura (o processo fica suspenso), publicação em até 5 dias úteis e declaração de cumprimento. Se a proposta for rejeitada, não cabe nova proposta sobre o mesmo fato.

O termo é título executivo extrajudicial, não gera benefício criminal e pode ser assinado sem confissão.

O termo de compromisso vai se tornar a regra nos processos sancionadores das bets?

Café com Tese Jurídica #043. Referência: ATHAYDE, Amanda; SANTA RITTA, André; SOUSA, Lucas Santos de. Termo de compromisso na lei das bets: autoridades envolvidas e fases da negociação. Migalhas, 30 abr. 2025.

A íntegra está na aba Artigos de jornais do meu site: https://amandaathayde.com.br/artigos-de-jornais/

Salve e envie para quem atua no setor de apostas ou com direito administrativo sancionador.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#bets #compliance #direitoadministrativo
```
