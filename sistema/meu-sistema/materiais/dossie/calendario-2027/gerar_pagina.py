"""Gera a página do calendário editorial jan-jun/2027 a partir de calendario_2027_s1.json."""
import json, datetime as dt, html
from collections import Counter

D = json.load(open('calendario_2027_s1.json'))
ST = json.load(open('status.json'))
dias = D['dias']
FMT_COR = {'EP': '#9C4098', 'RP': '#D9731C', 'RD': '#681B55', 'CN': '#A8742F', 'CR': '#7A5A3A',
           'LI': '#2F67AE', 'HU': '#2E8566', 'LV': '#0E6E73', 'ST': '#8C8590', 'LC': '#B3261E', 'LF': '#7F1D1D', 'VL': '#5B4BA8', 'CU': '#C2185B'}
FMT_CURTO = {'EP': 'Episódio', 'RP': 'Reel do podcast + Short', 'RD': 'Reel com dados', 'CN': 'Carrossel de notícia',
             'CR': 'Carrossel do acervo', 'LI': 'LinkedIn', 'HU': 'Humor', 'LV': 'Live ou aula', 'ST': 'Stories', 'LC': 'Lançamento: abre', 'LF': 'Lançamento: fecha', 'VL': 'Você já leu?', 'CU': 'Curiosidades'}
TEMA_CURTO = {'C': 'Concorrência', 'I': 'Com. Internacional', 'A': 'Compliance e Acordos', 'E': 'Empresarial'}
MESES = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho']

data = []
for x in dias:
    data.append({'d': x['data'], 'f': x['feriado'], 't': x['temporada'],
                 'i': [{'k': i['formato'], 'tm': i['tema'] or '', 'tp': 'N' if i['tipo'] == 'Novo' else 'R',
                        'h': i['hora'], 'o': i['origem'], 'ob': i['obs'], 's': ST.get(x['data'] + '|' + i['formato'], {}).get('s', 'definir'), 'n': ST.get(x['data'] + '|' + i['formato'], {}).get('nota', '')} for i in x['itens']]})

# resumo por mês
resumo = []
for m in [12, 1, 2, 3, 4, 5, 6]:
    its = [i for x in dias if int(x['data'][5:7]) == m for i in x['itens'] if i['formato'] != 'ST']
    f = Counter(i['formato'] for i in its); t = Counter(i['tema'] for i in its if i['tema']); tp = Counter(i['tipo'] for i in its)
    resumo.append({'m': 'Dezembro/2026' if m == 12 else MESES[m - 1], 'y': m, 'f': dict(f), 't': dict(t), 'n': tp['Novo'], 'r': tp['Reaproveitamento']})

legenda = ''.join(f'<li><span class="sw" style="background:{FMT_COR[k]}"></span><b>{FMT_CURTO[k]}</b><span>{html.escape(D["formatos"][k][0])} · {D["formatos"][k][1].lower()} · {D["formatos"][k][2]}</span></li>' for k in ['EP', 'RP', 'RD', 'CN', 'CR', 'VL', 'CU', 'LI', 'HU', 'LC', 'LF', 'ST'])

semana = [('Segunda', ['RP', 'CN', 'VL', 'LI'], 'Reel do episódio de quinta (3º trecho). Carrossel de notícia. LinkedIn.'),
          ('Terça', ['EP', 'RD', 'VL'], 'Episódio às 08h30. Reel com dados, gravado por você.'),
          ('Quarta', ['RP', 'CR', 'VL', 'LI'], 'Reel do episódio de terça (1º trecho). Carrossel do acervo escrito. LinkedIn.'),
          ('Quinta', ['EP', 'RP', 'VL'], 'Episódio às 08h30. Reel do episódio de terça (2º trecho). Lançamento do mês numa quinta, às 19h.'),
          ('Sexta', ['RP', 'CN', 'VL', 'LI'], 'Reel do episódio de terça (3º trecho). Carrossel de notícia. LinkedIn.'),
          ('Sábado', ['RP', 'VL', 'HU'], 'Reel do episódio de quinta (1º trecho). Humor a cada 2 semanas.'),
          ('Domingo', ['RP', 'VL', 'CU'], 'Reel do episódio de quinta (2º trecho). Carrossel de curiosidades sobre você.')]
semana_html = ''.join(f'<div class="wk"><p class="wk-d">{d}</p><div class="wk-c">' + ''.join(f'<span class="chip" style="--c:{FMT_COR[k]}">{FMT_CURTO[k]}</span>' for k in ks) + f'</div><p class="wk-t">{t}</p></div>' for d, ks, t in semana)

def barra(t):
    n = sum(t.values()) or 1
    return '<div class="bar">' + ''.join(f'<span class="seg t{k}" style="width:{100 * t.get(k, 0) / n:.1f}%"></span>' for k in 'CIAE') + '</div>'

linhas = ''
for r in resumo:
    f = r['f']; t = r['t']; n = sum(t.values())
    linhas += (f"<tr><th scope='row'>{r['m']}</th><td>{f.get('EP', 0)}</td><td>{f.get('RP', 0)}</td><td>{f.get('RD', 0)}</td>"
               f"<td>{f.get('CN', 0) + f.get('CR', 0)}</td><td>{f.get('LI', 0)}</td><td>{f.get('VL', 0)}</td><td>{f.get('CU', 0)}</td><td>{f.get('HU', 0)}</td><td>{f.get('LC', 0)}</td>"
               f"<td>{r['n']} / {r['r']}</td><td class='bcell'>{barra(t)}<small>" +
               ' · '.join(f"{round(100 * t.get(k, 0) / n)}%" for k in 'CIAE') + "</small></td></tr>")
tot_t = Counter(); tot_f = Counter(); tn = tr = 0
for r in resumo:
    if r['y'] == 12: continue
    tot_t.update(r['t']); tot_f.update(r['f']); tn += r['n']; tr += r['r']
N = sum(tot_t.values())
linhas += (f"<tr class='tot'><th scope='row'>1º semestre 2027</th><td>{tot_f['EP']}</td><td>{tot_f['RP']}</td><td>{tot_f['RD']}</td><td>{tot_f['CN'] + tot_f['CR']}</td>"
           f"<td>{tot_f['LI']}</td><td>{tot_f['VL']}</td><td>{tot_f['CU']}</td><td>{tot_f['HU']}</td><td>{tot_f['LC']}</td><td>{tn} / {tr}</td><td class='bcell'>{barra(tot_t)}<small>" +
           ' · '.join(f"{round(100 * tot_t[k] / N)}%" for k in 'CIAE') + "</small></td></tr>")

page = f'''<title>Calendário editorial 2027</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800&display=swap">
<style>
/* Layout: cabeçalho de leitura, semana-tipo, resumo mensal e 6 meses em grade (lista no celular) */
:root{{--bg:#FAF7F4;--card:#FFFFFF;--ink:#221A20;--muted:#6F6269;--line:rgba(34,26,32,.12);--accent:#681B55;--gold:#A9763F;--soft:#F3E8EF;
--tC:#681B55;--tI:#2F67AE;--tA:#B07A1E;--tE:#2E8566;--hol:#FBF0DC;--off:#F1ECE6;
--font:"Archivo","Helvetica Neue",-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#17121A;--card:#211A24;--ink:#F1EAF0;--muted:#B3A6B0;--line:rgba(241,234,240,.14);--accent:#D99BC7;--gold:#E2B37D;--soft:#33243A;
--tC:#D99BC7;--tI:#8DB6F0;--tA:#E8C16A;--tE:#7BCFA9;--hol:#3A2F1C;--off:#1D171F;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#17121A;--card:#211A24;--ink:#F1EAF0;--muted:#B3A6B0;--line:rgba(241,234,240,.14);--accent:#D99BC7;--gold:#E2B37D;--soft:#33243A;
--tC:#D99BC7;--tI:#8DB6F0;--tA:#E8C16A;--tE:#7BCFA9;--hol:#3A2F1C;--off:#1D171F;color-scheme:dark}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:var(--font);font-size:15px;line-height:1.5}}
.wrap{{max-width:1240px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:32px 64px}}
h1{{font-size:clamp(30px,4.6vw,48px);font-weight:800;letter-spacing:-.03em;line-height:1.05;margin:6px 0 10px;text-wrap:balance;color:var(--accent)}}
h2{{font-size:24px;font-weight:800;letter-spacing:-.02em;margin:44px 0 14px}}
.eyebrow{{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);margin:0}}
.lead{{color:var(--muted);max-width:70ch;margin:0}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px}}
.grid2{{display:grid;grid-template-columns:1.1fr 1fr;gap:16px}} .grid2>*{{min-width:0}}
.leg{{list-style:none;margin:0;padding:0;display:grid;gap:8px}}
.leg li{{display:grid;grid-template-columns:14px 170px minmax(0,1fr);gap:10px;align-items:baseline;font-size:13.5px}}
.leg span:last-child{{color:var(--muted)}}
.sw{{width:12px;height:12px;border-radius:4px;display:inline-block}}
.temas{{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}}
.tag{{display:inline-flex;align-items:center;gap:6px;font-size:13px;font-weight:600;padding:4px 10px;border-radius:999px;border:1.5px solid var(--tc);color:var(--tc)}}
.note{{font-size:13px;color:var(--muted);margin:10px 0 0}}
.wkgrid{{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:10px}}
.wk{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px}}
.wk-d{{font-weight:800;margin:0 0 8px}} .wk-c{{display:flex;flex-direction:column;gap:5px}} .wk-t{{font-size:12.5px;color:var(--muted);margin:8px 0 0}}
.chip{{display:block;font-size:12px;font-weight:600;line-height:1.25;padding:5px 7px;border-radius:7px;color:#fff;background:var(--c)}}
.tbl{{overflow-x:auto;border:1px solid var(--line);border-radius:16px;background:var(--card)}}
table{{border-collapse:collapse;width:100%;min-width:860px;font-size:13.5px;font-variant-numeric:tabular-nums}}
th,td{{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left;white-space:nowrap}}
thead th{{font-size:11.5px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}}
tr.tot td,tr.tot th{{font-weight:800;background:var(--soft)}}
.bcell{{min-width:220px}} .bcell small{{color:var(--muted)}}
.bar{{display:flex;height:10px;border-radius:999px;overflow:hidden;margin-bottom:4px}}
.seg.tC{{background:var(--tC)}} .seg.tI{{background:var(--tI)}} .seg.tA{{background:var(--tA)}} .seg.tE{{background:var(--tE)}}
.filters{{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 14px}}
.filters button{{font:600 13px var(--font);padding:7px 12px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}}
.filters button[aria-pressed="true"]{{background:var(--accent);color:var(--bg);border-color:var(--accent)}}
.mes{{margin-top:28px}} .mes h3{{font-size:20px;font-weight:800;margin:0 0 4px}} .mes p.sub{{margin:0 0 10px;color:var(--muted);font-size:13px}}
.cal{{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px}}
.cal .hd{{font-size:11.5px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);padding:2px 4px}}
.day{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:6px;min-height:120px;display:flex;flex-direction:column;gap:4px;min-width:0}}
.day.empty{{background:transparent;border:0}} .day.off{{background:var(--off)}} .day.hol{{background:var(--hol)}}
.dn{{font-size:12px;font-weight:800;display:flex;justify-content:space-between;gap:4px}} .dn em{{font-style:normal;font-weight:600;color:var(--gold);font-size:10.5px;text-align:right}}
.it{{font-size:11px;line-height:1.25;padding:4px 5px;border-radius:6px;color:#fff;background:var(--c);cursor:help;overflow-wrap:anywhere}}
.it .tm{{display:block;font-weight:700;font-size:10px;opacity:.92}}
.it.R::after{{content:" ↻";}}
.it.hide{{display:none}} .stt{{font-size:10px}} .prog{{display:flex;gap:14px;flex-wrap:wrap;margin:8px 0 0;font-size:13.5px}} .prog b{{font-size:18px}}
.dw{{display:none}}
@media (max-width:900px){{.grid2{{grid-template-columns:1fr}} .wkgrid{{grid-template-columns:1fr 1fr}}
 .cal{{grid-template-columns:1fr}} .cal .hd,.day.empty{{display:none}} .day{{min-height:0;flex-direction:row;flex-wrap:wrap;align-items:flex-start}}
 .dn{{width:100%}} .dw{{display:inline}} .it{{flex:1 1 140px}} .leg li{{grid-template-columns:14px minmax(0,1fr)}} .leg li span:last-child{{grid-column:2}}}}
@media (max-width:420px){{.wkgrid{{grid-template-columns:1fr}}}}
</style>
<div class="wrap">
<p class="eyebrow">Plano 2027 · versão 2 · 1º semestre</p>
<h1>Calendário editorial, dezembro de 2026 a junho de 2027</h1>
<p class="lead">O que sai em cada dia, em qual formato, se é conteúdo novo ou reaproveitado, e de qual tema. Proporção de temas por formato: Concorrência 30%, Comércio Internacional 25%, Compliance e Acordos 25%, Empresarial e Disputas 20%. Tudo passa pela sua aprovação antes de entrar no Metricool.</p>

<div class="card" style="margin-top:18px"><p style="margin:0;font-weight:700">Andamento</p><div class="prog" id="prog"></div></div>
<h2>Como ler</h2>
<div class="grid2">
<div class="card"><ul class="leg">{legenda}</ul></div>
<div class="card"><p style="margin:0 0 6px;font-weight:700">Temas</p>
<div class="temas"><span class="tag" style="--tc:var(--tC)">Concorrência 30%</span><span class="tag" style="--tc:var(--tI)">Comércio Internacional 25%</span><span class="tag" style="--tc:var(--tA)">Compliance e Acordos 25%</span><span class="tag" style="--tc:var(--tE)">Empresarial e Disputas 20%</span></div>
<p class="note"><b>Status:</b> ✅ agendado no Metricool · ◐ produzido, aguardando sua aprovação ou agendamento · ○ pauta a definir.</p><p class="note">↻ marca conteúdo reaproveitado (podcast, acervo escrito, versão de LinkedIn, stories). Sem a marca, é conteúdo novo.</p>
<p class="note">Fundo cinza: entressafra do podcast (Reels saem do acervo de 346 episódios). Fundo amarelado: feriado (só o automático).</p>
<p class="note">Na temporada, o tema de cada Reel do podcast depende do episódio. O tema indicado é a meta: se o episódio for de outro tema, o carrossel e o LinkedIn da semana compensam.</p>
<p class="note">Datas a confirmar: 1º episódio em 16/02 (terça depois do Carnaval de 09/02), 30 episódios até 01/06. Lançamentos de 2027/1, um por mês, numa quinta às 19h, para aquecer a pós de outubro: fevereiro, Direito Administrativo Sancionador Concorrencial no CADE (definido); março a junho, propostas a confirmar.</p></div>
</div>

<h2>A semana-tipo</h2>
<div class="wkgrid">{semana_html}</div>

<h2>Resumo por mês</h2>
<div class="tbl"><table><thead><tr><th>Mês</th><th>Episódios</th><th>Reels do podcast + Shorts</th><th>Reels com dados</th><th>Carrosséis</th><th>LinkedIn</th><th>Você já leu?</th><th>Curiosidades</th><th>Humor</th><th>Lançamentos</th><th>Novo / reaproveitado</th><th>Temas: Conc. · Com. Int. · Compl. · Empr.</th></tr></thead><tbody>{linhas}</tbody></table></div>
<p class="note">Contagem sem stories (que são diários). Os percentuais somam os temas de todos os formatos com tema.</p>

<h2>Dia a dia</h2>
<div class="filters" role="group" aria-label="Filtrar por tema">
<button type="button" data-f="all" aria-pressed="true">Todos</button><button type="button" data-f="C" aria-pressed="false">Concorrência</button><button type="button" data-f="I" aria-pressed="false">Comércio Internacional</button><button type="button" data-f="A" aria-pressed="false">Compliance e Acordos</button><button type="button" data-f="E" aria-pressed="false">Empresarial</button><button type="button" data-f="N" aria-pressed="false">Só conteúdo novo</button><button type="button" data-f="ST" aria-pressed="false">Esconder stories</button>
</div>
<div id="meses"></div>
</div>
<script>
const DATA={json.dumps(data, ensure_ascii=False)};
const COR={json.dumps(FMT_COR)}; const NOME={json.dumps(FMT_CURTO, ensure_ascii=False)}; const TEMA={json.dumps(TEMA_CURTO, ensure_ascii=False)};
const MESES={json.dumps(MESES, ensure_ascii=False)}; const DW=["seg","ter","qua","qui","sex","sáb","dom"];
const esc=s=>String(s).replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]));
const root=document.getElementById('meses');
for(const m of [12,1,2,3,4,5,6]){{
  const ds=DATA.filter(x=>+x.d.slice(5,7)===m);
  const first=new Date(ds[0].d+'T12:00:00'); const off=(first.getDay()+6)%7;
  let h=`<section class="mes"><h3>${{m===12?'Dezembro de 2026':MESES[m-1]+' de 2027'}}</h3><p class="sub">${{ds.some(x=>x.t)?'Temporada do podcast em parte do mês':'Entressafra do podcast: Reels saem do acervo'}}</p><div class="cal">`;
  h+=DW.map(d=>`<div class="hd">${{d}}</div>`).join('');
  for(let i=0;i<off;i++) h+='<div class="day empty"></div>';
  for(const x of ds){{
    const dd=new Date(x.d+'T12:00:00'); const cls=x.f?'hol':(x.t?'':'off');
    h+=`<div class="day ${{cls}}"><div class="dn"><span>${{+x.d.slice(8)}} <span class="dw">${{DW[(dd.getDay()+6)%7]}}</span></span>${{x.f?`<em>${{esc(x.f)}}</em>`:''}}</div>`;
    for(const it of x.i){{
      const SIM={{agendado:'✅',produzido:'◐',definir:'○'}}[it.s]||'○';
      const tip=`${{SIM}} ${{it.n?it.n+'\\n':''}}${{NOME[it.k]}} · ${{it.tp==='N'?'novo':'reaproveitado'}} · ${{it.h}}${{it.tm?' · '+TEMA[it.tm]:''}}\\n${{it.o}}${{it.ob?'\\n'+it.ob:''}}`;
      h+=`<div class="it ${{it.tp}}" data-k="${{it.k}}" data-tm="${{it.tm}}" data-tp="${{it.tp}}" style="--c:${{COR[it.k]}}" title="${{esc(tip)}}"><span class="stt">${{SIM}}</span> ${{NOME[it.k]}}${{it.tm?`<span class="tm">${{TEMA[it.tm]}}</span>`:''}}</div>`;
    }}
    h+='</div>';
  }}
  root.insertAdjacentHTML('beforeend',h+'</div></section>');
}}
const btns=[...document.querySelectorAll('.filters button')]; let tema='all', soNovo=false, semST=false;
(()=>{{const all=DATA.flatMap(x=>x.i).filter(i=>i.k!=='ST'); const c=k=>all.filter(i=>i.s===k).length; document.getElementById('prog').innerHTML=`<span>✅ <b>${{c('agendado')}}</b> agendados</span><span>◐ <b>${{c('produzido')}}</b> produzidos</span><span>○ <b>${{c('definir')}}</b> a definir</span><span>de <b>${{all.length}}</b> publicações (sem stories)</span>`;}})();
function apply(){{document.querySelectorAll('.it').forEach(el=>{{const okT=tema==='all'||el.dataset.tm===tema; const okN=!soNovo||el.dataset.tp==='N'; const okS=!(semST&&el.dataset.k==='ST'); el.classList.toggle('hide',!(okT&&okN&&okS));}});}}
btns.forEach(b=>b.addEventListener('click',()=>{{const f=b.dataset.f;
  if(f==='N'){{soNovo=!soNovo;b.setAttribute('aria-pressed',soNovo);}}
  else if(f==='ST'){{semST=!semST;b.setAttribute('aria-pressed',semST);}}
  else{{tema=f;btns.filter(x=>!['N','ST'].includes(x.dataset.f)).forEach(x=>x.setAttribute('aria-pressed',x===b));}}
  apply();}}));
</script>'''
open('calendario-2027.html', 'w').write(page)
print('ok', len(page))
