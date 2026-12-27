"""Variante SEM EMOJI do gerador do Café com Tese (a partir do #017).
Não altera gerar_cct.py: importa o módulo, zera o símbolo ☕🥛 do rodapé (TEMAS[*]['simb'])
e remove do HTML gerado os emojis fixos do template (☕🥛 na capa e no card final; 📖 📲 🔖 na lista do CTA).
Falha se sobrar algum emoji. Uso: python3 gerar_cct_sem_emoji.py edicoes/CCT017.json [...]"""
import json, subprocess, pathlib, re, sys
import gerar_cct as G

AQUI = pathlib.Path(__file__).parent
EMOJIS = ['☕🥛 ', '☕🥛', '📖 ', '📲 ', '🔖 ']
RX_EMOJI = re.compile('[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]')
for t in G.TEMAS.values():
    t['simb'] = ''


def limpa(h):
    for e in EMOJIS:
        h = h.replace(e, '')
    sobra = RX_EMOJI.findall(h)
    if sobra:
        raise SystemExit(f'emoji restante: {sobra}')
    return h


if __name__ == '__main__':
    for arq in sys.argv[1:]:
        d = json.load(open(arq))
        G.AREA, G.NUM, G.VEICULO, G.SELO, G.CTA_LER = d['area'], d['num'], d.get('veiculo', ''), d.get('selo', ''), d['cta_ler']
        G.OBRA = d['obra']
        cards = d['cards']; cod = 'CCT' + G.NUM.strip('#')
        out = AQUI / f'out_{cod}'; out.mkdir(exist_ok=True); jobs = []
        MIX = ['B', 'A', 'R'] * 4
        for i, c in enumerate(cards):
            f = out / f'{cod}_{i+1:02d}.html'; f.write_text(limpa(G.card(c, G.TEMAS[MIX[i]], i + 1, len(cards))))
            jobs.append((str(f), str(f.with_suffix('.png'))))
        json.dump(jobs, open(out / 'jobs.json', 'w'))
        subprocess.run(['node', str(AQUI / 'shot.js'), str(out / 'jobs.json')], check=True)
        print(cod, len(cards), 'cards')
