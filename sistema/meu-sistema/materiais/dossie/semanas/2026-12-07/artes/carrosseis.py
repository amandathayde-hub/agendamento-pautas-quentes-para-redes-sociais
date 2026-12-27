"""Carrosséis da semana 07-13/12/2026. Layout da casa: roxo (ameixa), branco/creme e dourado.
Uso: python3 carrosseis.py [chave ...]   -> gera HTML + PNG 1080x1350 em out/<chave>/"""
import json, subprocess, pathlib, base64, sys

AQUI = pathlib.Path(__file__).parent
CCT = pathlib.Path('/home/user/sistema/dossie/cct/prototipo')
FOTO = 'data:image/jpeg;base64,' + base64.b64encode((CCT / 'foto_livros.jpg').read_bytes()).decode()
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;1,9..144,400&family=Inter:wght@400;500;700;800&display=swap" rel="stylesheet">'
BIO = 'Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.'

TEMAS = {
 'A': dict(bg='linear-gradient(160deg,#4A1240 0%,#2E0A28 100%)', fg='#FAF3EE', mute='#D9C3D2', ouro='#C9A45C', caixa='rgba(255,255,255,.07)', linha='rgba(201,164,92,.55)'),
 'R': dict(bg='#F3E6EC', fg='#2E0A28', mute='#6B4A62', ouro='#9A6B2C', caixa='rgba(255,255,255,.75)', linha='#C9A45C'),
 'B': dict(bg='#FAF7F4', fg='#2E0A28', mute='#6B4A62', ouro='#A9853C', caixa='#F1E9E4', linha='#C9A45C'),
}
AREAS = {'C': 'DIREITO CONCORRENCIAL', 'A': 'COMPLIANCE E ACORDOS', 'I': 'COMÉRCIO INTERNACIONAL', 'E': 'DIREITO EMPRESARIAL'}


def css(t):
    return f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px}}
body{{background:{t['bg']};color:{t['fg']};font-family:Inter,sans-serif;position:relative;overflow:hidden}}
.top{{position:absolute;top:56px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;font-weight:700;letter-spacing:.18em;font-size:22px;color:{t['ouro']}}}
.top .n{{border:2px solid {t['ouro']};padding:6px 16px;border-radius:40px;letter-spacing:.08em;font-size:20px}}
.pe{{position:absolute;bottom:48px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;font-size:21px;color:{t['mute']};border-top:1.5px solid {t['linha']};padding-top:22px}}
.conteudo{{position:absolute;top:150px;left:72px;right:72px;bottom:150px;display:flex;flex-direction:column;justify-content:center;gap:30px}}
.rot{{font-size:24px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:{t['ouro']}}}
h1{{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:66px;line-height:1.1}}
h2{{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:52px;line-height:1.14}}
p{{font-size:32px;line-height:1.45}} b{{color:{t['ouro']};font-weight:700}}
.cit{{font-family:Fraunces,Georgia,serif;font-style:italic;font-size:36px;line-height:1.4;border-left:6px solid {t['ouro']};padding:6px 0 6px 34px}}
.ref{{font-size:21px;color:{t['mute']};letter-spacing:.02em}}
.item{{display:flex;gap:24px;align-items:flex-start;background:{t['caixa']};padding:22px 28px;border-radius:18px}}
.item .k{{font-family:Fraunces,serif;font-size:42px;color:{t['ouro']};font-weight:600;min-width:54px;line-height:1}}
.item p{{font-size:28px}}
.nums{{display:grid;grid-template-columns:repeat(var(--c),1fr);gap:22px}}
.num{{background:{t['caixa']};border-radius:18px;padding:28px 24px}}
.num strong{{display:block;font-family:Fraunces,serif;font-size:76px;line-height:1;color:{t['ouro']};font-weight:600;margin-bottom:12px}}
.num span{{font-size:25px;line-height:1.35}}
.nota{{font-size:26px;font-style:italic;color:{t['mute']}}}
.alerta{{border:2px solid {t['ouro']};border-radius:16px;padding:20px 26px;font-size:27px;line-height:1.4}}
.cta li{{list-style:none;font-size:31px;margin:14px 0}}
"""


def card(c, t, i, n, meta):
    area = AREAS[meta['tema']]
    top = f"<div class='top'><span>{area}</span><span class='n'>{meta['selo']}</span></div>"
    pe = f"<div class='pe'><span>Profa. Amanda Athayde · @direitoempresarialcafecomleite</span><span>{i}/{n}</span></div>"
    if c['tipo'] == 'capa':
        corpo = f"""<div class='conteudo' style='justify-content:flex-end;padding-bottom:40px;gap:34px'>
<div style='width:200px;height:200px;border-radius:50%;background:url({FOTO}) 50% 22%/cover;border:5px solid {t['ouro']}'></div>
<h1>{c['titulo']}</h1><div style='width:90px;height:5px;background:{t['ouro']}'></div>
<p style='font-size:30px;color:{t['mute']}'>{c['sub']}</p>
<p style='font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:{t['ouro']};font-weight:700'>Arraste para o lado →</p></div>"""
    elif c['tipo'] == 'cta':
        curso = f"<p style='font-size:29px'>Para se aprofundar: <b>{c['curso']}</b>, no link da bio.</p>" if c.get('curso') else ''
        extra = ''.join(f"<p style='font-size:29px'>{x}</p>" for x in c.get('extra', []))
        corpo = f"""<div class='conteudo cta'><div class='rot'>Gostou?</div><h2>{c.get('titulo','Salve e compartilhe')}</h2>{extra}
<ul><li>🔖 Salve para consultar quando precisar.</li><li>📲 Envie para quem precisa saber disso hoje.</li><li>💬 Comente: {c['pergunta']}</li></ul>
{curso}<p style='font-size:24px;opacity:.85;border-top:1.5px solid {t['linha']};padding-top:22px'>{BIO}</p></div>"""
    else:
        h = [f"<div class='rot'>{c['rot']}</div>", f"<h2>{c['titulo']}</h2>"]
        for p in c.get('corpo', []): h.append(f"<p>{p}</p>")
        if c.get('cit'): h.append(f"<div class='cit'>“{c['cit']}”</div>")
        if c.get('nums'):
            h.append(f"<div class='nums' style='--c:{min(len(c['nums']),2)}'>" + ''.join(f"<div class='num'><strong>{a}</strong><span>{b}</span></div>" for a, b in c['nums']) + "</div>")
        for k, v in c.get('lista', []): h.append(f"<div class='item'><span class='k'>{k}</span><p>{v}</p></div>")
        if c.get('alerta'): h.append(f"<div class='alerta'>{c['alerta']}</div>")
        if c.get('nota'): h.append(f"<p class='nota'>{c['nota']}</p>")
        if c.get('ref'): h.append(f"<div class='ref'>{c['ref']}</div>")
        corpo = "<div class='conteudo'>" + ''.join(h) + "</div>"
    return f"<!doctype html><html><head><meta charset='utf-8'>{FONTS}<style>{css(t)}</style></head><body>{top}{corpo}{pe}</body></html>"


def gerar(chave):
    d = json.loads((AQUI / 'textos' / f'{chave}.json').read_text())
    out = AQUI / 'out' / chave; out.mkdir(parents=True, exist_ok=True)
    seq = ['A'] + ['B', 'R'] * 10
    cards = d['cards']; jobs = []
    for i, c in enumerate(cards):
        tema = 'A' if c['tipo'] in ('capa', 'cta') else seq[i]
        f = out / f"{chave}_{i+1:02d}.html"; f.write_text(card(c, TEMAS[tema], i + 1, len(cards), d))
        jobs.append((str(f), str(f.with_suffix('.png'))))
    json.dump(jobs, open(out / 'jobs.json', 'w'))
    subprocess.run(['node', str(CCT / 'shot.js'), str(out / 'jobs.json')], check=True)


if __name__ == '__main__':
    for k in sys.argv[1:] or [p.stem for p in (AQUI / 'textos').glob('*.json')]:
        gerar(k)
