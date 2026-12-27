# Aprovação: Café com Tese #027 a #031

Nada foi publicado, agendado nem enviado. Após a sua aprovação: IG (carrossel) + LinkedIn (banner único) às 08h, nas datas abaixo.

**Como foi feito (mesmas regras do #017-#026):**
- Cards gerados com `gerar_cct_paleta.py` (sem emoji, paleta por edição). Nenhum gerador foi alterado e não houve ajuste manual de HTML nesta leva.
- Cores do carrossel: #027 grafite, #028 terracota, #029 oliva, #030 vinho, #031 mostarda. O #027 é grafite, e não marinho, porque em 18/01 o Reel do DS646 (12h) é marinho e a peça das 18h é ameixa. Vizinhos no grid (calendário v4): 18/01 grafite, marinho, ameixa; 19/01 terracota, mostarda; 20/01 oliva, verde-água; 21/01 vinho, grafite; 22/01 mostarda. Cores repetidas na semana: o grafite do #027 e o da peça de 21/01 às 18h têm 7 peças entre eles; a mostarda de 19/01 às 12h e a do #031 têm 4. A regra de 3 peças de outras cores fica atendida.
- Banners gerados numa execução única de `gerar_banner_li.py --cor-inicial=terracota`: terracota, verde, marinho, ameixa e grafite. Nenhum se repete em sequência nem com o petróleo do #026, e o do #027 não é marinho.
- Capas: #027 e #030 usam a imagem da capa do livro no site (`capas/estudos_dc_2024.png` e `capas/estudos_consensualismo_2025.png`), sem fotos de outras pessoas. O PDF do #027 publicado não foi encontrado; o do #030 tem só o miolo. #028 usa o logo do JOTA (como o #013), #031 o logo do Migalhas, e #029 o recorte de texto da revista.
- Fundo da capa, continuando a rotação: #027 branco, #028 rosa, #029 roxo, #030 branco, #031 rosa.
- As legendas novas estão em `legendas/legendas.json` (chaves 027 a 031), geradas por `legendas/legendas_027_031.py`, que reaproveita a função do `legendas_017_023.py`. Como o #027 aponta para a aba Livros publicados, o script registra essa aba em tempo de execução, com a URL que já existia em `legendas.py`. As chaves 002 a 026 não foram alteradas (conferido).
- Fontes guardadas em `/tmp/claude-0/s/227199148563/scratchpad/cct027_031/<edição>/FONTE.md`.
- Todos os 40 cards foram conferidos visualmente e por um teste automático de transbordamento de texto. Nenhum transborda.

| Edição | Data | Obra | Capa | Carrossel | Banner LI | Cards |
|---|---|---|---|---|---|---|
| #027 | seg 18/01/2027 | Estudos em Direito da Concorrência | branco | grafite | terracota | 8 |
| #028 | ter 19/01/2027 | Novos ventos no combate à corrupção no Brasil: o que há de novo no Decreto Federal nº 11.129/2022, que regulamenta a Lei Anticorrupção? | rosa | terracota | verde | 8 |
| #029 | qua 20/01/2027 | Se, quando e como aplicar a Lei nº 14.470/2022 nas ações reparatórias por danos concorrenciais? | roxo | oliva | marinho | 8 |
| #030 | qui 21/01/2027 | Estudos em Consensualismo e Acordos com o Poder Público | branco | vinho | ameixa | 8 |
| #031 | sex 22/01/2027 | Non-compete clauses ban in the US and its signal for Brazilian companies | rosa | mostarda | grafite | 8 |

---

## #027 · seg 18/01/2027 · Estudos em Direito da Concorrência

Capa: fundo branco. Cor do carrossel: grafite. Banner LinkedIn: terracota. 8 cards.
Folha no Drive: https://drive.google.com/file/d/1Bi6SG8Mr8Xl7Q38E7svqLMq4AtwvJRdS/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT027.png` (também `aprovacao/CCT027_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT027_LI_terracota.png`.

**Cards**

1. Capa: "Mais de uma década de artigos sobre concorrência, reunidos em um livro"
2. Tese · O livro: Uma coletânea dos meus estudos
3. Texto · A estrutura: Seis blocos (lista)
4. Texto · Interfaces: Do gênero aos videogames (lista)
5. Texto · Estruturas e condutas: Fusões, abusos e cartéis (duas colunas)
6. Tese · Um exemplo: As três ondas do antitruste
7. Texto · Reparação de danos: Quando a vítima vai ao Judiciário (lista)
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: o PDF do livro publicado não está no Drive nem no site. Usei a descrição da aba Livros publicados do site, a capa do site e o manuscrito "COMPILADO_Artigos Amanda Athayde_v3 (SEM REFERÊNCIAS).docx" (Drive, fev. 2024), com a 4ª capa e o sumário em seis partes.
- Card 2: "reúne análises da autora sobre temas centrais do antitruste no Brasil" (site, aba Livros publicados, descrição do livro, literal).
- Card 6: "Nesse contexto, acredito que o Direito da Concorrência no Brasil é marcado por três “ondas”." (manuscrito, bloco 1, "As Três Ondas do Antitruste no Brasil", publicado originalmente no JOTA em 01/11/2017, 4º parágrafo, literal). A nota resume as três ondas descritas no mesmo texto.
- Cards 3, 4, 5 e 7: sumário e 4ª capa do manuscrito (títulos dos blocos e dos textos).

**Para você confirmar**

- Editora, prefácio (Ricardo Villas Bôas Cueva) e apresentação (Vinicius Marques de Carvalho): li só na imagem da capa do site, em baixa resolução. A referência do CTA diz "Editora Expert, 2024". Confirme.
- O sumário veio do manuscrito v3 (42 textos). Confirme se os seis blocos e os textos citados nos cards 4, 5 e 7 ficaram na versão publicada.
- A capa usada é o mockup do site (livro + tablet, 289x305 px), porque não achei o PDF do livro. Se tiver a capa em alta, eu troco.
- Card 2: "artigos que publiquei até 2023". O planejamento fala em artigos "entre 2011 e 2023".
- As três ondas (card 6) voltam no #234 (18/11/2027, "A terceira onda do antitruste chegou no Brasil"). Aqui ocupam um card só, como exemplo.

**Legenda Instagram**

```
Mais de uma década de artigos sobre concorrência, reunidos em um só livro.

Em "Estudos em Direito da Concorrência" (2024), reuni os artigos acadêmicos e de jornais que publiquei até 2023 e que considero os mais relevantes. O livro está organizado em seis blocos: política pública de defesa da concorrência, interfaces jurídicas, atos de concentração, condutas unilaterais, condutas coordenadas e ações privadas de reparação civil.

Os temas vão de gênero e antitruste, inteligência artificial, videogames e futebol (SAF) a fusões verticais e conglomerais, gun jumping, preços predatórios, hub and spoke, no poach, leniência e TCC. O último bloco trata da reparação de danos, inclusive da Lei 14.470/2022. Arraste para o lado.

Um dos textos é "As três ondas do antitruste no Brasil", de 2017: a consolidação do Cade e do controle de estruturas, o foco em cartéis e, por vir, as condutas unilaterais.

Café com Tese Jurídica #027. Referência: ATHAYDE, Amanda. Estudos em Direito da Concorrência. Editora Expert, 2024.

O livro está na aba Livros publicados do meu site (link na bio). Salve e envie para quem estuda ou atua com Direito da Concorrência.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#direitodaconcorrencia #antitruste #cade
```

**Legenda LinkedIn**

```
Mais de uma década de artigos sobre concorrência, reunidos em um só livro.

Em "Estudos em Direito da Concorrência" (2024), reuni os artigos acadêmicos e de jornais que publiquei até 2023 e que considero os mais relevantes. O livro está organizado em seis blocos: política pública de defesa da concorrência, interfaces jurídicas, atos de concentração, condutas unilaterais, condutas coordenadas e ações privadas de reparação civil.

Os temas vão de gênero e antitruste, inteligência artificial, videogames e futebol (SAF) a fusões verticais e conglomerais, gun jumping, preços predatórios, hub and spoke, no poach, leniência e TCC. O último bloco trata da reparação de danos, inclusive da Lei 14.470/2022.

Um dos textos é "As três ondas do antitruste no Brasil", de 2017: a consolidação do Cade e do controle de estruturas, o foco em cartéis e, por vir, as condutas unilaterais.

Qual tema do antitruste brasileiro mais mudou desde que esses textos foram escritos?

Café com Tese Jurídica #027. Referência: ATHAYDE, Amanda. Estudos em Direito da Concorrência. Editora Expert, 2024.

O livro está na aba Livros publicados do meu site: https://amandaathayde.com.br/livros-publicados/

Salve e envie para quem estuda ou atua com Direito da Concorrência.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#direitodaconcorrencia #antitruste #cade
```

---

## #028 · ter 19/01/2027 · Novos ventos no combate à corrupção no Brasil: o que há de novo no Decreto Federal nº 11.129/2022, que regulamenta a Lei Anticorrupção?

Capa: fundo rosa. Cor do carrossel: terracota. Banner LinkedIn: verde. 8 cards.
Folha no Drive: https://drive.google.com/file/d/1DOfcKOp7h1P2U3l4Q-ktZznRm3DW0z4q/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT028.png` (também `aprovacao/CCT028_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT028_LI_verde.png`.

**Cards**

1. Capa: "Lei Anticorrupção: o que mudou com o Decreto 11.129/2022?"
2. Texto · O contexto: Sete anos depois, um novo decreto (linha do tempo)
3. Texto · Investigação: Mais tempo e mais ferramentas (lista)
4. Texto · A multa: Novos percentuais (números)
5. Tese · O custo: Discricionariedade versus previsibilidade
6. Texto · Acordos de leniência: O que entrou no decreto (lista)
7. Tese · Segurança jurídica: Parâmetros para reduzir a multa
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: impressão da página do JOTA (Drive, 10 páginas) e o docx original do artigo (Drive), lido na íntegra. Páginas = páginas da impressão.
- Card 5: "conferindo, em tese, maior discricionariedade às autoridades, mas menor previsibilidade para os administrados" (p. 4, seção 2, literal; a frase completa começa em "o Decreto Federal nº 11.129/2022 indica apenas o percentual máximo").
- Card 7: "Trata-se, a nosso ver, de iniciativa importante, no sentido de dar maior segurança jurídica às partes na negociação dos acordos" (p. 8, seção 3, item 9, literal; a frase continua com "já que não há, na legislação anticorrupção, a possibilidade de imunidade total").
- Card 2: p. 1. Card 3: p. 2-3 (art. 3º, §§ 1º, 3º e 4º). Card 4: p. 4-5 (arts. 22 e 23). Card 6: p. 6-7 (arts. 32, 37, 39, 45 e 51). Nota do card 7: art. 47 e art. 16, § 2º, da Lei (redução de até 2/3).

**Para você confirmar**

- Ordem de autores: no JOTA e no docx, José Alexandre Buaiz Neto vem primeiro e você é a terceira. O site lista você primeiro. Na referência usei a ordem do JOTA.
- A cor do carrossel (terracota) é a mesma do banner do #027 no LinkedIn, mas são redes diferentes.

**Legenda Instagram**

```
Lei Anticorrupção: o que mudou com o Decreto 11.129/2022?

Publicado em 12/07/2022, o decreto substituiu o Decreto 8.420/2015, depois de mais de sete anos, e incorporou regras que estavam em portarias, instruções normativas e entendimentos da CGU e da AGU.

No JOTA, com José Alexandre Buaiz Neto, Daniel Costa Rebello, Camila Sobrinho e Luana Graziela Alves Fernandes, destacamos as mudanças. Na investigação preliminar, o prazo passou a 180 dias, com prorrogação indefinida, e passou a ser possível pedir busca e apreensão judicial. Na multa, o decreto indica só percentuais máximos: até 5% de redução por programa de integridade e 3% de agravante por reincidência, por exemplo. Na leniência, a reparação integral da parcela incontroversa do dano virou requisito, algo que a lei não prevê. Arraste para o lado.

Para nós, os parâmetros de redução da multa na leniência (art. 47) são uma iniciativa importante para dar maior segurança jurídica às negociações, já que a Lei Anticorrupção não prevê imunidade total.

Café com Tese Jurídica #028. Referência: BUAIZ NETO, José Alexandre; REBELLO, Daniel Costa; ATHAYDE, Amanda; SOBRINHO, Camila; FERNANDES, Luana Graziela Alves. Novos ventos no combate à corrupção no Brasil: o que há de novo no Decreto Federal nº 11.129/2022, que regulamenta a Lei Anticorrupção? JOTA, 13 jul. 2022.

A íntegra está na aba Artigos de jornais do meu site (link na bio). Salve e envie para quem cuida de compliance e integridade.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#leianticorrupcao #compliance #leniencia
```

**Legenda LinkedIn**

```
Lei Anticorrupção: o que mudou com o Decreto 11.129/2022?

Publicado em 12/07/2022, o decreto substituiu o Decreto 8.420/2015, depois de mais de sete anos, e incorporou regras que estavam em portarias, instruções normativas e entendimentos da CGU e da AGU.

No JOTA, com José Alexandre Buaiz Neto, Daniel Costa Rebello, Camila Sobrinho e Luana Graziela Alves Fernandes, destacamos as mudanças. Na investigação preliminar, o prazo passou a 180 dias, com prorrogação indefinida, e passou a ser possível pedir busca e apreensão judicial. Na multa, o decreto indica só percentuais máximos: até 5% de redução por programa de integridade e 3% de agravante por reincidência, por exemplo. Na leniência, a reparação integral da parcela incontroversa do dano virou requisito, algo que a lei não prevê.

Para nós, os parâmetros de redução da multa na leniência (art. 47) são uma iniciativa importante para dar maior segurança jurídica às negociações, já que a Lei Anticorrupção não prevê imunidade total.

Indicar só o percentual máximo da multa trouxe mais discricionariedade do que previsibilidade?

Café com Tese Jurídica #028. Referência: BUAIZ NETO, José Alexandre; REBELLO, Daniel Costa; ATHAYDE, Amanda; SOBRINHO, Camila; FERNANDES, Luana Graziela Alves. Novos ventos no combate à corrupção no Brasil: o que há de novo no Decreto Federal nº 11.129/2022, que regulamenta a Lei Anticorrupção? JOTA, 13 jul. 2022.

A íntegra está na aba Artigos de jornais do meu site: https://amandaathayde.com.br/artigos-de-jornais/

Salve e envie para quem cuida de compliance e integridade.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#leianticorrupcao #compliance #leniencia
```

---

## #029 · qua 20/01/2027 · Se, quando e como aplicar a Lei nº 14.470/2022 nas ações reparatórias por danos concorrenciais?

Capa: fundo roxo. Cor do carrossel: oliva. Banner LinkedIn: marinho. 8 cards.
Folha no Drive: https://drive.google.com/file/d/1ajPSjU9fNIX_EsPtuMbUulUperaSPQI8/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT029.png` (também `aprovacao/CCT029_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT029_LI_marinho.png`.

**Cards**

1. Capa: "A nova lei de danos concorrenciais vale para as ações que já estavam em curso?"
2. Tese · A pergunta: Uma lei sem regra de transição
3. Texto · A classificação: Processual ou material? (duas colunas)
4. Tese · A regra geral: Simples só na aparência
5. Texto · O método: Três situações (lista)
6. Texto · Prescrição: De 3 para 5 anos (números)
7. Tese · Conclusão: O desafio está no direito material
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: PDF do artigo publicado na Revista de Defesa da Concorrência (Drive), lido na íntegra.
- Card 2: "como se dará a aplicabilidade imediata ou a retroatividade da Lei nº 14.470/2022?" (p. 175, literal).
- Card 4: "Note-se que a simplicidade da aplicação de novas normas processuais (e materiais, como ver-se-á a seguir) é apenas aparente." (p. 176, literal).
- Card 7: "A maior dificuldade parece residir, como já se poderia esperar, nas normas de natureza material" (p. 186, literal). A nota parafraseia a p. 186 e o fecho "Há que se acompanhar, portanto, a aplicação concreta das normas pelo judiciário" (p. 189-190).
- Card 3: Tabela 1 (p. 175-176). Card 5: Resumo (p. 173) e conclusões (p. 188). Card 6: p. 174 e 181-182 (art. 206, § 3º, V, CC; REsp 2.095.107/SP).

**Para você confirmar**

- Grafia e revista: o PDF publicado diz "TREVIZO, Carolina Pagotto" e "Revista de Defesa da Concorrência". O site diz "TREVISO, Carolina" e "Revista de Direito da Concorrência". Usei o PDF. Vale corrigir o site.
- Tema próximo ao #034 (27/01, "Reparação de danos concorrenciais e a política de acordos com o CADE"). Para não repetir, este post fica no direito intertemporal: a regra do art. 47, § 3º (signatários de leniência e TCC) aparece só como item da lista do card 3, e nenhum card trata de leniência, TCC ou acordos.
- Página do trecho "Há que se acompanhar..." (nota do card 7): p. 189 ou 190, porque o marcador de página está ambíguo na extração.

**Legenda Instagram**

```
A nova lei de danos concorrenciais vale para as ações que já estavam em curso?

A Lei 14.470/2022 entrou em vigor em 16/11/2022 e mudou as ações privadas de reparação de danos concorrenciais, mas não trouxe regra de transição.

Na Revista de Defesa da Concorrência, com Carolina Pagotto Trevizo, separamos as normas novas em processuais (a decisão do Cade como base para a tutela da evidência; o repasse do sobrepreço que não se presume) e materiais (prescrição de 5 anos a partir do julgamento final do Cade; ressarcimento em dobro nos cartéis). As processuais valem de imediato para os processos em curso. As materiais seguem a lei do tempo dos fatos. Arraste para o lado.

Na prescrição, as ações ajuizadas até 15/11/2022 ficam com o prazo antigo de 3 anos, como decidiu a Terceira Turma do STJ no REsp 2.095.107/SP. Para nós, a maior dificuldade está nas normas materiais, nas ações em curso e nas que ainda serão ajuizadas sobre fatos anteriores à lei.

Café com Tese Jurídica #029. Referência: ATHAYDE, Amanda; TREVIZO, Carolina Pagotto. Se, quando e como aplicar a Lei nº 14.470/2022 nas ações reparatórias por danos concorrenciais? Revista de Defesa da Concorrência, v. 11, n. 2, p. 172-191, 2023.

A íntegra está na aba Artigos acadêmicos do meu site (link na bio). Salve e envie para quem atua em disputas empresariais e reparação de danos.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#reparacaodedanos #antitruste #direitoempresarial
```

**Legenda LinkedIn**

```
A nova lei de danos concorrenciais vale para as ações que já estavam em curso?

A Lei 14.470/2022 entrou em vigor em 16/11/2022 e mudou as ações privadas de reparação de danos concorrenciais, mas não trouxe regra de transição.

Na Revista de Defesa da Concorrência, com Carolina Pagotto Trevizo, separamos as normas novas em processuais (a decisão do Cade como base para a tutela da evidência; o repasse do sobrepreço que não se presume) e materiais (prescrição de 5 anos a partir do julgamento final do Cade; ressarcimento em dobro nos cartéis). As processuais valem de imediato para os processos em curso. As materiais seguem a lei do tempo dos fatos.

Na prescrição, as ações ajuizadas até 15/11/2022 ficam com o prazo antigo de 3 anos, como decidiu a Terceira Turma do STJ no REsp 2.095.107/SP. Para nós, a maior dificuldade está nas normas materiais, nas ações em curso e nas que ainda serão ajuizadas sobre fatos anteriores à lei.

O ressarcimento em dobro deve alcançar ações ajuizadas depois da lei sobre cartéis anteriores a ela?

Café com Tese Jurídica #029. Referência: ATHAYDE, Amanda; TREVIZO, Carolina Pagotto. Se, quando e como aplicar a Lei nº 14.470/2022 nas ações reparatórias por danos concorrenciais? Revista de Defesa da Concorrência, v. 11, n. 2, p. 172-191, 2023.

A íntegra está na aba Artigos acadêmicos do meu site: https://amandaathayde.com.br/artigos-academicos/

Salve e envie para quem atua em disputas empresariais e reparação de danos.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#reparacaodedanos #antitruste #direitoempresarial
```

---

## #030 · qui 21/01/2027 · Estudos em Consensualismo e Acordos com o Poder Público

Capa: fundo branco. Cor do carrossel: vinho. Banner LinkedIn: ameixa. 8 cards.
Folha no Drive: https://drive.google.com/file/d/1WvZPHtEEroC3WsqI-XmnL8Kh23YYY63k/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT030.png` (também `aprovacao/CCT030_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT030_LI_ameixa.png`.

**Cards**

1. Capa: "Leniência, ANPP, TCC, bets: os acordos com o poder público em um só livro"
2. Tese · O livro: Da sala de aula da UnB ao livro
3. Tese · O objetivo: Uma análise abrangente e crítica
4. Texto · Os temas: Do Cade às bets (lista)
5. Texto · Meu capítulo de abertura: Acordos dúplices e singulares (duas colunas)
6. Texto · Duas ondas: O que os dados mostram (linha do tempo)
7. Texto · Meus outros capítulos: Whistleblowing e bets (lista)
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: "MIOLO trecho Estudos em Acordos.pdf" (Drive): folha de rosto, ficha CIP, sumário, Apresentação (p. 9-13) e início do capítulo 1 (p. 17-21). Capa: imagem do site (sem fotos de pessoas).
- Organizadores exatamente como na folha de rosto: "ORGANIZAÇÃO AMANDA ATHAYDE LUIZ ROS CAMILA MONFERRARI".
- Card 2: "resultado do esforço coletivo de exímios pesquisadores que cursaram a disciplina que ofertei no Programa de Pós-Graduação na Universidade de Brasília (UnB), em 2024.1" (Apresentação, p. 9, literal). Corpo: "Agradeço aos monitores Luiz Ros e Camila Monferrari" (p. 9).
- Card 3: "oferecer uma análise abrangente, crítica e atualizada sobre os instrumentos consensuais no âmbito do Poder Público" (Apresentação, p. 9, literal).
- Card 4: sumário e lista de partes da Apresentação (p. 9-12). Cards 5 e 6: resumo do capítulo 1 (p. 17-18) e seções 2 e 3 (p. 19-21), parafraseados. Card 7: sumário (p. 261 e 553).

**Para você confirmar**

- Local de edição: a folha de rosto diz "SÃO PAULO ● 2025"; a ficha CIP diz "Brasília, DF : Amanuense, 2025". Usei São Paulo na referência do CTA.
- O título do capítulo 1 é diferente no sumário e na abertura do capítulo. Os cards não citam o título inteiro; a referência do card 5 usa a forma curta.
- Li o trecho do miolo (até a p. 21). A prova completa no Drive ("Estudos - REVISAO 1 Amanda_NOVO.pdf") não foi lida. A ordem e os nomes das partes vêm do sumário e da Apresentação.
- Um capítulo de outro autor tem nome de empresa no título. Ele não aparece nos cards nem nas legendas.

**Legenda Instagram**

```
Leniência, ANPP, TCC, bets: os acordos com o poder público em um só livro.

Organizei, com Luiz Ros e Camila Monferrari, o livro "Estudos em Consensualismo e Acordos com o Poder Público" (Amanuense, 2025). Ele reúne pesquisas dos alunos da disciplina que ofertei no Programa de Pós-Graduação em Direito da UnB em 2024.1.

São onze partes: temas gerais; leniência anticorrupção na CGU e na AGU, com interfaces com TCU, Receita e Carf; whistleblowing; solução consensual no TCU; leniência do Ministério Público; leniência e TCC no Cade; APS e termo de compromisso no BC e na CVM; ANPP; ANPC; colaboração premiada; e termo de compromisso nas bets. Arraste para o lado.

No capítulo de abertura, proponho distinguir acordos de natureza dúplice, que exigem colaboração e alavancagem investigativa, de acordos de natureza singular, que só encerram, suspendem ou evitam o processo. Assino também capítulos sobre whistleblowing e sobre o termo de compromisso na lei das bets.

Café com Tese Jurídica #030. Referência: ATHAYDE, Amanda; ROS, Luiz; MONFERRARI, Camila (org.). Estudos em Consensualismo e Acordos com o Poder Público. 1. ed. São Paulo: Amanuense, 2025.

O livro está na aba Livros organizados do meu site (link na bio). Salve e envie para quem negocia acordos com o poder público.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#acordos #leniencia #consensualidade
```

**Legenda LinkedIn**

```
Leniência, ANPP, TCC, bets: os acordos com o poder público em um só livro.

Organizei, com Luiz Ros e Camila Monferrari, o livro "Estudos em Consensualismo e Acordos com o Poder Público" (Amanuense, 2025). Ele reúne pesquisas dos alunos da disciplina que ofertei no Programa de Pós-Graduação em Direito da UnB em 2024.1.

São onze partes: temas gerais; leniência anticorrupção na CGU e na AGU, com interfaces com TCU, Receita e Carf; whistleblowing; solução consensual no TCU; leniência do Ministério Público; leniência e TCC no Cade; APS e termo de compromisso no BC e na CVM; ANPP; ANPC; colaboração premiada; e termo de compromisso nas bets.

No capítulo de abertura, proponho distinguir acordos de natureza dúplice, que exigem colaboração e alavancagem investigativa, de acordos de natureza singular, que só encerram, suspendem ou evitam o processo. Assino também capítulos sobre whistleblowing e sobre o termo de compromisso na lei das bets.

Faz sentido exigir colaboração investigativa em acordos que só encerram o processo?

Café com Tese Jurídica #030. Referência: ATHAYDE, Amanda; ROS, Luiz; MONFERRARI, Camila (org.). Estudos em Consensualismo e Acordos com o Poder Público. 1. ed. São Paulo: Amanuense, 2025.

O livro está na aba Livros organizados do meu site: https://amandaathayde.com.br/livros-organizados/

Salve e envie para quem negocia acordos com o poder público.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#acordos #leniencia #consensualidade
```

---

## #031 · sex 22/01/2027 · Non-compete clauses ban in the US and its signal for Brazilian companies

Capa: fundo rosa. Cor do carrossel: mostarda. Banner LinkedIn: grafite. 8 cards.
Folha no Drive: https://drive.google.com/file/d/1S_pYt0koXAP7vtkYFOt_BGC4s15yDrZ_/view
Folha de contato: `dossie/cct/prototipo/sheet_CCT031.png` (também `aprovacao/CCT031_contato.jpg`). Banner: `dossie/cct/prototipo/banners_li/CCT031_LI_grafite.png`.

**Cards**

1. Capa: "Os EUA baniram a cláusula de não concorrência. E as empresas brasileiras?"
2. Texto · A regra: O que a FTC aprovou
3. Texto · As exceções: O que fica de fora (lista)
4. Texto · Nos EUA: Contestada desde o início (números)
5. Tese · O sinal para o Brasil: A regra é americana
6. Texto · Cautelas: Três cuidados mínimos (lista)
7. Tese · No Brasil: Admitidas, com requisitos
8. CTA com referência e bio

**Fontes e páginas das citações**

- Texto-fonte: artigo em português no Migalhas (3 maio 2024), baixado e lido na íntegra (sem paginação; localização por parágrafo do corpo). Versão em inglês (SSRN, out. 2024) no Drive.
- Card 5: "Em termos pragmáticos, há que se reconhecer que a proibição se refere aos EUA, e não ao Brasil." (11º parágrafo, literal).
- Card 7: "Assim, é necessário um olhar atento aos desenvolvimentos que esse tema vai ter no Brasil." (15º parágrafo, literal).
- Card 2: 1º, 3º e 4º parágrafos. Card 3: 4º, 5º, 6º e 8º. Card 4: 1º, 5º, 6º e 10º. Card 6: 12º e 13º (as três cautelas, parafraseadas). Nota do card 7: 14º parágrafo.

**Para você confirmar**

- O post usa o título em inglês (como na agenda e no site), mas o texto-base é a versão em português do Migalhas. O CTA cita as duas.
- Coautor: o site escreve "GIUDI"; o Migalhas e o texto em inglês escrevem "Guidi". Usei Guidi.
- O que aconteceu depois com a regra nos EUA não foi pesquisado. Pelo que lembro, sem verificar, uma corte federal do Texas a afastou em agosto de 2024. Por isso o card 4 diz só que "quando o artigo foi escrito" a regra já estava sendo questionada na Justiça. Se quiser, acrescento uma linha atualizada com a fonte.
- O #019 (ConJur, fev. 2024, com Manuela Prata e André Cúrcio) já tratou da proposta da FTC (30 milhões de trabalhadores) e dos requisitos brasileiros. Aqui o foco é a regra final, as exceções e o sinal para empresas brasileiras. O #131 (21/06/2027) volta ao tema.

**Legenda Instagram**

```
Os EUA baniram a cláusula de não concorrência com trabalhadores. E as empresas brasileiras?

Em 23/04/2024, a FTC aprovou, por 3 a 2, uma regra que trata a não concorrência com trabalhadores como método desleal de competição. Ficaram de fora as cláusulas já existentes de executivos seniores, a venda de empresa de boa-fé (sem participação mínima) e acordos de confidencialidade e de não solicitação que não impeçam um novo emprego.

No Migalhas, com André Peyneau Cúrcio e Maurício Fróes Guidi, lembramos que a proibição se refere aos EUA, e não ao Brasil. Ainda assim, empresas brasileiras com empregados nos EUA devem olhar para os seus expatriados e acompanhar se haverá tentativa de aplicar a regra quando o controlador tem sede lá. Sugerimos três cuidados mínimos: um quadro global de quem está sujeito à cláusula, justificativa para cada uma e assessoria jurídica em caso de dúvida. Arraste para o lado.

Aqui, a cláusula é admitida com escopo limitado, prazo razoável, território e remuneração condizente. O tema pede um olhar atento no Brasil.

Café com Tese Jurídica #031. Referência: ATHAYDE, Amanda; CÚRCIO, André Peyneau; GUIDI, Maurício Fróes. O que regra que bane cláusula de não concorrência sinaliza no Brasil. Migalhas, 3 maio 2024. Em inglês: Non-compete clauses ban in the US and its signal for Brazilian companies. SSRN, out. 2024.

A íntegra está na aba Artigos de jornais do meu site (link na bio). Salve e envie para quem redige contratos de trabalho e de M&A.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#naoconcorrencia #direitodotrabalho #antitruste
```

**Legenda LinkedIn**

```
Os EUA baniram a cláusula de não concorrência com trabalhadores. E as empresas brasileiras?

Em 23/04/2024, a FTC aprovou, por 3 a 2, uma regra que trata a não concorrência com trabalhadores como método desleal de competição. Ficaram de fora as cláusulas já existentes de executivos seniores, a venda de empresa de boa-fé (sem participação mínima) e acordos de confidencialidade e de não solicitação que não impeçam um novo emprego.

No Migalhas, com André Peyneau Cúrcio e Maurício Fróes Guidi, lembramos que a proibição se refere aos EUA, e não ao Brasil. Ainda assim, empresas brasileiras com empregados nos EUA devem olhar para os seus expatriados e acompanhar se haverá tentativa de aplicar a regra quando o controlador tem sede lá. Sugerimos três cuidados mínimos: um quadro global de quem está sujeito à cláusula, justificativa para cada uma e assessoria jurídica em caso de dúvida.

Aqui, a cláusula é admitida com escopo limitado, prazo razoável, território e remuneração condizente. O tema pede um olhar atento no Brasil.

A decisão da FTC deve influenciar a análise do Cade sobre não concorrência em contratos de trabalho?

Café com Tese Jurídica #031. Referência: ATHAYDE, Amanda; CÚRCIO, André Peyneau; GUIDI, Maurício Fróes. O que regra que bane cláusula de não concorrência sinaliza no Brasil. Migalhas, 3 maio 2024. Em inglês: Non-compete clauses ban in the US and its signal for Brazilian companies. SSRN, out. 2024.

A íntegra está na aba Artigos de jornais do meu site: https://amandaathayde.com.br/artigos-de-jornais/

Salve e envie para quem redige contratos de trabalho e de M&A.

Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.

#naoconcorrencia #direitodotrabalho #antitruste
```
