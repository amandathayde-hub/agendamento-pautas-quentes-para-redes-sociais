"""Gerador do Café com Tese SEM EMOJI e COM PALETA POR EDIÇÃO (a partir de 17/12/2026).
Mantém o layout aprovado (gerar_cct.py + gerar_cct_sem_emoji.py) e troca a família de cor ameixa/rosa
por uma paleta escolhida no JSON da edição: "paleta": "petroleo" (padrão: "ameixa").
Regra da Amanda: sempre variar as cores; duas peças seguidas do grid nunca com a mesma cor dominante.
Uso: python3 gerar_cct_paleta.py edicoes/CCT017.json [...]"""
import json, subprocess, pathlib, sys
import gerar_cct as G
import gerar_cct_sem_emoji as S  # zera os símbolos e oferece limpa()

AQUI = pathlib.Path(__file__).parent

# Ordem das chaves: escuro, mais escuro, tons claros (3), texto suave claro, textos suaves escuros (3), acento, dourado
BASE = ['#4A1240', '#2E0A28', '#F3E6EC', '#F7ECF1', '#EBD6E0', '#D9C3D2', '#6B4A62', '#7A5A70', '#6E4A63', '#8A2E6E', '#C9A45C']
PALETAS = {
    'ameixa':    BASE,
    'petroleo':  ['#0F4C5C', '#0A2F38', '#E2EFF1', '#E9F3F4', '#D3E6E9', '#BFD8DC', '#3F5F66', '#4A6A71', '#3F5F66', '#0F6E7E', '#E0B56A'],
    'terracota': ['#8A3B24', '#4E1F12', '#F6E8E1', '#F9EFEA', '#EED6CA', '#E8CFC2', '#6E4A3E', '#7A574A', '#6E4A3E', '#B4532F', '#E8C07A'],
    'marinho':   ['#1D3461', '#0F1D38', '#E5EAF4', '#EDF1F8', '#D3DCEC', '#C3CEE3', '#4A5670', '#56627C', '#4A5670', '#2E4F8F', '#E0B96A'],
    'oliva':     ['#46502A', '#262C16', '#EEF0E2', '#F3F5EA', '#DFE3C9', '#D3D8BC', '#555C40', '#626A4B', '#555C40', '#6B7A2E', '#D9B95B'],
    'vinho':     ['#7A1626', '#4A0B16', '#F6E4E7', '#F9ECEE', '#ECCDD3', '#E4C3C9', '#6E4248', '#7A5056', '#6E4248', '#A3243A', '#D9B36A'],
    'grafite':   ['#34343A', '#1C1C20', '#ECECEE', '#F2F2F4', '#DCDCE0', '#CFCFD4', '#55555C', '#626268', '#55555C', '#B23A48', '#E5B94E'],
    'mostarda':  ['#6B5212', '#3E2F08', '#F8EFD6', '#FBF5E4', '#F0E0B4', '#E8D9A8', '#6B5A2E', '#776638', '#6B5A2E', '#A07A12', '#F2C94C'],
}


def rgb(h):
    h = h.lstrip('#'); return ','.join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


def aplica(html, nome):
    alvo = PALETAS[nome]
    if alvo is BASE:
        return html
    # troca via marcadores para não haver substituição em cadeia
    for i, (a, b) in enumerate(zip(BASE, alvo)):
        html = html.replace(a, f'@@{i}@@').replace(a.lower(), f'@@{i}@@')
        html = html.replace(f'rgba({rgb(a)},', f'@@r{i}@@')
    for i, b in enumerate(alvo):
        html = html.replace(f'@@{i}@@', b).replace(f'@@r{i}@@', f'rgba({rgb(b)},')
    return html


if __name__ == '__main__':
    for arq in sys.argv[1:]:
        d = json.load(open(arq))
        G.AREA, G.NUM, G.VEICULO, G.SELO, G.CTA_LER = d['area'], d['num'], d.get('veiculo', ''), d.get('selo', ''), d['cta_ler']
        G.OBRA = d['obra']
        pal = d.get('paleta', 'ameixa')
        cards = d['cards']; cod = 'CCT' + G.NUM.strip('#')
        out = AQUI / f'out_{cod}'; out.mkdir(exist_ok=True); jobs = []
        MIX = ['B', 'A', 'R'] * 4
        for i, c in enumerate(cards):
            f = out / f'{cod}_{i+1:02d}.html'
            f.write_text(aplica(S.limpa(G.card(c, G.TEMAS[MIX[i]], i + 1, len(cards))), pal))
            jobs.append((str(f), str(f.with_suffix('.png'))))
        json.dump(jobs, open(out / 'jobs.json', 'w'))
        subprocess.run(['node', str(AQUI / 'shot.js'), str(out / 'jobs.json')], check=True)
        print(cod, pal, len(cards), 'cards')
