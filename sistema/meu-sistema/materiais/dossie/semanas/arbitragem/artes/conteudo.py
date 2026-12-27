"""Arbitragem. Fonte primária: TJSP, Apelação Cível 1103458-36.2025.8.26.0100, 29ª Câm. Dir. Privado,
rel. Des. César Augusto Fernandes, j. 21/10/2026 (PDF enviado pela Amanda em 14/12). Sem nome das partes (regra)."""

CARROSSEIS = {}
REELS = {}
BANNERS = {}

CARROSSEIS['tjsp_anul'] = dict(cor='terracota', area='ARBITRAGEM', selo='TJSP · OUT/2026', cards=[
 dict(tipo='capa', img=('tjsp_cabecalho.png', 260),
      titulo='A sentença arbitral parcial não resolveu tudo. Quando começa o prazo de 90 dias?',
      sub='TJSP, Apelação Cível 1103458-36.2025.8.26.0100, 29ª Câmara de Direito Privado, j. 21/10/2026.'),
 dict(tipo='texto', rot='A regra', titulo='90 dias para pedir a anulação',
      corpo=['A ação de nulidade da sentença arbitral, <b>parcial ou final</b>, deve ser proposta em até 90 dias do recebimento da notificação da sentença ou da decisão do pedido de esclarecimentos.'],
      ref='Lei 9.307/1996, art. 33, § 1º.'),
 dict(tipo='texto', rot='O que o TJSP disse', titulo='O prazo só corre se a matéria foi resolvida "de modo exauriente"',
      img=('tjsp_p5_exauriente.png', 330, 'TJSP, Ap. Cív. 1103458-36.2025.8.26.0100, voto, p. 5.'),
      corpo2=['Se a decisão parcial deixou o tema para a fase final, a anulatória contra esse ponto só nasce com a <b>sentença final</b>.']),
 dict(tipo='texto', rot='No caso', titulo='A decisão parcial de 2023 tinha reservado o tema para o fim',
      nums=[['64º dia', 'depois da notificação da decisão dos esclarecimentos da sentença final: foi quando a anulatória foi proposta']],
      corpo2=['O TJSP afastou a decadência, aplicou a causa madura e declarou nula a sentença arbitral final.']),
 dict(tipo='texto', rot='Os limites do controle judicial', titulo='O que o acórdão diz sobre revisar a sentença arbitral',
      lista=[['01', 'O controle "restringe-se estritamente aos aspectos de validade formal e observância ao devido processo legal e à ordem pública" (art. 32 da Lei 9.307/1996).'],
             ['02', 'O Judiciário "não atua como instância revisora da justiça material do julgamento arbitral".']],
      ref='TJSP, Ap. Cív. 1103458-36.2025.8.26.0100, voto, p. 6.'),
 dict(tipo='texto', rot='A cisão do negócio', titulo='Para o TJSP, os árbitros cindiram a relação "de maneira teratológica"',
      corpo=['A disputa envolvia três instrumentos coligados. A sentença arbitral condenou a cessionária como devedora, mas considerou irrelevante verificar as condições suspensivas da assunção da dívida.',
             'O acórdão viu julgamento <i>citra petita</i>, recusa indevida de jurisdição e ausência de fundamentação.'],
      ref='Lei 9.307/1996, art. 32, III e IV, c/c art. 26, II. Voto, p. 7 e 8.'),
 dict(tipo='texto', rot='Prova indeferida', titulo='O indeferimento da perícia foi tratado como cerceamento de defesa',
      img=('tjsp_p9_livre_convencimento.png', 220, 'TJSP, Ap. Cív. 1103458-36.2025.8.26.0100, voto, p. 9.'),
      corpo2=['Enquadramento: art. 32, VIII, c/c art. 21, § 2º, da Lei 9.307/1996.']),
 dict(tipo='cta', rot='Em resumo', titulo='O que o acórdão decidiu',
      extra=['<b>1.</b> O prazo de 90 dias só corre a partir do pronunciamento que resolveu o tema de modo exauriente.',
             '<b>2.</b> A cisão do negócio pelos árbitros foi qualificada como teratológica.',
             '<b>3.</b> O indeferimento de perícia pertinente foi tratado como cerceamento de defesa.'],
      para='quem atua com arbitragem'),
])
