W,H=1000,560
c='#F5E6E8'; o='#F2D49B'; pele='#E8B998'; pele2='#C98E6B'
s=f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' font-family='Inter,Arial'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#7A2333'/><stop offset='1' stop-color='#3E0F19'/></linearGradient></defs><rect width='100%' height='100%' fill='url(#g)'/>"
# painéis
for x in (175,825): s+=f"<rect x='{x-125}' y='70' width='250' height='400' rx='18' fill='#ffffff' opacity='.07'/>"
# ÁRBITRA: mulher de terninho (sem toga)
s+=f"""<g transform='translate(175,0)'>
<path d='M-62,170 C-70,120 -40,92 0,92 C40,92 70,120 62,170 L66,250 C40,262 -40,262 -66,250 Z' fill='#3A1F14'/>
<rect x='-13' y='190' width='26' height='30' fill='{pele2}'/>
<ellipse cx='0' cy='160' rx='40' ry='48' fill='{pele}'/>
<path d='M-42,158 C-46,104 46,100 44,150 C20,130 -20,118 -42,158 Z' fill='#3A1F14'/><path d='M-20,182 Q0,194 20,182' stroke='{pele2}' stroke-width='3' fill='none'/>
<path d='M-95,470 L-88,280 C-86,240 -60,222 -30,216 L30,216 C60,222 86,240 88,280 L95,470 Z' fill='#1F3A5F'/>
<path d='M-30,216 L0,300 L30,216 L18,214 L0,262 L-18,214 Z' fill='#F7F1E8'/>
<path d='M-30,216 L-8,330 L-40,250 Z M30,216 L8,330 L40,250 Z' fill='#16304F'/>
<circle cx='0' cy='238' r='5' fill='{o}'/><path d='M-16,226 Q0,246 16,226' stroke='{o}' stroke-width='3' fill='none'/>
<rect x='34' y='300' width='62' height='80' rx='6' fill='{o}' transform='rotate(-8 65 340)'/>
<text x='0' y='510' text-anchor='middle' font-size='30' font-weight='800' fill='{o}' letter-spacing='3'>ÁRBITRO</text></g>"""
# JUIZ: toga preta, colarinho branco, martelo
s+=f"""<g transform='translate(825,0)'>
<rect x='-13' y='190' width='26' height='30' fill='{pele2}'/>
<ellipse cx='0' cy='158' rx='40' ry='48' fill='{pele}'/>
<path d='M-41,150 C-44,104 44,104 41,150 C36,126 -36,126 -41,150 Z' fill='#9A9A9A'/>
<path d='M-22,180 Q0,192 22,180' stroke='{pele2}' stroke-width='3' fill='none'/>
<path d='M-105,470 L-95,280 C-92,236 -62,218 -28,214 L28,214 C62,218 92,236 95,280 L105,470 Z' fill='#121212'/>
<path d='M-28,214 L0,250 L28,214 Z' fill='#FFFFFF'/>
<path d='M-10,236 L-14,290 L0,284 L14,290 L10,236 Z' fill='#FFFFFF'/>
<path d='M-60,240 L-50,470 M60,240 L50,470' stroke='#2A2A2A' stroke-width='4'/>
<g transform='translate(-78,330) rotate(-30)'><rect x='-8' y='0' width='16' height='70' rx='4' fill='#8B5A2B'/><rect x='-30' y='-22' width='60' height='26' rx='6' fill='#6B3F1D'/></g>
<rect x='-112' y='388' width='60' height='14' rx='3' fill='#6B3F1D'/>
<text x='0' y='510' text-anchor='middle' font-size='30' font-weight='800' fill='{o}' letter-spacing='3'>JUIZ</text></g>"""
# documento com lupa e setas
s+=f"<g transform='translate(430,190)'><rect width='140' height='184' rx='12' fill='{c}'/>"
for i in range(5): s+=f"<rect x='20' y='{30+i*27}' width='{100 if i%2 else 78}' height='9' rx='4' fill='#7A2333' opacity='.35'/>"
s+=f"</g><g transform='translate(555,350)'><circle r='32' fill='none' stroke='{o}' stroke-width='9'/><line x1='23' y1='23' x2='52' y2='52' stroke='{o}' stroke-width='11' stroke-linecap='round'/></g>"
s+=f"<path d='M420,280 L320,280' stroke='{o}' stroke-width='5' stroke-dasharray='10 8'/><path d='M332,268 l-16,12 l16,12' stroke='{o}' stroke-width='5' fill='none'/>"
s+=f"<path d='M580,260 L680,260' stroke='{o}' stroke-width='5' stroke-dasharray='10 8'/><path d='M668,248 l16,12 l-16,12' stroke='{o}' stroke-width='5' fill='none'/>"
open('/tmp/claude-0/s/227199148563/scratchpad/c_prova2.svg','w').write(s+"</svg>")
