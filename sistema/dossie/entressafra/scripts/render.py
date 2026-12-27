"""render.py N : gera cfg/epN.json a partir de shorts.py e roda o montador em prova_shorts"""
import sys, json, subprocess, importlib.util
spec = importlib.util.spec_from_file_location('S', '/home/user/dossie/entressafra/scripts/shorts.py'); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
B = '/home/user/dossie/entressafra'
for n in map(int, sys.argv[1:]):
    ep = S.EPS[n]; shorts = []
    for k, s in enumerate(ep['shorts']):
        shorts.append({'saida': f"{B}/render/ep{n}_{s['slug']}.mp4", 'trechos': s['trechos'], 'titulo': s['titulo'],
                       'subtitulo': f"Episódio #{n} com {ep['conv']}: {s['tema_curto']}",
                       'rodape': f"Episódio #{n} · Direito Empresarial Café com Leite · completo no Spotify e no YouTube",
                       'correcoes': {**ep.get('correcoes', {}), **s.get('correcoes', {})},
                       'correcoes_pontuais': s.get('pontuais', [])})
    segs = json.load(open(f'{B}/ep{n}_full.json'))
    for s in ep['shorts']:
        for t, old, new in s.get('exatos', []):
            hit = [w for sg in segs for w in sg['palavras'] if abs(w['s'] - t) <= 0.15 and w['w'].strip() == old]
            assert len(hit) == 1, (n, t, old, len(hit))
            hit[0]['w'] = ' ' + new
    for s in ep['shorts']:
        for a, b in s['trechos']:
            for sg in segs:
                for w in sg['palavras']:
                    if (a - 0.05 <= w['s'] <= b and w['e'] > b + 0.05) or (w['s'] < a - 0.05 and w['e'] > a):
                        print('AVISO corte', n, s['slug'], (a, b), w)
    json.dump(segs, open(f'{B}/ep{n}_fix.json', 'w'), ensure_ascii=False)
    cfg = {'audio': f'{B}/ep{n}.m4a', 'transcricao': f'{B}/ep{n}_fix.json', 'shorts': shorts}
    json.dump(cfg, open(f'{B}/cfg/ep{n}.json', 'w'), ensure_ascii=False, indent=1)
    subprocess.run(['python3', 'montar_shorts_v2.py', f'{B}/cfg/ep{n}.json'], cwd='/home/user/dossie/prova_shorts', check=True)
    for s in shorts: print('---', s['saida']); print(open(s['saida'].replace('.mp4', '_legenda.txt')).read().replace('\n', ' | '))
