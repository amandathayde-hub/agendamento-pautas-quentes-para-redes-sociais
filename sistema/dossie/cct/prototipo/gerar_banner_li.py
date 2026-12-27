"""Banner único do Café com Tese para o LinkedIn (1200x627, proporção 1,91:1).
Usa os mesmos JSON de edicoes/ dos carrosséis. Cada edição recebe uma cor de fundo
diferente da edição anterior (rodízio de PALETA). Sem emojis.
Uso: python3 gerar_banner_li.py edicoes/CCT002.json [edicoes/CCT003.json ...]"""
import json, subprocess, pathlib, base64, sys, re

AQUI = pathlib.Path(__file__).parent
FOTO = 'data:image/jpeg;base64,' + base64.b64encode((AQUI / 'foto_livros.jpg').read_bytes()).decode()
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;1,9..144,400&family=Inter:wght@400;500;700;800&display=swap" rel="stylesheet">'
MIME = {'png': 'image/png', 'jpg': 'image/jpeg', 'jpeg': 'image/jpeg', 'svg': 'image/svg+xml', 'webp': 'image/webp', 'avif': 'image/avif'}

# fundos escuros com ouro, para manter a identidade, mas com cor distinta a cada dia
PALETA = [
    ('petroleo',  'linear-gradient(135deg,#0F4C5C 0%,#08303A 100%)', '#E9C46A'),
    ('terracota', 'linear-gradient(135deg,#9C4A2F 0%,#6B2E1B 100%)', '#F2D49B'),
    ('verde',     'linear-gradient(135deg,#2F5D3A 0%,#1C3B24 100%)', '#E9C46A'),
    ('marinho',   'linear-gradient(135deg,#1F3A68 0%,#122444 100%)', '#E9C46A'),
    ('ameixa',    'linear-gradient(135deg,#4A1240 0%,#2E0A28 100%)', '#C9A45C'),
    ('grafite',   'linear-gradient(135deg,#3A3A42 0%,#232329 100%)', '#E9C46A'),
]


def uri(p):
    f = AQUI / p
    return f'data:{MIME[f.suffix[1:].lower()]};base64,' + base64.b64encode(f.read_bytes()).decode()


def sem_emoji(s):
    return re.sub('[\U0001F300-\U0001FAFF☀-➿️]', '', s or '').strip()


def peca_obra(o):
    if o.get('capa'):
        return f"<img src='{uri(o['capa'])}' style='max-height:400px;max-width:300px;display:block;border-radius:4px;box-shadow:0 24px 50px rgba(0,0,0,.5)'>"
    r = o.get('recorte', {})
    logo = f"<img src='{uri(o['logo'])}' style='height:44px;display:block;margin-bottom:16px'>" if o.get('logo') else ''
    return (f"<div style='background:#fff;color:#1a1a1a;border-radius:6px;padding:26px 26px;box-shadow:0 24px 50px rgba(0,0,0,.45);transform:rotate(1.5deg);width:330px'>"
            f"{logo}<div style='font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#888;margin-bottom:10px'>{r.get('secao','')}</div>"
            f"<div style='font-family:Fraunces,Georgia,serif;font-weight:600;font-size:23px;line-height:1.18'>{o['titulo']}</div>"
            f"<div style='font-size:13px;color:#888;margin-top:14px;border-top:1px solid #ddd;padding-top:10px'>{r.get('linha', o.get('linha',''))}</div></div>")


def banner(d, cor):
    o, nome = d['obra'], cor[0]
    pergunta = sem_emoji(d['cards'][0]['titulo'])
    pos = 'bottom:-50px;right:-40px' if (not o.get('capa') and not o.get('logo')) else 'top:-50px;right:-40px'
    fs = 50 if len(pergunta) < 70 else (44 if len(pergunta) < 100 else 38)
    return f"""<!doctype html><html><head><meta charset='utf-8'>{FONTS}<style>
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1200px;height:627px}}
body{{background:{cor[1]};color:#FAF6EF;font-family:Inter,sans-serif;position:relative;overflow:hidden}}
</style></head><body>
<div style='position:absolute;top:44px;left:60px;width:700px;display:flex;gap:16px;align-items:center;font-size:16px;font-weight:700;letter-spacing:.16em;color:{cor[2]}'>
 <span style='font-family:Fraunces,serif;font-size:22px;letter-spacing:0;font-weight:600'>Café com Tese Jurídica</span>
 <span style='border:2px solid {cor[2]};padding:4px 12px;border-radius:30px;letter-spacing:.06em'>{d['num']}</span>
 <span>{d['area']}</span></div>
<div style='position:absolute;top:110px;bottom:120px;left:60px;width:690px;display:flex;flex-direction:column;justify-content:center;gap:22px'>
 <h1 style='font-family:Fraunces,Georgia,serif;font-weight:600;font-size:{fs}px;line-height:1.12'>{pergunta}</h1>
 <div style='border-left:4px solid {cor[2]};padding-left:16px'>
  <div style='font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:{cor[2]};margin-bottom:6px'>{sem_emoji(o.get('tipo',''))}</div>
  <div style='font-family:Fraunces,serif;font-style:italic;font-size:19px;line-height:1.3'>{o['titulo']}</div>
  <div style='font-size:15px;opacity:.75;margin-top:6px'>{o.get('linha','')}</div></div></div>
<div style='position:absolute;bottom:38px;left:60px;right:60px;border-top:1.5px solid rgba(255,255,255,.25);padding-top:16px;font-size:16px;opacity:.85'>Profa. Amanda Athayde · Professora de Direito (UnB) · amandaathayde.com.br</div>
<div style='position:absolute;top:40px;right:50px;width:360px;bottom:90px;display:flex;align-items:center;justify-content:center'>
 <div style='position:relative'>{peca_obra(o)}
  <div style='position:absolute;{pos};width:115px;height:115px;border-radius:50%;background:url({FOTO}) 50% 25%/cover;border:4px solid {cor[2]};box-shadow:0 8px 24px rgba(0,0,0,.45)'></div></div></div>
</body></html>"""


if __name__ == '__main__':
    args = sys.argv[1:]
    inicio = 0
    if args and args[0].startswith('--cor-inicial='):
        inicio = [p[0] for p in PALETA].index(args.pop(0).split('=')[1])
    out = AQUI / 'banners_li'; out.mkdir(exist_ok=True); jobs = []
    for i, arq in enumerate(args):
        d = json.load(open(arq)); cod = 'CCT' + d['num'].strip('#')
        cor = PALETA[(inicio + i) % len(PALETA)]
        f = out / f'{cod}_LI_{cor[0]}.html'; f.write_text(banner(d, cor))
        jobs.append((str(f), str(f.with_suffix('.png'))))
    json.dump(jobs, open(out / 'jobs.json', 'w'))
    subprocess.run(['node', str(AQUI / 'shot_banner.js'), str(out / 'jobs.json')], check=True)
    for _, p in jobs: print(p)
