"""Monta Shorts verticais (1080x1920) a partir de trechos do podcast.
Cada short: um ou mais trechos do áudio, título, subtítulo, foto, onda de áudio e legenda palavra a palavra (com correções).
Uso: python3 montar_shorts_v2.py shorts.json"""
import sys, json, subprocess, re
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
AMEIXA, ESCURO, OURO, BRANCO = (104, 27, 85), (58, 14, 48), (226, 179, 125), (255, 255, 255)
F800, F500 = 'fonts/Archivo-800.ttf', 'fonts/Archivo-500.ttf'


def fundo(titulo, sub, rodape, out):
    bg = Image.new('RGB', (W, H)); d = ImageDraw.Draw(bg)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=tuple(int(AMEIXA[i] * (1 - t) + ESCURO[i] * t) for i in range(3)))
    d = ImageDraw.Draw(bg)

    def wrap(text, font, maxw):
        words, lines, cur = text.split(), [], ''
        for w in words:
            test = (cur + ' ' + w).strip()
            if d.textlength(test, font=font) <= maxw: cur = test
            else: lines.append(cur); cur = w
        lines.append(cur); return lines
    logo = Image.open('logo_podcast.png').convert('RGBA'); logo.thumbnail((300, 170))
    card = Image.new('RGBA', (logo.width + 40, logo.height + 24), (255, 255, 255, 235))
    mask = Image.new('L', card.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, *card.size], 22, fill=255)
    bg.paste(card, (80, 110), mask); bg.paste(logo, (100, 122), logo)
    ft = ImageFont.truetype(F800, 70); y = 350
    for ln in wrap(titulo, ft, W - 160): d.text((80, y), ln, font=ft, fill=OURO); y += 82
    fs = ImageFont.truetype(F500, 38); y += 14
    for ln in wrap(sub, fs, W - 160): d.text((80, y), ln, font=fs, fill=(240, 225, 235)); y += 50
    foto = Image.open('foto.jpg').convert('RGB').resize((230, 230))
    m = Image.new('L', (230, 230), 0); ImageDraw.Draw(m).ellipse([0, 0, 230, 230], fill=255)
    fy = y + 36
    d.ellipse([74, fy - 6, 80 + 236, fy + 236], outline=OURO, width=5); bg.paste(foto, (80, fy), m)
    d.text((350, fy + 70), 'Profa. Amanda Athayde', font=ImageFont.truetype(F800, 40), fill=BRANCO)
    d.text((350, fy + 125), 'UnB · Direito da Concorrência', font=ImageFont.truetype(F500, 32), fill=(240, 225, 235))
    fr = ImageFont.truetype(F500, 32)
    d.line([(80, H - 215), (W - 80, H - 215)], fill=OURO, width=2)
    for i, ln in enumerate(wrap(rodape, fr, W - 160)): d.text((80, H - 190 + i * 44), ln, font=fr, fill=(230, 205, 222))
    bg.save(out)


def ts(x):
    h = int(x // 3600); m_ = int(x % 3600 // 60); s = x % 60; return f"{h}:{m_:02d}:{s:05.2f}"


def montar(cfg, segs, audio):
    nome = cfg['saida']; trechos = cfg['trechos']; corr = cfg.get('correcoes', {})
    # palavras de cada trecho, com tempo reposicionado na linha do tempo do short
    palavras, offset, partes = [], 0.0, []
    for k, (a, b) in enumerate(trechos):
        ws = [w for s in segs for w in s['palavras'] if w['s'] >= a - 0.05 and w['e'] <= b + 0.05]
        for w in ws:
            palavras.append({'w': w['w'].strip(), 's': w['s'] - a + offset, 'e': w['e'] - a + offset, 'so': w['s']})
        partes.append(f'part{k}.wav')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(a), '-t', str(b - a), '-i', audio,
                        '-af', 'afade=t=in:d=0.08,afade=t=out:st=%f:d=0.12' % (b - a - 0.12), '-ar', '44100', '-ac', '2', partes[-1]], check=True)
        offset += (b - a)
    dur = offset
    with open('lista.txt', 'w') as f:
        for p in partes: f.write(f"file '{p}'\n")
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'lista.txt', '-c', 'copy', 'trecho.wav'], check=True)
    # correções de transcrição (por palavra, sem pontuação final)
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
    fundo(cfg['titulo'], cfg['subtitulo'], cfg['rodape'], 'fundo.png')
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: Leg,Archivo ExtraBold,70,&H00FFFFFF,&H00FFFFFF,&H00301028,&H00000000,1,0,0,0,100,100,0,0,1,4,0,5,90,90,0,1", "", "[Events]",
           "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    CH = 3; texto_leg = []
    for i in range(0, len(palavras), CH):
        grp = palavras[i:i + CH]; texto_leg.append(' '.join(g['w'] for g in grp))
        for j, w in enumerate(grp):
            end = grp[j + 1]['s'] if j + 1 < len(grp) else (palavras[i + CH]['s'] if i + CH < len(palavras) else w['e'] + 0.3)
            txt = ' '.join(('{\\c&H7DB3E2&}' + g['w'] + '{\\c&HFFFFFF&}') if k == j else g['w'] for k, g in enumerate(grp))
            ass.append(f"Dialogue: 0,{ts(w['s'])},{ts(end)},Leg,,0,0,0,,{{\\pos(540,1370)}}{txt}")
    open('legenda.ass', 'w').write('\n'.join(ass))
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', str(dur), '-i', 'fundo.png', '-i', 'trecho.wav',
                    '-filter_complex', "[1:a]asplit[a1][a2];[a1]showwaves=s=920x160:mode=cline:rate=30:colors=0xE2B37D,format=rgba[w];[0:v][w]overlay=80:1500[v1];[v1]subtitles=legenda.ass:fontsdir=fonts[v]",
                    '-map', '[v]', '-map', '[a2]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-r', '30',
                    '-c:a', 'aac', '-b:a', '128k', '-t', str(dur), '-movflags', '+faststart', nome], check=True)
    open(nome.replace('.mp4', '_legenda.txt'), 'w').write('\n'.join(texto_leg))
    print('ok', nome, round(dur, 1), 's')


if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    segs = json.load(open(cfg['transcricao']))
    for s in cfg['shorts']: montar(s, segs, cfg['audio'])
