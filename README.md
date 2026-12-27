# agendamento-pautas-quentes-para-redes-sociais

Sistema de produção e agendamento de conteúdo para as redes da Profa. Amanda Athayde
(Instagram @direitoempresarialcafecomleite, LinkedIn e YouTube): pautas quentes,
Café com Tese Jurídica, carrosséis, Reels e Shorts.

## Estrutura

- `sistema/meu-sistema/materiais/dossie/`: dossiê, planos 2027, calendários, pautas,
  legendas, pendências e o gerador de carrosséis (`semanas/serie-ocde/artes/gerar.py`
  e `conteudo.py`).
- `sistema/dossie/cct/prototipo/`: Café com Tese (edições em JSON, legendas, geradores).
- `sistema/dossie/calendario/` e `sistema/dossie/entressafra/`: calendário e cortes do podcast.
- `scripts/ilustracoes/`: ilustrações em SVG e renderização com Playwright.

As mídias (vídeos, imagens, PDFs e renders) não estão no repositório; ficam no Google
Drive e na máquina de trabalho (veja o `.gitignore`).
