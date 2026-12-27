"""Monta um Short vertical (1080x1920) a partir de um trecho do podcast: fundo da marca, título, foto, onda de áudio e legenda palavra a palavra.
Uso: python3 montar_short.py AUDIO TRANSCRICAO_JSON INICIO FIM "TÍTULO" "SUBTÍTULO" "RODAPÉ" SAIDA.mp4"""
import sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
audio, tjson, ini, fim, titulo, sub, rodape, saida = sys.argv[1:9]; ini=float(ini); fim=float(fim)
W,H=1080,1920; AMEIXA=(104,27,85); ESCURO=(58,14,48); OURO=(226,179,125); BRANCO=(255,255,255)
F800='fonts/Archivo-800.ttf'; F500='fonts/Archivo-500.ttf'
# fundo em degradê
bg=Image.new('RGB',(W,H)); d=ImageDraw.Draw(bg)
for y in range(H):
    t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(AMEIXA[i]*(1-t)+ESCURO[i]*t) for i in range(3)))
d=ImageDraw.Draw(bg)
def wrap(text,font,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        test=(cur+' '+w).strip()
        if d.textlength(test,font=font)<=maxw: cur=test
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
# selo do podcast
logo=Image.open('logo_podcast.png').convert('RGBA'); logo.thumbnail((300,170))
card=Image.new('RGBA',(logo.width+40,logo.height+24),(255,255,255,235))
mask=Image.new('L',card.size,0); ImageDraw.Draw(mask).rounded_rectangle([0,0,*card.size],22,fill=255)
bg.paste(card,(80,110),mask); bg.paste(logo,(100,122),logo)
# título
ft=ImageFont.truetype(F800,76); y=360
for ln in wrap(titulo,ft,W-160): d.text((80,y),ln,font=ft,fill=OURO); y+=88
fs=ImageFont.truetype(F500,40); y+=14
for ln in wrap(sub,fs,W-160): d.text((80,y),ln,font=fs,fill=(240,225,235)); y+=52
# foto em círculo
foto=Image.open('foto.jpg').convert('RGB').resize((250,250))
m=Image.new('L',(250,250),0); ImageDraw.Draw(m).ellipse([0,0,250,250],fill=255)
d.ellipse([80-6,y+40-6,80+256,y+40+256],outline=OURO,width=5); bg.paste(foto,(80,y+40),m)
fn=ImageFont.truetype(F800,40); d.text((370,y+110),'Profa. Amanda Athayde',font=fn,fill=BRANCO)
fp=ImageFont.truetype(F500,32); d.text((370,y+165),'UnB · Direito da Concorrência',font=fp,fill=(240,225,235))
foto_y=y+40
# rodapé
fr=ImageFont.truetype(F500,32)
for i,ln in enumerate(wrap(rodape,fr,W-160)): d.text((80,H-190+i*44),ln,font=fr,fill=(230,205,222))
d.line([(80,H-215),(W-80,H-215)],fill=OURO,width=2)
bg.save('fundo.png')
# legendas ASS palavra a palavra
segs=json.load(open(tjson)); words=[w for s in segs for w in s['palavras'] if w['s']>=ini-0.05 and w['e']<=fim+0.05]
def t(x):
    x=max(0,x-ini); h=int(x//3600); m_=int(x%3600//60); s=x%60; return f"{h}:{m_:02d}:{s:05.2f}"
ass=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
"Style: Leg,Archivo ExtraBold,74,&H00FFFFFF,&H00FFFFFF,&H00301028,&H00000000,1,0,0,0,100,100,0,0,1,4,0,5,90,90,0,1","","[Events]",
"Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
CH=3
for i in range(0,len(words),CH):
    grp=words[i:i+CH]
    for j,w in enumerate(grp):
        end = grp[j+1]['s'] if j+1<len(grp) else (words[i+CH]['s'] if i+CH<len(words) else w['e']+0.3)
        txt=' '.join(('{\\c&H7DB3E2&}'+g['w'].strip()+'{\\c&HFFFFFF&}') if k==j else g['w'].strip() for k,g in enumerate(grp))
        ass.append(f"Dialogue: 0,{t(w['s'])},{t(end)},Leg,,0,0,0,,{{\\pos(540,1330)}}{txt}")
open('legenda.ass','w').write('\n'.join(ass))
dur=fim-ini
cmd=['ffmpeg','-loglevel','error','-y','-loop','1','-framerate','30','-t',str(fim-ini),'-i','fundo.png','-ss',str(ini),'-t',str(dur),'-i',audio,
 '-filter_complex',f"[1:a]asplit[a1][a2];[a1]showwaves=s=920x140:mode=cline:rate=30:colors=0xE2B37D,format=rgba[w];[0:v][w]overlay=80:1480[v1];[v1]subtitles=legenda.ass:fontsdir=fonts[v]",
 '-map','[v]','-map','[a2]','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','128k','-t',str(fim-ini),saida]
subprocess.run(cmd,check=True); print('ok',saida,round(dur,1),'s', 'foto_y',foto_y)
