"""Shorts v3 (dez/2026): gancho no 1º segundo, pergunta grande na tela, cor própria, barra de progresso e quadro final "Siga".
Uso: python3 montar_shorts_v3.py cfg.json"""
import sys, json, subprocess, re
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
OURO, BRANCO, CLARO = (226, 179, 125), (255, 255, 255), (235, 228, 220)
F800, F500 = 'fonts/Archivo-800.ttf', 'fonts/Archivo-500.ttf'
FIM = 2.5  # segundos do quadro final


def grad(c1, c2):
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=tuple(int(c1[i] * (1 - t) + c2[i] * t) for i in range(3)))
    return bg


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        test = (cur + ' ' + w).strip()
        if d.textlength(test, font=font) <= maxw: cur = test
        else: lines.append(cur); cur = w
    lines.append(cur); return lines


def foto_redonda(bg, d, x, y, r):
    foto = Image.open('foto.jpg').convert('RGB').resize((r, r))
    m = Image.new('L', (r, r), 0); ImageDraw.Draw(m).ellipse([0, 0, r, r], fill=255)
    d.ellipse([x - 6, y - 6, x + r + 6, y + r + 6], outline=OURO, width=5); bg.paste(foto, (x, y), m)


def fundo(cfg, out):
    bg = grad(cfg['cor1'], cfg['cor2']); d = ImageDraw.Draw(bg)
    # faixa superior pequena: foto + nome + episódio
    foto_redonda(bg, d, 80, 110, 130)
    d.text((240, 128), 'Profa. Amanda Athayde', font=ImageFont.truetype(F800, 40), fill=BRANCO)
    d.text((240, 182), cfg['episodio'], font=ImageFont.truetype(F500, 32), fill=CLARO)
    # gancho grande
    fg = ImageFont.truetype(F800, 86); y = 330
    for ln in wrap(d, cfg['gancho'], fg, W - 150):
        d.text((76, y), ln, font=fg, fill=OURO); y += 100
    fs = ImageFont.truetype(F500, 38); y += 18
    for ln in wrap(d, cfg['subtitulo'], fs, W - 150): d.text((78, y), ln, font=fs, fill=CLARO); y += 50
    fr = ImageFont.truetype(F500, 30)
    d.text((80, H - 150), cfg['rodape'], font=fr, fill=CLARO)
    bg.save(out)


def quadro_final(cfg, out):
    bg = grad(cfg['cor1'], cfg['cor2']); d = ImageDraw.Draw(bg)
    foto_redonda(bg, d, (W - 360) // 2, 430, 360)
    f1 = ImageFont.truetype(F800, 80); y = 880
    for ln in wrap(d, 'Siga para mais', f1, W - 160):
        d.text(((W - d.textlength(ln, font=f1)) / 2, y), ln, font=f1, fill=OURO); y += 96
    f2 = ImageFont.truetype(F800, 48)
    t = 'Profa. Amanda Athayde'; d.text(((W - d.textlength(t, font=f2)) / 2, y + 20), t, font=f2, fill=BRANCO)
    f3 = ImageFont.truetype(F500, 38); y += 120
    for ln in wrap(d, cfg['final_linha'], f3, W - 200):
        d.text(((W - d.textlength(ln, font=f3)) / 2, y), ln, font=f3, fill=CLARO); y += 52
    f4 = ImageFont.truetype(F500, 34); y += 40
    for ln in wrap(d, cfg['final_ep'], f4, W - 200):
        d.text(((W - d.textlength(ln, font=f4)) / 2, y), ln, font=f4, fill=CLARO); y += 46
    bg.save(out)


def ts(x):
    h = int(x // 3600); m_ = int(x % 3600 // 60); s = x % 60; return f"{h}:{m_:02d}:{s:05.2f}"


def montar(cfg, segs, audio):
    nome = cfg['saida']; trechos = cfg['trechos']; corr = cfg.get('correcoes', {})
    palavras, offset, partes = [], 0.0, []
    for k, (a, b) in enumerate(trechos):
        ws = [w for s in segs for w in s['palavras'] if w['s'] >= a - 0.05 and w['e'] <= b + 0.05]
        for w in ws:
            palavras.append({'w': w['w'].strip(), 's': w['s'] - a + offset, 'e': w['e'] - a + offset, 'so': w['s']})
        partes.append(f'part{k}.wav')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(a), '-t', str(b - a), '-i', audio,
                        '-af', 'afade=t=in:d=0.06,afade=t=out:st=%f:d=0.12' % (b - a - 0.12), '-ar', '44100', '-ac', '2', partes[-1]], check=True)
        offset += (b - a)
    dur = offset
    with open('lista.txt', 'w') as f:
        for p in partes: f.write(f"file '{p}'\n")
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'lista.txt', '-c', 'copy', 'trecho.wav'], check=True)
    for p in palavras:
        core = re.sub(r'[.,;:?!]+$', '', p['w']); tail = p['w'][len(core):]
        if core.lower() in corr: p['w'] = corr[core.lower()] + tail
        for t0, old, novo in cfg.get('correcoes_pontuais', []):
            if abs(p['so'] - t0) <= 0.15 and core.lower() == old.lower():
                p['w'] = (novo + tail) if novo else ''
    palavras = [p for p in palavras if p['w']]
    junt = []
    for p in palavras:
        if p['w'].startswith('-') and junt: junt[-1]['w'] += p['w']; junt[-1]['e'] = p['e']
        else: junt.append(p)
    palavras = junt
    fundo(cfg, 'fundo.png'); quadro_final(cfg, 'final.png')
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: Leg,Archivo ExtraBold,78,&H00FFFFFF,&H00FFFFFF,&H00201010,&H00000000,1,0,0,0,100,100,0,0,1,5,0,5,80,80,0,1", "", "[Events]",
           "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    CH = 3; texto_leg = []
    for i in range(0, len(palavras), CH):
        grp = palavras[i:i + CH]; texto_leg.append(' '.join(g['w'] for g in grp))
        for j, w in enumerate(grp):
            end = grp[j + 1]['s'] if j + 1 < len(grp) else (palavras[i + CH]['s'] if i + CH < len(palavras) else w['e'] + 0.3)
            txt = ' '.join(('{\\c&H7DB3E2&}' + g['w'] + '{\\c&HFFFFFF&}') if k == j else g['w'] for k, g in enumerate(grp))
            ass.append(f"Dialogue: 0,{ts(w['s'])},{ts(end)},Leg,,0,0,0,,{{\\pos(540,1290)}}{txt}")
    open('legenda.ass', 'w').write('\n'.join(ass))
    tot = dur + FIM
    fc = (f"[1:a]apad=whole_dur={tot:.2f},asplit[a1][a2];"
          f"[a1]showwaves=s=920x140:mode=cline:rate=30:colors=0xE2B37D,format=rgba[w];"
          f"[0:v][w]overlay=80:1560[v1];[v1]subtitles=legenda.ass:fontsdir=fonts[v2];"
          f"color=c=0xE2B37D:s=1080x14:r=30[bar];[v2][bar]overlay=x='-w+w*min(t/{dur:.2f}\\,1)':y=1906:eval=frame[v3];"
          f"[2:v][v3]overlay=enable='gte(t,{dur:.2f})':x=0:y=0[tmp];[v3][2:v]overlay=enable='gte(t,{dur:.2f})'[v]")
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', f'{tot:.2f}', '-i', 'fundo.png', '-i', 'trecho.wav',
                    '-loop', '1', '-framerate', '30', '-t', f'{tot:.2f}', '-i', 'final.png',
                    '-filter_complex', fc.replace("[2:v][v3]overlay=enable='gte(t,%.2f)':x=0:y=0[tmp];" % dur, ''),
                    '-map', '[v]', '-map', '[a2]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-r', '30',
                    '-c:a', 'aac', '-b:a', '128k', '-t', f'{tot:.2f}', '-movflags', '+faststart', nome], check=True)
    open(nome.replace('.mp4', '_legenda.txt'), 'w').write('\n'.join(texto_leg))
    print('ok', nome, round(tot, 1), 's')


if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    segs = json.load(open(cfg['transcricao']))
    for s in cfg['shorts']: montar(s, segs, cfg['audio'])
