"""Stories 1080x1920 no layout da casa (Fraunces + Inter). Sem emojis.
Uso: python3 gerar_story.py  (gera todos os STORIES abaixo em OUT)"""
import json, subprocess, pathlib, re
AQUI = pathlib.Path(__file__).parent
OUT = pathlib.Path('/home/user/sistema/meu-sistema/materiais/dossie/semanas/serie-ocde/artes/out/stories')
CORES = {
 'marinho': ('linear-gradient(160deg,#1F3A68 0%,#122444 100%)', '#E9C46A', '#DCE4F2'),
 'terracota': ('linear-gradient(160deg,#B4573A 0%,#7E3522 100%)', '#F6CFA0', '#F1C9B9'),
 'oliva': ('linear-gradient(160deg,#6B6B2A 0%,#46461A 100%)', '#F2E3A6', '#E4E2C4'),
 'vinho': ('linear-gradient(160deg,#7A2333 0%,#4E1420 100%)', '#F2D49B', '#F0D5DA'),
}
EMOJI = re.compile('[\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F]')

def tela(cor, rot, tag, h1, ps, box, fonte, n):
    bg, ouro, mute = CORES[cor]
    html = f"""<!doctype html><html><head><meta charset='utf-8'>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;700;800&display=swap" rel="stylesheet">
<style>body{{margin:0}}.s{{width:1080px;height:1920px;background:{bg};font-family:Inter;color:{mute};position:relative;box-sizing:border-box;padding:230px 90px}}
.rot{{font-size:34px;letter-spacing:.2em;font-weight:800;color:{ouro}}}.tag{{font-size:110px;font-weight:800;color:#fff;line-height:1;margin-top:70px}}
h1{{font-family:Fraunces;font-size:76px;line-height:1.14;margin:60px 0 40px;color:#fff}}p{{font-size:42px;line-height:1.45;margin:0 0 30px}}
.box{{margin-top:40px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.3);border-radius:28px;padding:40px 44px;font-size:36px;line-height:1.55}}.box b{{color:#fff}}
.src{{font-size:28px;margin-top:40px;opacity:.85}}.foot{{position:absolute;left:90px;right:90px;bottom:170px;font-size:32px;border-top:2px solid rgba(255,255,255,.25);padding-top:30px;display:flex;justify-content:space-between}}</style></head>
<body><div class='s'><div class='rot'>{rot}</div>{f"<div class='tag'>{tag}</div>" if tag else ''}<h1>{h1}</h1>{''.join(f'<p>{p}</p>' for p in ps)}
{f"<div class='box'>{box}</div>" if box else ''}{f"<div class='src'>{fonte}</div>" if fonte else ''}
<div class='foot'><span>@direitoempresarialcafecomleite</span><span>{n}</span></div></div></body></html>"""
    if EMOJI.search(html): raise SystemExit('emoji')
    return html

def gerar(stories):
    OUT.mkdir(parents=True, exist_ok=True); jobs = []
    for chave, d in stories.items():
        for i, t in enumerate(d['telas'], 1):
            f = OUT / f'{chave}_{i}.html'
            f.write_text(tela(d['cor'], d['rot'], t.get('tag'), t['h1'], t.get('ps', []), t.get('box'), t.get('fonte'), f"{i}/{len(d['telas'])}"))
            jobs.append([str(f), str(f.with_suffix('.png'))])
    (OUT / 'jobs.json').write_text(json.dumps(jobs))
    subprocess.run(['node', str(AQUI / 'shot_story.js'), str(OUT / 'jobs.json')], check=True)

if __name__ == '__main__':
    from stories_conteudo import STORIES
    gerar(STORIES)
