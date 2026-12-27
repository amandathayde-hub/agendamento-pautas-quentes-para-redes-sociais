import pathlib
BG='#0F3B44'; FG='#F4F1EA'; MUTE='#A9C2C4'; BAR='#6FA8B0'; HI='#E8C47A'; LINE='rgba(244,241,234,.18)'
def page(title, sub, body, fonte, n):
    return f"""<html><head><meta charset='utf-8'><link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@600&family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{BG};color:{FG};font-family:Inter,sans-serif;position:relative}}
.top{{position:absolute;top:56px;left:72px;right:72px;display:flex;justify-content:space-between;font-weight:700;letter-spacing:.18em;font-size:22px;color:{HI}}}
h1{{font-family:Fraunces,serif;font-size:58px;line-height:1.1;position:absolute;top:140px;left:72px;right:72px}}
.sub{{position:absolute;top:300px;left:72px;right:72px;font-size:28px;color:{MUTE};line-height:1.35}}
.pe{{position:absolute;bottom:48px;left:72px;right:72px;font-size:20px;color:{MUTE};border-top:1.5px solid {LINE};padding-top:20px}}</style></head>
<body><div class='top'><span>DEFESA COMERCIAL · 2025</span><span>{n}</span></div><h1>{title}</h1><div class='sub'>{sub}</div>{body}<div class='pe'>{fonte}</div></body></html>"""
# card 1: measures applied per year
data=[(2020,18),(2021,39),(2022,23),(2023,18),(2024,14),(2025,46)]
W,H,x0,y0=936,620,72,1100; mx=50; bw=110; gap=(W-bw*len(data))/(len(data)-1)
svg=[f"<svg width='1080' height='1350' style='position:absolute;top:0;left:0'>"]
for g in (0,10,20,30,40,50):
    y=y0-g/mx*H; svg.append(f"<line x1='{x0}' x2='{x0+W}' y1='{y}' y2='{y}' stroke='{LINE}' stroke-width='1'/><text x='{x0-12}' y='{y+7}' fill='{MUTE}' font-size='20' text-anchor='end'>{g}</text>")
for i,(a,v) in enumerate(data):
    x=x0+i*(bw+gap); h=v/mx*H; c=HI if a==2025 else BAR
    svg.append(f"<path d='M{x},{y0} V{y0-h+4} Q{x},{y0-h} {x+4},{y0-h} H{x+bw-4} Q{x+bw},{y0-h} {x+bw},{y0-h+4} V{y0} Z' fill='{c}'/>")
    svg.append(f"<text x='{x+bw/2}' y='{y0+38}' fill='{FG}' font-size='24' text-anchor='middle'>{a}</text>")
    if a in (2021,2025): svg.append(f"<text x='{x+bw/2}' y='{y0-h-16}' fill='{FG}' font-size='{40 if a==2025 else 26}' font-weight='800' text-anchor='middle'>{v}</text>")
svg.append("</svg>")
pathlib.Path('decom_c1.html').write_text(page('46 medidas definitivas em 2025','O maior número anual da série iniciada em 1988. O recorde anterior era 43, em 2013.',''.join(svg),'Fonte: Relatório DECOM nº 29 – 2025, Tabela 5 (dumping, subsídios e salvaguardas; originais e prorrogações).','2/6'))
# card 2: stock in force by origin
orig=[('China',54),('EUA',13),('Índia',8),('Tailândia',7),('Taipé Chinês',7),('Demais 28 origens',61)]
svg=["<svg width='1080' height='1350' style='position:absolute;top:0;left:0'>"]
top=470; rh=92; lx=330; maxw=640
for i,(o,v) in enumerate(orig):
    y=top+i*(rh+20); w=v/61*maxw if o!='China' else 54/61*maxw
    c=HI if o=='China' else (MUTE if o.startswith('Demais') else BAR)
    svg.append(f"<text x='{lx-20}' y='{y+rh/2+9}' fill='{FG}' font-size='28' text-anchor='end'>{o}</text>")
    svg.append(f"<path d='M{lx},{y} H{lx+w-4} Q{lx+w},{y} {lx+w},{y+4} V{y+rh-4} Q{lx+w},{y+rh} {lx+w-4},{y+rh} H{lx} Z' fill='{c}'/>")
    svg.append(f"<text x='{lx+w+16}' y='{y+rh/2+11}' fill='{FG}' font-size='32' font-weight='800'>{v}</text>")
svg.append("</svg>")
pathlib.Path('decom_c2.html').write_text(page('150 medidas em vigor; 54 contra a China','Medidas antidumping e compensatórias em vigor em 31/12/2025, por origem.',''.join(svg),'Fonte: Relatório DECOM nº 29 – 2025, Tabela 7. Não inclui as 9 extensões por anticircunvenção (Tabela 10).','3/6'))
