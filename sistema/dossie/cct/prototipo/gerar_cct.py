"""Protótipo do layout 'Café com Tese Jurídica' (#001, texto da Amanda). Gera HTML de cada card e PNG 1080x1350.
Variante A: ameixa escuro (premium). Variante B: creme editorial. Uso: python3 gerar.py"""
import json, subprocess, pathlib, base64

AQUI = pathlib.Path(__file__).parent
FOTO = 'data:image/jpeg;base64,' + base64.b64encode((AQUI / 'foto_livros.jpg').read_bytes()).decode()
SIMB_B = SIMB_A = '<span style="font-size:30px">☕🥛</span>'

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;1,9..144,400&family=Inter:wght@400;500;700;800&display=swap" rel="stylesheet">'

TEMAS = {
 'A': dict(bg='linear-gradient(160deg,#4A1240 0%,#2E0A28 100%)', fg='#FAF3EE', mute='#D9C3D2', ouro='#C9A45C', caixa='rgba(255,255,255,.06)', linha='rgba(201,164,92,.55)', simb=SIMB_B),
 'R': dict(bg='#F3E6EC', fg='#2E0A28', mute='#6B4A62', ouro='#9A6B2C', caixa='rgba(255,255,255,.7)', linha='#C9A45C', simb=SIMB_A),
 'B': dict(bg='#FAF7F4', fg='#2E0A28', mute='#6B4A62', ouro='#A9853C', caixa='#F1E9E4', linha='#C9A45C', simb=SIMB_A),
}

AREA, NUM, VEICULO, SELO, CTA_LER = '', '', '', '', ''
OBRA = {}
MIME = {'png': 'image/png', 'jpg': 'image/jpeg', 'jpeg': 'image/jpeg', 'svg': 'image/svg+xml', 'webp': 'image/webp', 'avif': 'image/avif'}


def uri(p):
    f = AQUI / p
    return f'data:{MIME[f.suffix[1:].lower()]};base64,' + base64.b64encode(f.read_bytes()).decode()


def capa_obra():
    o = OBRA
    if o.get('recorte'):
        r = o['recorte']
        logo = f"<img src='{uri(o['logo'])}' style='height:{r.get('logo_h',70)}px;display:block;margin-bottom:26px'>" if o.get('logo') else ''
        return (f"<div style='background:#fff;color:#1a1a1a;border-radius:6px;padding:40px 38px;box-shadow:0 30px 60px rgba(0,0,0,.45);transform:rotate(1.5deg);width:440px'>"
                f"{logo}<div style='font-size:17px;letter-spacing:.14em;text-transform:uppercase;color:#888;margin-bottom:16px'>{r.get('secao','')}</div>"
                f"<div style='font-family:Fraunces,Georgia,serif;font-weight:600;font-size:{r.get('fs',38)}px;line-height:1.15'>{o['titulo']}</div>"
                f"<div style='font-size:21px;line-height:1.4;color:#555;margin-top:18px'>{r.get('sub','')}</div>"
                f"<div style='font-size:18px;color:#888;margin-top:22px;border-top:1px solid #ddd;padding-top:14px'>{r.get('linha','')}</div></div>")
    return f"<img src='{uri(o['capa'])}' style='width:{o.get('capa_w',400)}px;display:block;border-radius:4px;box-shadow:0 30px 60px rgba(0,0,0,.5)'>"



def selo_veiculo(t):
    for ext, mime in (('png', 'image/png'), ('svg', 'image/svg+xml'), ('jpg', 'image/jpeg')):
        f = AQUI / 'logos' / f"{VEICULO.lower()}.{ext}"
        if VEICULO and f.exists():
            src = f'data:{mime};base64,' + base64.b64encode(f.read_bytes()).decode()
            return (f"<div style='display:flex;flex-direction:column;gap:10px'><span style='font-size:20px;letter-spacing:.14em;color:{t['mute']};text-transform:uppercase'>Publicado na</span>"
                    f"<img src='{src}' style='height:96px;width:fit-content;border-radius:10px;display:block'></div>")
    return f"<span class='selo'>{SELO}</span>" if SELO else ''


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

.nums{{display:grid;grid-template-columns:1fr 1fr;gap:20px}} .num{{background:{t['caixa']};border-radius:18px;padding:24px}} .num strong{{display:block;font-family:Fraunces,serif;font-size:64px;line-height:1;color:{t['ouro']};margin-bottom:10px}} .num span{{font-size:24px;line-height:1.35}}
.alerta{{border:2px solid {t['ouro']};border-radius:16px;padding:20px 26px;font-size:27px;line-height:1.4}}
.selo{{display:inline-block;background:{t['ouro']};color:#2E0A28;font-weight:800;font-size:23px;letter-spacing:.06em;padding:10px 20px;border-radius:8px;text-transform:uppercase}}
.cta li{{list-style:none;font-size:31px;margin:16px 0}}
"""


def card(c, t, i, n):
    pe = f"<div class='pe'><div class='m'>{t['simb']}<span>Café com Tese Jurídica da Profa. Amanda Athayde</span></div><span>{i}/{n}</span></div>"
    top = f"<div class='top'><span>{AREA}</span><span class='n'>{OBRA.get('tipo','').upper()} · {NUM}</span></div>"
    if c['tipo'] == 'capa':
        logo_v = f"<img src='{uri(OBRA['logo'])}' style='height:54px;display:block;background:#fff;padding:8px 14px;border-radius:8px'>" if OBRA.get('logo') and not OBRA.get('recorte') else ''
        PAL = {'roxo': dict(bg='linear-gradient(160deg,#4A1240 0%,#2E0A28 100%)', tx='#FAF3EE', ac='#C9A45C', mu='#D9C3D2', bd='rgba(201,164,92,.55)'),
               'branco': dict(bg='linear-gradient(160deg,#FFFFFF 0%,#FAF7F4 100%)', tx='#2E0A28', ac='#4A1240', mu='#7A5A70', bd='rgba(74,18,64,.35)'),
               'rosa': dict(bg='linear-gradient(160deg,#F7ECF1 0%,#EBD6E0 100%)', tx='#2E0A28', ac='#8A2E6E', mu='#6E4A63', bd='rgba(74,18,64,.35)')}
        P = PAL[OBRA.get('fundo','roxo')]
        corpo = f"""<div style='position:absolute;inset:0;background:{P["bg"]}'></div>
<div style='position:absolute;top:110px;right:30px;width:500px;bottom:130px;display:flex;align-items:center;justify-content:center'><div style='position:relative'>{capa_obra()}<div style='position:absolute;bottom:-60px;right:-36px;width:160px;height:160px;border-radius:50%;background:url({FOTO}) 50% 25%/cover;border:5px solid #C9A45C;box-shadow:0 10px 30px rgba(0,0,0,.45)'></div></div></div>
<div style='position:absolute;top:110px;left:72px;width:470px;bottom:130px;display:flex;flex-direction:column;justify-content:center;gap:28px;color:{P["tx"]}'>
<div style='font-family:Fraunces,serif;font-weight:600;font-size:30px;color:{P["ac"]}'>☕🥛 Café com Tese Jurídica</div>
<div><span class='selo'>{OBRA['tipo']}</span></div>
<h1 style='font-size:{OBRA.get("fs_h1",54)}px;line-height:1.12'>{c['titulo']}</h1>
<div style='border-left:5px solid {P["ac"]};padding-left:20px'><div style='font-size:18px;letter-spacing:.14em;text-transform:uppercase;color:{P["mu"]};margin-bottom:8px'>{OBRA.get('rotulo','Título do trabalho')}</div>
<div style='font-family:Fraunces,serif;font-style:italic;font-size:{OBRA.get('fs_titulo',25)}px;line-height:1.3'>{OBRA['titulo']}</div>
<div style='font-size:19px;color:{P["mu"]};margin-top:8px'>{OBRA.get('linha','')}</div></div>{logo_v}</div>"""
        top = f"<div class='top' style='color:{P["ac"]}'><span>{AREA}</span><span class='n'>{NUM}</span></div>"
        pe = f"<div class='pe' style='color:{P["mu"]};border-color:{P["bd"]}'><span>Profa. Amanda Athayde · arraste para o lado →</span><span>{i}/{n}</span></div>"
    elif c['tipo'] == 'cta':
        mini = f"<img src='{uri(OBRA['capa'])}' style='width:150px;border-radius:3px;box-shadow:0 10px 24px rgba(0,0,0,.35)'>" if OBRA.get('capa') else (f"<img src='{uri(OBRA['logo'])}' style='width:170px;background:#fff;padding:10px;border-radius:8px'>" if OBRA.get('logo') else '')
        corpo = f"""<div class='conteudo cta'><div class='rot'>Quer aprofundar esse tema?</div>
<h2>☕🥛 Café com Tese Jurídica da Profa. Amanda Athayde</h2><div style='display:flex;gap:28px;align-items:center'>{mini}<p class='ref' style='font-size:24px;line-height:1.5'>{c['ref_bib']}</p></div>
<ul><li>📖 {CTA_LER}</li><li>📲 Envie para quem precisa saber sobre esse tema hoje.</li><li>🔖 Salve para consultar quando precisar.</li></ul>
<p style='font-size:25px;color:inherit;opacity:.85'>Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista no Pinheiro Neto Advogados. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.</p></div>"""
    else:
        h = [f"<div class='rot'>{c['rot']}</div>", f"<h2>{c['titulo']}</h2>"]
        if c.get('citacao'): h.append(f"<div class='cit'>{c['citacao']}”</div>")
        if c.get('corpo'): h.append(f"<p>{c['corpo']}</p>")
        if c.get('diagrama') == 'mono':
            h.append("<div class='mono'><div><b>Monopólio</b><div class='dots'>● → ○○○○</div><span>um vendedor, muitos compradores</span></div><div><b>Monopsônio</b><div class='dots'>○○○○ → ●</div><span>muitos vendedores, um comprador</span></div></div>")
        if c.get('diagrama') == 'duas':
            col = lambda x: f"<div class='col'><h3>{x[0]}</h3><ul>{''.join(f'<li>{y}</li>' for y in x[1])}</ul></div>"
            h.append(f"<div class='duas'>{col(c['col1'])}{col(c['col2'])}</div>")
        if c.get('nums'): h.append("<div class='nums'>" + ''.join(f"<div class='num'><strong>{a}</strong><span>{b}</span></div>" for a, b in c['nums']) + "</div>")
        if c.get('alerta'): h.append(f"<div class='alerta'>{c['alerta']}</div>")
        if c.get('linha_tempo'): h.append("<div class='lt'>" + ''.join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in c['linha_tempo']) + "</div>")
        for k, v in c.get('lista', []): h.append(f"<div class='item'><span class='k'>{k}</span><p>{v}</p></div>")
        if c.get('nota'): h.append(f"<p class='nota'>{c['nota']}</p>")
        h.append(f"<div class='ref'>{c.get('ref','')}</div>")
        corpo = "<div class='conteudo'>" + ''.join(h) + "</div>"
    return f"<!doctype html><html><head><meta charset='utf-8'>{FONTS}<style>{css(t)}</style></head><body>{top}{corpo}{pe}</body></html>"


if __name__ == '__main__':
    import sys
    for arq in sys.argv[1:]:
        d = json.load(open(arq))
        AREA, NUM, VEICULO, SELO, CTA_LER = d['area'], d['num'], d.get('veiculo', ''), d.get('selo', ''), d['cta_ler']
        OBRA = d['obra']
        CARDS = d['cards']; cod = 'CCT' + NUM.strip('#')
        out = AQUI / f'out_{cod}'; out.mkdir(exist_ok=True); jobs = []
        MIX = ['B', 'A', 'R'] * 4
        for i, c in enumerate(CARDS):
            f = out / f'{cod}_{i+1:02d}.html'; f.write_text(card(c, TEMAS[MIX[i]], i + 1, len(CARDS)))
            jobs.append((str(f), str(f.with_suffix('.png'))))
        json.dump(jobs, open(out / 'jobs.json', 'w'))
        subprocess.run(['node', str(AQUI / 'shot.js'), str(out / 'jobs.json')], check=True)
