"""Protótipo do layout 'Café com Tese Jurídica' (#001, texto da Amanda). Gera HTML de cada card e PNG 1080x1350.
Variante A: ameixa escuro (premium). Variante B: creme editorial. Uso: python3 gerar.py"""
import json, subprocess, pathlib, base64

AQUI = pathlib.Path(__file__).parent
FOTO = 'data:image/jpeg;base64,' + base64.b64encode((AQUI / 'foto_livros.jpg').read_bytes()).decode()
SIMB_B = (AQUI / 'simbolo_branco.svg').read_text().replace('#FFFFFF', '#C9A45C')
SIMB_A = (AQUI / 'simbolo_ameixa.svg').read_text()

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;1,9..144,400&family=Inter:wght@400;500;700;800&display=swap" rel="stylesheet">'

TEMAS = {
 'A': dict(bg='linear-gradient(160deg,#4A1240 0%,#2E0A28 100%)', fg='#FAF3EE', mute='#D9C3D2', ouro='#C9A45C', caixa='rgba(255,255,255,.06)', linha='rgba(201,164,92,.55)', simb=SIMB_B),
 'R': dict(bg='#F3E6EC', fg='#2E0A28', mute='#6B4A62', ouro='#9A6B2C', caixa='rgba(255,255,255,.7)', linha='#C9A45C', simb=SIMB_A),
 'B': dict(bg='#FAF7F4', fg='#2E0A28', mute='#6B4A62', ouro='#A9853C', caixa='#F1E9E4', linha='#C9A45C', simb=SIMB_A),
}

AREA, NUM = 'DIREITO CONCORRENCIAL', '#001'
VEICULO = 'Concurrences'   # Amanda 04/12: sempre que possível, logo do local de publicação


def selo_veiculo(t):
    """Logo oficial do veículo se estiver em logos/<nome>.png|svg; senão, selo em texto."""
    for ext, mime in (('png', 'image/png'), ('svg', 'image/svg+xml'), ('jpg', 'image/jpeg')):
        f = AQUI / 'logos' / f"{VEICULO.lower()}.{ext}"
        if VEICULO and f.exists():
            src = f'data:{mime};base64,' + base64.b64encode(f.read_bytes()).decode()
            return (f"<div style='display:flex;flex-direction:column;gap:10px'><span style='font-size:20px;letter-spacing:.14em;color:{t['mute']};text-transform:uppercase'>Publicado na</span>"
                    f"<img src='{src}' style='height:96px;width:fit-content;border-radius:10px;display:block'></div>")
    return f"<span class='selo'>Publicado na {VEICULO}</span>" if VEICULO else ''
REF = 'ATHAYDE; BRAGA, 2026'

CARDS = [
 dict(tipo='capa', titulo='Comprar talentos, não empresas: contratar profissionais pode configurar um ato de concentração?', selo='Novo artigo publicado na Concurrences'),
 dict(tipo='texto', rot='O objeto do artigo', titulo='Acqui-hiring: quando o principal ativo de uma empresa é seu capital humano',
      corpo='No artigo publicado na revista internacional <i>Concurrences</i>, em coautoria com Julia Braga, investigamos os desafios concorrenciais de operações cujo principal objetivo é incorporar capital humano especializado.',
      lista=[('01', 'Em que medida operações de acqui-hiring podem ser equiparadas às chamadas <i>killer acquisitions</i>?'),
             ('02', 'A contratação simultânea de profissionais estratégicos de um concorrente pode produzir efeitos equivalentes à aquisição da própria empresa?')],
      ref=f'{REF}, §§ 4–6.'),
 dict(tipo='tese', rot='1ª tese', titulo='Do poder de monopólio ao poder de monopsônio',
      citacao='Como as empresas adquirem trabalho como um insumo essencial, o referencial econômico aplicável desloca-se da análise tradicional de monopólio para a análise de monopsônio.',
      ref=f'{REF}, § 10, tradução livre.', diagrama='mono'),
 dict(tipo='tese', rot='2ª tese', titulo='Acqui-hiring: riscos e eficiências',
      citacao='As operações de acqui-hiring podem, portanto, suscitar preocupações concorrenciais comparáveis àquelas associadas às killer acquisitions.',
      ref=f'{REF}, § 9, tradução livre.', diagrama='duas',
      col1=('Riscos', ['Eliminação de concorrentes nascentes', 'Reforço do poder de monopsônio', 'Barreiras à entrada', 'Fechamento do acesso a talentos']),
      col2=('Eficiências', ['Aceleração da inovação', 'Incentivo ao empreendedorismo', 'Saídas eficientes de investimento', 'Mobilidade do capital humano'])),
 dict(tipo='tese', rot='3ª tese', titulo='Reverse acqui-hiring: uma aquisição sem aquisição societária?',
      citacao='A questão relevante não é a forma jurídica da operação, mas se a concentração do poder de contratação e do controle sobre capital humano estratégico produz efeitos comparáveis aos de uma fusão.',
      ref=f'{REF}, § 16, tradução livre.',
      corpo='Contratar fundadores ou equipes estratégicas, somado ao licenciamento de propriedade intelectual, pode ter efeitos semelhantes aos de uma aquisição.'),
 dict(tipo='texto', rot='A experiência brasileira', titulo='O que os precedentes do CADE nos ensinam?',
      corpo='Em maio de 2026, o Tribunal do CADE examinou quatro operações de tecnologia e IA que não preenchiam os critérios de faturamento para notificação obrigatória.<br><br>O caso <b>Microsoft/Inflection AI</b> reconheceu que a transferência de profissionais estratégicos, com licenciamento de PI, pode configurar aquisição de ativos. A operação foi aprovada sem restrições em 15 de julho de 2026.',
      ref=f'{REF}, §§ 24–38 e Tabela 1.', linha_tempo=[('mai/2026', 'Tribunal examina 4 operações'), ('15/07/2026', 'Aprovação sem restrições')]),
 dict(tipo='texto', rot='Repercussões práticas', titulo='Três caminhos para a análise concorrencial',
      lista=[('01', '<b>Controle ordinário de estruturas</b>: quando há ato de concentração e os critérios legais de notificação são preenchidos.'),
             ('02', '<b>Poder de call-in</b>: o CADE pode requerer a submissão de operações abaixo dos critérios (art. 88, § 7º, Lei 12.529/2011).'),
             ('03', '<b>Controle de condutas</b>: práticas de contratação usadas para elevar barreiras ou fechar mercado.')],
      nota='Contratar profissionais, por si só, não é prática anticoncorrencial.', ref=f'{REF}, §§ 39–43.'),
 dict(tipo='tese', rot='Conclusões', titulo='A substância econômica deve prevalecer sobre a forma jurídica',
      citacao='A análise do acqui-hiring evidencia a necessidade de uma abordagem concorrencial que privilegie a substância em detrimento da forma.',
      ref=f'{REF}, § 44, tradução livre.',
      lista=[('·', 'Incorporar os efeitos sobre os mercados de trabalho.'), ('·', 'Sem aquisição societária não significa sem controle de estruturas.'),
             ('·', 'Call-in calibrado e fundamentado.'), ('·', 'Não desestimular mobilidade e inovação.')]),
 dict(tipo='cta', ref_bib='ATHAYDE, Amanda; BRAGA, Julia. Brazil: Buying brains, not businesses – Brazilian antitrust challenges in the age of acqui-hiring. <i>Concurrences</i>, n. 12-2026, art. 140911, p. 1–10, 1 dez. 2026.'),
]


def css(t):
    return f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px}}
body{{background:{t['bg']};color:{t['fg']};font-family:Inter,Archivo,sans-serif;position:relative;overflow:hidden}}
.top{{position:absolute;top:56px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;font-weight:700;letter-spacing:.18em;font-size:22px;color:{t['ouro']}}}
.top .n{{border:2px solid {t['ouro']};padding:6px 14px;border-radius:40px;letter-spacing:.08em}}
.pe{{position:absolute;bottom:48px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;font-size:21px;color:{t['mute']};border-top:1.5px solid {t['linha']};padding-top:22px}}
.pe .m{{display:flex;align-items:center;gap:14px}} .pe svg{{width:44px;height:44px}}
.conteudo{{position:absolute;top:150px;left:72px;right:72px;bottom:150px;display:flex;flex-direction:column;justify-content:center;gap:30px}}
.rot{{font-size:24px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:{t['ouro']}}}
h1{{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:58px;line-height:1.12}}
h2{{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:50px;line-height:1.15}}
p{{font-size:31px;line-height:1.45}}
.cit{{font-family:Fraunces,Georgia,serif;font-style:italic;font-size:37px;line-height:1.4;border-left:6px solid {t['ouro']};padding:6px 0 6px 34px}}
.cit::before{{content:'“';font-size:120px;line-height:0;vertical-align:-48px;color:{t['ouro']};margin-right:6px;font-style:normal}}
.ref{{font-size:21px;color:{t['mute']};letter-spacing:.02em}}
.item{{display:flex;gap:24px;align-items:flex-start;background:{t['caixa']};padding:24px 28px;border-radius:18px}}
.item .k{{font-family:Fraunces,serif;font-size:44px;color:{t['ouro']};font-weight:600;min-width:54px;line-height:1}}
.item p{{font-size:28px}}
.duas{{display:grid;grid-template-columns:1fr 1fr;gap:22px}}
.col{{background:{t['caixa']};border-radius:18px;padding:26px}} .col h3{{font-size:25px;letter-spacing:.12em;text-transform:uppercase;color:{t['ouro']};margin-bottom:14px}}
.col li{{font-size:25px;line-height:1.35;margin:0 0 12px 26px}}
.mono{{display:grid;grid-template-columns:1fr 1fr;gap:22px}} .mono div{{background:{t['caixa']};border-radius:18px;padding:24px;text-align:center}}
.mono b{{display:block;font-family:Fraunces,serif;font-size:36px;color:{t['ouro']};margin-bottom:12px}} .mono .dots{{font-size:40px;letter-spacing:6px;margin:8px 0}} .mono span{{font-size:23px;color:{t['mute']}}}
.lt{{display:flex;gap:0;margin-top:6px}} .lt div{{flex:1;border-top:4px solid {t['ouro']};padding-top:16px;position:relative}}
.lt div::before{{content:'';position:absolute;top:-13px;left:0;width:22px;height:22px;border-radius:50%;background:{t['ouro']}}}
.lt b{{font-size:26px;color:{t['ouro']}}} .lt span{{display:block;font-size:24px;margin-top:6px}}
.nota{{font-size:27px;font-style:italic;color:{t['mute']}}}
.capa .marca{{font-family:Fraunces,serif;font-size:46px;font-weight:600}} .capa .slogan{{font-size:26px;color:{t['mute']};line-height:1.4}}
.capa .foto{{width:290px;height:290px;border-radius:50%;background:url({FOTO}) center/cover;border:5px solid {t['ouro']}}}
.capa .ph{{font-size:19px;color:{t['mute']};margin-top:10px}}
.selo{{display:inline-block;background:{t['ouro']};color:#2E0A28;font-weight:800;font-size:23px;letter-spacing:.06em;padding:10px 20px;border-radius:8px;text-transform:uppercase}}
.cta li{{list-style:none;font-size:31px;margin:16px 0}}
"""


def card(c, t, i, n):
    pe = f"<div class='pe'><div class='m'>{t['simb']}<span>Café com Tese Jurídica da Profa. Amanda Athayde</span></div><span>{i}/{n}</span></div>"
    top = f"<div class='top'><span>{AREA}</span><span class='n'>{NUM}</span></div>"
    if c['tipo'] == 'capa':
        corpo = f"""<div style='position:absolute;top:0;right:0;width:520px;height:1350px;background:url({FOTO}) 50% 30%/cover'></div>
<div style='position:absolute;top:0;right:520px;width:8px;height:1350px;background:{t['ouro']}'></div>
<div style='position:absolute;top:150px;left:64px;width:440px;bottom:150px;display:flex;flex-direction:column;justify-content:space-between'>
<div class='marca' style='font-family:Fraunces,serif;font-weight:600;font-size:40px;line-height:1.18;color:{t['fg']}'>☕🥛 Café com Tese Jurídica da Profa. Amanda Athayde</div>
<div style='width:80px;height:4px;background:{t['ouro']}'></div>
<h1 style='font-size:50px'>{c['titulo']}</h1>
<div>{selo_veiculo(t)}</div>
<div class='slogan' style='font-size:23px;color:{t['mute']};line-height:1.4'>Uma dose diária da minha produção jurídica acadêmica aplicada à prática empresarial.</div></div>"""
        top = f"<div class='top' style='right:584px'><span>{AREA}</span><span class='n'>{NUM}</span></div>"
        pe = f"<div class='pe' style='right:584px'><div class='m'>{t['simb']}</div><span>{i}/{n}</span></div>"
    elif c['tipo'] == 'cta':
        corpo = f"""<div class='conteudo cta'><div class='rot'>Quer aprofundar esse tema?</div>
<h2>☕🥛 Café com Tese Jurídica da Profa. Amanda Athayde</h2><p class='ref' style='font-size:24px;line-height:1.5'>{c['ref_bib']}</p>
<ul><li>📖 Leia a íntegra no meu site, na aba <b>Autora</b>.</li><li>📲 Envie para quem precisa saber sobre esse tema hoje.</li><li>🔖 Salve para consultar quando precisar.</li></ul>
<p style='font-size:25px;color:inherit;opacity:.85'>Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.</p></div>"""
    else:
        h = [f"<div class='rot'>{c['rot']}</div>", f"<h2>{c['titulo']}</h2>"]
        if c.get('citacao'): h.append(f"<div class='cit'>{c['citacao']}”</div>")
        if c.get('corpo'): h.append(f"<p>{c['corpo']}</p>")
        if c.get('diagrama') == 'mono':
            h.append("<div class='mono'><div><b>Monopólio</b><div class='dots'>● → ○○○○</div><span>um vendedor, muitos compradores</span></div><div><b>Monopsônio</b><div class='dots'>○○○○ → ●</div><span>muitos vendedores, um comprador</span></div></div>")
        if c.get('diagrama') == 'duas':
            col = lambda x: f"<div class='col'><h3>{x[0]}</h3><ul>{''.join(f'<li>{y}</li>' for y in x[1])}</ul></div>"
            h.append(f"<div class='duas'>{col(c['col1'])}{col(c['col2'])}</div>")
        if c.get('linha_tempo'): h.append("<div class='lt'>" + ''.join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in c['linha_tempo']) + "</div>")
        for k, v in c.get('lista', []): h.append(f"<div class='item'><span class='k'>{k}</span><p>{v}</p></div>")
        if c.get('nota'): h.append(f"<p class='nota'>{c['nota']}</p>")
        h.append(f"<div class='ref'>{c['ref']}</div>")
        corpo = "<div class='conteudo'>" + ''.join(h) + "</div>"
    return f"<!doctype html><html><head><meta charset='utf-8'>{FONTS}<style>{css(t)}</style></head><body>{top}{corpo}{pe}</body></html>"


if __name__ == '__main__':
    out = AQUI / 'out_001'; out.mkdir(exist_ok=True)
    jobs = []
    MIX = ['B', 'A', 'R', 'B', 'A', 'R', 'B', 'A', 'R']   # alterna creme, ameixa e rosado
    for i, v in enumerate(MIX):
        f = out / f'CCT001_{i+1:02d}.html'; f.write_text(card(CARDS[i], TEMAS[v], i + 1, len(CARDS)))
        jobs.append((str(f), str(f.with_suffix('.png'))))
    json.dump(jobs, open(out / 'jobs.json', 'w'))
    subprocess.run(['node', str(AQUI / 'shot.js'), str(out / 'jobs.json')], check=True)
