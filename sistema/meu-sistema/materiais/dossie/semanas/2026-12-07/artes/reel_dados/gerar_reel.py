import json, subprocess, pathlib
AQUI = pathlib.Path(__file__).parent
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;1,9..144,400&family=Inter:wght@400;500;700;800&display=swap" rel="stylesheet">'
CSS = """*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px}
body{background:linear-gradient(165deg,#4A1240 0%,#2E0A28 100%);color:#FAF3EE;font-family:Inter,sans-serif;position:relative;overflow:hidden}
.top{position:absolute;top:150px;left:90px;right:90px;display:flex;justify-content:space-between;font-weight:700;letter-spacing:.18em;font-size:26px;color:#C9A45C}
.c{position:absolute;top:330px;left:90px;right:90px;bottom:420px;display:flex;flex-direction:column;justify-content:center;gap:44px}
.rot{font-size:30px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#C9A45C}
h1{font-family:Fraunces,serif;font-weight:600;font-size:84px;line-height:1.1} h2{font-family:Fraunces,serif;font-weight:600;font-size:68px;line-height:1.12}
p{font-size:40px;line-height:1.45} b{color:#C9A45C}
.big{font-family:Fraunces,serif;font-size:200px;line-height:1;color:#C9A45C;font-weight:600}
.box{background:rgba(255,255,255,.07);border-radius:24px;padding:34px 38px}
.it{display:flex;gap:26px;background:rgba(255,255,255,.07);border-radius:20px;padding:26px 32px;font-size:36px;line-height:1.35}
.it span{font-family:Fraunces,serif;color:#C9A45C;font-size:44px;min-width:50px}
.ref{font-size:26px;color:#D9C3D2}
.pe{position:absolute;bottom:300px;left:90px;right:90px;font-size:26px;color:#D9C3D2;border-top:1.5px solid rgba(201,164,92,.55);padding-top:24px}"""
TOP = "<div class='top'><span>DIREITO CONCORRENCIAL</span><span>CADE EM DADOS</span></div>"
PE = "<div class='pe'>Profa. Amanda Athayde · @direitoempresarialcafecomleite</div>"
REF = "<div class='ref'>ATHAYDE; ANDRADE. In: <i>Intervenções Antitruste</i>. IBRAC, 2026, p. 23–29.</div>"

def grafico():
    pts = [(2022, 15.8, '15,8%', '3 de 19'), (2023, 40, '40%', '2 de 5'), (2024, 40, '40%', '2 de 5'), (2025, 60, '60%', '6 de 10')]
    W, H, x0, y0 = 900, 620, 140, 560
    xy = [(x0 + i * 205, y0 - v * 8) for i, (_, v, _, _) in enumerate(pts)]
    s = f"<svg width='{W}' height='{H}' viewBox='0 0 {W} {H}'><line x1='40' y1='{y0}' x2='{W-20}' y2='{y0}' stroke='rgba(201,164,92,.5)' stroke-width='2'/>"
    s += "<polyline fill='none' stroke='#C9A45C' stroke-width='8' stroke-linecap='round' stroke-linejoin='round' points='" + ' '.join(f'{x},{y}' for x, y in xy) + "'/>"
    for (a, v, lab, n), (x, y) in zip(pts, xy):
        s += f"<circle cx='{x}' cy='{y}' r='16' fill='#C9A45C'/><text x='{x}' y='{y-40}' fill='#FAF3EE' font-family='Fraunces' font-size='48' font-weight='600' text-anchor='middle'>{lab}</text>"
        s += f"<text x='{x}' y='{y0+50}' fill='#D9C3D2' font-family='Inter' font-size='26' text-anchor='middle'>{a} · {n}</text>"
    return s + "</svg>"

TELAS = [
 "<div class='rot'>Do “não” ao “sim” no Cade</div><h1>Em 2022, o Cade dizia “não” a quase todo pedido de medida preventiva.</h1><p>Em 2025, passou a dizer <b>“sim”</b> na maioria.</p>",
 "<div class='rot'>O que é</div><h2>Medida preventiva</h2><p>Ordem para <b>parar a conduta</b> antes do fim da investigação (art. 84 da Lei 12.529/2011).</p><div class='box'><p>Exige <b>probabilidade do direito</b> e <b>risco da demora</b>.</p></div>",
 "<div class='rot'>A base</div><div class='big'>39</div><h2>decisões da Superintendência-Geral do Cade, de 2022 a 2025</h2>" + REF,
 "<div class='rot'>O retrato geral</div><div class='box'><div class='big' style='font-size:150px'>26</div><p>indeferidas · <b>66,7%</b></p></div><div class='box'><div class='big' style='font-size:150px'>13</div><p>deferidas · <b>33,3%</b></p></div>",
 "<div class='rot'>A virada</div><h2>Taxa de deferimento por ano</h2>" + grafico() + REF,
 "<div class='rot'>Por quê? 5 hipóteses do artigo</div>" + ''.join(f"<div class='it'><span>{i+1}</span>{t}</div>" for i, t in enumerate(['Mudança no padrão de prova', 'Precedentes do Tribunal', 'Casos mais urgentes: mercados digitais, saúde suplementar, agronegócio', 'Fim do mandato na SG', 'Representações mais robustas'])),
 "<div class='rot'>Cautela</div><h2>Em 2025, foram só 10 decisões.</h2><p>Mudança estrutural ou oscilação?</p><div class='box'><p>Leia o artigo completo, com Ana Beatriz Andrade, no livro <b><i>Intervenções Antitruste</i></b> (IBRAC, 2026).</p></div><p style='font-size:32px'>🔖 Salve · 📲 Envie para quem atua no Cade</p>",
]
jobs = []
for i, t in enumerate(TELAS):
    f = AQUI / f'tela_{i+1}.html'
    f.write_text(f"<!doctype html><html><head><meta charset='utf-8'>{FONTS}<style>{CSS}</style></head><body>{TOP}<div class='c'>{t}</div>{PE}</body></html>")
    jobs.append((str(f), str(f.with_suffix('.png'))))
json.dump(jobs, open(AQUI / 'jobs.json', 'w'))
