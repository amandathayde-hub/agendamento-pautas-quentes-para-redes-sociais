"""Artes da série OCDE background papers (nov/2026).
Carrosséis 1080x1350, Reels em telas 1080x1920 e banner LinkedIn 1200x627.
Layout da casa (Fraunces + Inter, ouro), com a cor de capa do dia. Sem emojis, sem "comente".
Uso: python3 gerar.py [chave ...]"""
import json, subprocess, pathlib, base64, sys, re
from conteudo import CARROSSEIS, REELS, BANNERS

AQUI = pathlib.Path(__file__).parent
OUT = AQUI / 'out'
CCT = pathlib.Path('/home/user/sistema/dossie/cct/prototipo')
FOTO = 'data:image/jpeg;base64,' + base64.b64encode((CCT / 'foto_livros.jpg').read_bytes()).decode()
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;1,9..144,400&family=Inter:wght@400;500;700;800&display=swap" rel="stylesheet">'
BIO = 'Profa. Amanda Athayde · Professora de Direito (UnB), advogada e parecerista. Ex-CADE, MPF/CADE e DECOM/SECEX/MDIC.'
ASSIN = 'Profa. Amanda Athayde · @direitoempresarialcafecomleite'

# cor: (fundo escuro, ouro, texto sobre claro, tom claro)
CORES = {
 'petroleo':  ('linear-gradient(160deg,#0F4C5C 0%,#08303A 100%)', '#E9C46A', '#08303A', '#E4EFF1'),
 'terracota': ('linear-gradient(160deg,#9C4A2F 0%,#6B2E1B 100%)', '#F2D49B', '#5A2616', '#F6E8E1'),
 'verdeagua': ('linear-gradient(160deg,#2A8C82 0%,#1B6159 100%)', '#F3D8A0', '#12423D', '#E4F3F1'),
 'verde':     ('linear-gradient(160deg,#2F5D3A 0%,#1C3B24 100%)', '#E9C46A', '#1C3B24', '#E7F0E8'),
 'marinho':   ('linear-gradient(160deg,#1F3A68 0%,#122444 100%)', '#E9C46A', '#122444', '#E5EAF3'),
 'ameixa':    ('linear-gradient(160deg,#4A1240 0%,#2E0A28 100%)', '#C9A45C', '#2E0A28', '#F3E6EC'),
 'grafite':   ('linear-gradient(160deg,#3A3A42 0%,#232329 100%)', '#E9C46A', '#232329', '#ECECEE'),
 'vinho':     ('linear-gradient(160deg,#7A2333 0%,#4E1420 100%)', '#F2D49B', '#4E1420', '#F5E6E8'),
 'areia':     ('linear-gradient(160deg,#9A7B4F 0%,#6E5533 100%)', '#FBE6B8', '#4A3820', '#F7F0E3'),
 'mostarda':  ('linear-gradient(160deg,#B8892A 0%,#8A6418 100%)', '#FFF1C9', '#4A3608', '#FBF3DE'),
 'oceano':    ('linear-gradient(160deg,#1E6A8A 0%,#124A62 100%)', '#F2D49B', '#0F3D52', '#E3F0F5'),
}
OURO_ESCURO = '#8A6A28'

EMOJI = re.compile('[\U0001F300-\U0001FAFF☀-➿️]')


def checa(txt):
    if EMOJI.search(txt):
        raise SystemExit('EMOJI encontrado: ' + EMOJI.search(txt).group())


def temas(cor):
    bg, ouro, esc, claro = CORES[cor]
    return {
     'A': dict(bg=bg, fg='#FAF6EF', mute='rgba(250,246,239,.78)', ouro=ouro, caixa='rgba(255,255,255,.08)', linha='rgba(255,255,255,.28)'),
     'B': dict(bg='#FAF8F5', fg=esc, mute='#5C5C64', ouro=OURO_ESCURO, caixa=claro, linha='#C9A45C'),
     'R': dict(bg=claro, fg=esc, mute='#4F4F57', ouro=OURO_ESCURO, caixa='rgba(255,255,255,.8)', linha='#C9A45C'),
    }


def css(t):
    return f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px}}
body{{background:{t['bg']};color:{t['fg']};font-family:Inter,sans-serif;position:relative;overflow:hidden}}
.top{{position:absolute;top:56px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;font-weight:700;letter-spacing:.18em;font-size:22px;color:{t['ouro']}}}
.top .n{{border:2px solid {t['ouro']};padding:6px 16px;border-radius:40px;letter-spacing:.08em;font-size:20px}}
.pe{{position:absolute;bottom:48px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;font-size:21px;color:{t['mute']};border-top:1.5px solid {t['linha']};padding-top:22px}}
.conteudo{{position:absolute;top:140px;left:72px;right:72px;bottom:140px;display:flex;flex-direction:column;justify-content:center;gap:26px;overflow:hidden}}
.rot{{font-size:23px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:{t['ouro']}}}
h1{{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:64px;line-height:1.1}}
h2{{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:48px;line-height:1.14}}
p{{font-size:30px;line-height:1.42}} b{{color:{t['ouro']};font-weight:700}}
.cit{{font-family:Fraunces,Georgia,serif;font-style:italic;font-size:33px;line-height:1.38;border-left:6px solid {t['ouro']};padding:4px 0 4px 30px}}
.ref{{font-size:20px;color:{t['mute']};letter-spacing:.02em;line-height:1.4}}
.item{{display:flex;gap:22px;align-items:flex-start;background:{t['caixa']};padding:18px 26px;border-radius:16px}}
.item .k{{font-family:Fraunces,serif;font-size:36px;color:{t['ouro']};font-weight:600;min-width:46px;line-height:1.05;flex-shrink:0}}
.item p{{font-size:27px;line-height:1.38}}
.def{{background:{t['caixa']};padding:18px 26px;border-radius:16px}}
.def .t{{font-family:Fraunces,serif;font-size:32px;font-weight:600;color:{t['ouro']};margin-bottom:6px}}
.def p{{font-size:26px;line-height:1.38}}
.nums{{display:grid;grid-template-columns:repeat(var(--c),1fr);gap:20px}}
.num{{background:{t['caixa']};border-radius:16px;padding:24px 22px}}
.num strong{{display:block;font-family:Fraunces,serif;font-size:64px;line-height:1;color:{t['ouro']};font-weight:600;margin-bottom:10px}}
.num span{{font-size:24px;line-height:1.35}}
.nota{{font-size:25px;font-style:italic;color:{t['mute']}}}
.chat{{display:flex;flex-direction:column;gap:22px}}
.bq,.ba{{max-width:88%;padding:22px 28px;font-size:28px;line-height:1.4}}
.bq{{align-self:flex-start;background:{t['caixa']};border-radius:28px 28px 28px 6px;font-weight:600}}
.ba{{align-self:flex-end;border:2px solid {t['ouro']};border-radius:28px 28px 6px 28px}}
.bq small,.ba small{{display:block;font-size:19px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{t['ouro']};margin-bottom:8px}}
.alerta{{border:2px solid {t['ouro']};border-radius:16px;padding:18px 24px;font-size:26px;line-height:1.4}}
"""


PRINTS = AQUI.parent / 'prints'


def img64(nome):
    return 'data:image/png;base64,' + base64.b64encode((PRINTS / nome).read_bytes()).decode()


def caixa_img(nome, h=360, leg=''):
    lg = f"<div class='ref' style='margin-top:10px'>{leg}</div>" if leg else ''
    return (f"<div><div style='background:#fff;border-radius:14px;padding:16px;box-shadow:0 6px 24px rgba(0,0,0,.18)'>"
            f"<img src='{img64(nome)}' style='display:block;width:100%;max-height:{h}px;object-fit:contain'></div>{lg}</div>")


def bloco(c):
    h = []
    if c.get('img_topo'): h.append(caixa_img(*c['img_topo']))
    if c.get('fotos'):
        h.append("<div style='display:flex;gap:16px'>" + ''.join(f"<div style='flex:1;height:{c.get('fotos_h',260)}px;border-radius:16px;background:url(data:image/jpeg;base64,{base64.b64encode((PRINTS/n).read_bytes()).decode()}) 50% 50%/cover'></div>" for n in c['fotos']) + "</div>")
    if c.get('rot'): h.append(f"<div class='rot'>{c['rot']}</div>")
    if c.get('titulo'): h.append(f"<h2>{c['titulo']}</h2>")
    for p in c.get('corpo', []): h.append(f"<p>{p}</p>")
    if c.get('chat'):
        h.append("<div class='chat'>" + ''.join(f"<div class='{'bq' if l=='q' else 'ba'}'><small>{'Pergunta' if l=='q' else 'Resposta'}</small>{x}</div>" for l, x in c['chat']) + "</div>")
    if c.get('cit'): h.append(f"<div class='cit'>“{c['cit']}”</div>")
    if c.get('nums'):
        h.append(f"<div class='nums' style='--c:{min(len(c['nums']),2)}'>" + ''.join(f"<div class='num'><strong>{a}</strong><span>{b}</span></div>" for a, b in c['nums']) + "</div>")
    for k, v in c.get('defs', []): h.append(f"<div class='def'><div class='t'>{k}</div><p>{v}</p></div>")
    for k, v in c.get('lista', []): h.append(f"<div class='item'><span class='k'>{k}</span><p>{v}</p></div>")
    for p in c.get('corpo2', []): h.append(f"<p>{p}</p>")
    if c.get('alerta'): h.append(f"<div class='alerta'>{c['alerta']}</div>")
    if c.get('nota'): h.append(f"<p class='nota'>{c['nota']}</p>")
    if c.get('img'): h.append(caixa_img(*c['img']))
    if c.get('ref'): h.append(f"<div class='ref'>{c['ref']}</div>")
    return ''.join(h)


def card(c, t, i, n, meta):
    top = f"<div class='top'><span>{meta['area']}</span><span class='n'>{meta.get('selo','PAUTA DA SEMANA')}</span></div>"
    pe = f"<div class='pe'><span>{ASSIN}</span><span>{i}/{n}</span></div>"
    if c['tipo'] == 'capa':
        corpo = f"""<div class='conteudo' style='justify-content:flex-end;padding-bottom:30px;gap:32px'>
{(f"<div style='position:relative;margin-bottom:{c.get("doc_mb",70) if c.get("doc") else 0}px'><div style='height:{c.get("foto_h",560)}px;border-radius:24px;border:5px solid {t['ouro']};background:url(data:image/jpeg;base64,"+base64.b64encode((PRINTS/c['foto']).read_bytes()).decode()+f") 50% {c.get('foco','30%')}/cover'></div>"+(f"<div style='position:absolute;{c.get("doc_pos","right:26px;width:64%")};bottom:-{c.get("doc_mb",70)}px;background:#fff;border-radius:12px;padding:12px 14px;box-shadow:0 10px 30px rgba(0,0,0,.35)'><img src='{img64(c['doc'])}' style='display:block;width:100%'></div>" if c.get('doc') else '')+"</div>") if c.get('foto') else caixa_img(*c['img']) if c.get('img') else f"<div style='width:190px;height:190px;border-radius:50%;background:url({FOTO}) 50% 22%/cover;border:5px solid {t['ouro']}'></div>"}
<h1 style='font-size:{c.get("h1",64)}px'>{c['titulo']}</h1><div style='width:90px;height:5px;background:{t['ouro']}'></div>
<p style='font-size:30px;color:{t['mute']}'>{c['sub']}</p>
<p style='font-size:23px;letter-spacing:.14em;text-transform:uppercase;color:{t['ouro']};font-weight:700'>Arraste para o lado</p></div>"""
    elif c['tipo'] == 'cta':
        curso = f"<p style='font-size:29px'>Para se aprofundar: <b>{c['curso']}</b>, no link da bio.</p>" if c.get('curso') else ''
        extra = ''.join(f"<p style='font-size:29px'>{x}</p>" for x in c.get('extra', []))
        corpo = f"""<div class='conteudo'><div class='rot'>{c.get('rot','Para levar')}</div><h2>{c['titulo']}</h2>{extra}
<div class='alerta' style='font-size:30px'>Salve este post e envie para {c['para']}.</div>
{caixa_img(*c['img']) if c.get('img') else ''}{curso}<p style='font-size:23px;opacity:.9;border-top:1.5px solid {t['linha']};padding-top:22px'>{BIO}</p></div>"""
    else:
        corpo = "<div class='conteudo'>" + bloco(c) + "</div>"
    html = f"<!doctype html><html><head><meta charset='utf-8'>{FONTS}<style>{css(t)}</style></head><body>{top}{corpo}{pe}</body></html>"
    checa(html)
    return html


def gerar_carrossel(chave):
    d = CARROSSEIS[chave]; T = temas(d['cor'])
    out = OUT / chave; out.mkdir(parents=True, exist_ok=True)
    for f in out.glob('*'): f.unlink()
    jobs = []
    for i, c in enumerate(d['cards']):
        par = 0 if d.get('inicio', 'A') == 'A' else 1
        tema = 'A' if (i + par) % 2 == 0 else 'R'   # intercala fundo escuro e claro
        if d.get('claro') and i > 0: tema = 'R'   # formato 'a decisão em 3 frases': fundo claro após a capa
        f = out / f"{chave}_{i+1:02d}.html"; f.write_text(card(c, T[tema], i + 1, len(d['cards']), d))
        jobs.append((str(f), str(f.with_suffix('.png')), 1080, 1350))
    json.dump(jobs, open(out / 'jobs.json', 'w'))
    subprocess.run(['node', str(AQUI / 'shot_check.js'), str(out / 'jobs.json')], check=True)
    folha(out, chave, 1080, 1350)


# ---------- Reels em telas ----------
def css_reel(cor, claro=False):
    bg, ouro, esc, tint = CORES[cor]
    fg, caixa, mute, linha = '#FAF6EF', 'rgba(255,255,255,.08)', 'rgba(250,246,239,.75)', 'rgba(255,255,255,.28)'
    if claro:
        bg, ouro, fg, caixa, mute, linha = tint, OURO_ESCURO, esc, 'rgba(255,255,255,.85)', '#4F4F57', '#C9A45C'
    return f"""*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px}}
body{{background:{bg};color:{fg};font-family:Inter,sans-serif;position:relative;overflow:hidden}}
.top{{position:absolute;top:150px;left:90px;right:90px;display:flex;justify-content:space-between;font-weight:700;letter-spacing:.18em;font-size:26px;color:{ouro}}}
.c{{position:absolute;top:300px;left:90px;right:90px;bottom:400px;display:flex;flex-direction:column;justify-content:center;gap:38px;overflow:hidden}}
.rot{{font-size:29px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:{ouro}}}
h1{{font-family:Fraunces,serif;font-weight:600;font-size:80px;line-height:1.1}} h2{{font-family:Fraunces,serif;font-weight:600;font-size:62px;line-height:1.12}}
p{{font-size:39px;line-height:1.42}} b{{color:{ouro}}}
.big{{font-family:Fraunces,serif;font-size:150px;line-height:1;color:{ouro};font-weight:600}}
.box{{background:{caixa};border-radius:24px;padding:30px 36px}}
.it{{display:flex;gap:24px;background:{caixa};border-radius:20px;padding:24px 30px;font-size:35px;line-height:1.36}}
.it span{{font-family:Fraunces,serif;color:{ouro};font-size:42px;min-width:44px;flex-shrink:0}}
.cit{{font-family:Fraunces,serif;font-style:italic;font-size:44px;line-height:1.36;border-left:7px solid {ouro};padding-left:34px}}
.ref{{font-size:27px;color:{mute};line-height:1.4}}
.pe{{position:absolute;bottom:290px;left:90px;right:90px;font-size:26px;color:{mute};border-top:1.5px solid {linha};padding-top:24px;display:flex;justify-content:space-between}}"""


def capa_reel(d):
    ouro = CORES[d['cor']][1]
    return f"<div style='width:210px;height:210px;border-radius:50%;background:url({FOTO}) 50% 22%/cover;border:6px solid {ouro}'></div>"


def gerar_reel(chave):
    d = REELS[chave]
    out = OUT / chave; out.mkdir(parents=True, exist_ok=True)
    for f in out.glob('*'): f.unlink()
    jobs = []; n = len(d['telas'])
    for i, t in enumerate(d['telas']):
        f = out / f'tela_{i+1:02d}.html'
        html = (f"<!doctype html><html><head><meta charset='utf-8'>{FONTS}<style>{css_reel(d['cor'], claro=((i + (1 if d.get('inicio') == 'R' else 0)) % 2 == 1))}</style></head><body>"
                f"<div class='top'><span>{d['area']}</span><span>{d['selo']}</span></div><div class='c'>{capa_reel(d) if i == 0 and 'image/jpeg' not in t else ''}{t}</div>"
                f"<div class='pe'><span style='display:flex;align-items:center;gap:20px'><span style='width:76px;height:76px;border-radius:50%;background:url({FOTO}) 50% 22%/cover;border:3px solid {CORES[d['cor']][1] if i % 2 == 0 else OURO_ESCURO};flex-shrink:0'></span>{ASSIN}</span><span>{i+1}/{n}</span></div></body></html>")
        checa(html); f.write_text(html)
        jobs.append((str(f), str(f.with_suffix('.png')), 1080, 1920))
    json.dump(jobs, open(out / 'jobs.json', 'w'))
    subprocess.run(['node', str(AQUI / 'shot_check.js'), str(out / 'jobs.json')], check=True)
    # duração por tela: proporcional ao texto (leitura de ~3,3 palavras/s), mínimo 4 s
    durs = []
    for t in d['telas']:
        w = len(re.sub('<[^>]+>', ' ', t).split())
        if d.get('ritmo') == 'rapido':   # leitura mais ágil (~5 palavras/s), 2,5 a 7 s por tela
            durs.append(round(max(2.5, min(7.0, w / 5.0 + 0.6)), 1))
        else:
            durs.append(round(max(4.0, min(11.0, w / 3.3 + 1.2)), 1))
    durs[0] = min(durs[0], 3.0)   # gancho: a primeira tela fica no máximo 3 s
    video(out, chave, durs)
    folha(out, chave, 1080, 1920, cols=4)
    return durs


def video(out, chave, durs):
    pngs = sorted(out.glob('tela_*.png'))
    X = 0.4
    inputs = []
    for p, dd in zip(pngs, durs):
        inputs += ['-loop', '1', '-t', str(dd + X), '-i', str(p)]
    total = sum(durs) + X
    fc = ''; prev = '0:v'; acc = 0.0
    for i in range(1, len(pngs)):
        acc += durs[i - 1]
        fc += f"[{prev}][{i}:v]xfade=transition=fade:duration={X}:offset={acc:.2f}[v{i}];"
        prev = f'v{i}'
    fc += f"[{prev}]format=yuv420p,fps=30[vout]"
    mp4 = out / f'{chave}.mp4'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error'] + inputs + ['-f', 'lavfi', '-t', f'{total:.2f}', '-i', 'anullsrc=r=44100:cl=stereo',
           '-filter_complex', fc, '-map', '[vout]', '-map', f'{len(pngs)}:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
           '-c:a', 'aac', '-shortest', '-movflags', '+faststart', str(mp4)]
    subprocess.run(cmd, check=True)


def folha(out, chave, w, h, cols=5):
    pngs = sorted(p for p in out.glob('*.png') if not p.name.startswith('APROVAR'))
    tw = 360; th = int(tw * h / w)
    rows = (len(pngs) + cols - 1) // cols
    args = ['ffmpeg', '-y', '-loglevel', 'error']
    for p in pngs: args += ['-i', str(p)]
    fc = ''.join(f'[{i}:v]scale={tw}:{th}[s{i}];' for i in range(len(pngs)))
    lay = '|'.join(f'{(i % cols) * (tw + 12)}_{(i // cols) * (th + 12)}' for i in range(len(pngs)))
    fc += ''.join(f'[s{i}]' for i in range(len(pngs))) + f"xstack=inputs={len(pngs)}:layout={lay}:fill=white[o]"
    args += ['-filter_complex', fc, '-map', '[o]', '-frames:v', '1', '-q:v', '3', str(OUT / f'APROVAR_{chave}.jpg')]
    subprocess.run(args, check=True)


# ---------- Banner LinkedIn ----------
def gerar_banner(chave):
    d = BANNERS[chave]; bg, ouro, _, _ = CORES[d['cor']]
    out = OUT / chave; out.mkdir(parents=True, exist_ok=True)
    itens = ''.join(f"<div style='display:flex;gap:14px;margin:0 0 12px'><span style='color:{ouro};font-family:Fraunces,serif;font-weight:600;font-size:22px;min-width:30px'>{k}</span><span style='font-size:19px;line-height:1.35'>{v}</span></div>" for k, v in d['itens'])
    html = f"""<!doctype html><html><head><meta charset='utf-8'>{FONTS}<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1200px;height:627px}}
body{{background:{bg};color:#FAF6EF;font-family:Inter,sans-serif;position:relative;overflow:hidden}}</style></head><body>
<div style='position:absolute;top:40px;left:60px;right:60px;display:flex;justify-content:space-between;font-size:15px;font-weight:700;letter-spacing:.16em;color:{ouro}'><span>{d['area']}</span><span style='border:2px solid {ouro};padding:3px 12px;border-radius:30px'>{d['selo']}</span></div>
<div class='corpo' style='position:absolute;top:92px;bottom:96px;left:60px;width:560px;display:flex;flex-direction:column;justify-content:center;gap:18px'>
 <h1 style='font-family:Fraunces,serif;font-weight:600;font-size:44px;line-height:1.1'>{d['titulo']}</h1>
 <div style='width:70px;height:4px;background:{ouro}'></div>
 <p style='font-size:19px;line-height:1.4;opacity:.85'>{d['sub']}</p></div>
<div style='position:absolute;top:92px;bottom:96px;left:660px;right:60px;display:flex;flex-direction:column;justify-content:center;background:rgba(255,255,255,.07);border-radius:16px;padding:24px 26px'>{itens}</div>
<div style='position:absolute;bottom:34px;left:60px;right:60px;border-top:1.5px solid rgba(255,255,255,.25);padding-top:14px;font-size:15px;opacity:.85;display:flex;justify-content:space-between'><span>Profa. Amanda Athayde · Professora de Direito (UnB) · amandaathayde.com.br</span><span>{d['ref']}</span></div>
</body></html>"""
    checa(html)
    f = out / f'{chave}.html'; f.write_text(html)
    json.dump([(str(f), str(f.with_suffix('.png')), 1200, 627)], open(out / 'jobs.json', 'w'))
    subprocess.run(['node', str(AQUI / 'shot_check.js'), str(out / 'jobs.json')], check=True)


if __name__ == '__main__':
    ks = sys.argv[1:] or list(CARROSSEIS) + list(REELS) + list(BANNERS)
    for k in ks:
        if k in CARROSSEIS: gerar_carrossel(k)
        elif k in REELS: print(k, 'durações', gerar_reel(k))
        elif k in BANNERS: gerar_banner(k)
        print('ok', k)
