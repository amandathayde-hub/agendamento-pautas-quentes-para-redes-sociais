W,H=1000,560; o='#F2D49B'; c='#EAF4F7'
s=f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' font-family='Inter,Arial'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#14596B'/><stop offset='1' stop-color='#0B2F3A'/></linearGradient></defs><rect width='100%' height='100%' fill='url(#g)'/>"
# navio com contêineres
s+="<g transform='translate(70,300)'><path d='M0,120 L470,120 L430,190 L40,190 Z' fill='#0E3D4B' stroke='#7FB7C4' stroke-width='3'/>"
cols=['#C8553D','#E9C46A','#2A9D8F','#F4A261','#7FB7C4','#E76F51']
for r in range(2):
  for i in range(6):
    s+=f"<rect x='{40+i*64}' y='{58-r*58}' width='58' height='54' rx='4' fill='{cols[(i+r*2)%6]}' opacity='.92'/>"
s+="<rect x='420' y='20' width='34' height='100' fill='#EAF4F7'/></g>"
s+="<path d='M40,500 Q140,480 240,500 T440,500 T640,500' stroke='#7FB7C4' stroke-width='4' fill='none' opacity='.6'/>"
# prancheta com checklist e alerta
s+=f"<g transform='translate(650,70)'><rect width='270' height='370' rx='18' fill='{c}'/><rect x='95' y='-18' width='80' height='36' rx='8' fill='#0E3D4B'/>"
for i,(ok) in enumerate([1,1,1,0]):
  y=70+i*72
  if ok: s+=f"<path d='M30,{y} l14,14 l26,-30' stroke='#2A9D8F' stroke-width='9' fill='none' stroke-linecap='round'/>"
  else: s+=f"<path d='M50,{y-22} L74,{y+18} L26,{y+18} Z' fill='#E9C46A' stroke='#C8553D' stroke-width='4'/><rect x='48' y='{y-10}' width='4' height='14' fill='#C8553D'/><circle cx='50' cy='{y+10}' r='2.5' fill='#C8553D'/>"
  s+=f"<rect x='95' y='{y-8}' width='{140 if i%2 else 120}' height='14' rx='7' fill='#14596B' opacity='.35'/>"
s+="</g>"
open('/tmp/claude-0/s/227199148563/scratchpad/c_cofig.svg','w').write(s+"</svg>")
