import math
def bg(c1,c2,W=1000,H=560): return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' font-family='Inter,Arial'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{c1}'/><stop offset='1' stop-color='{c2}'/></linearGradient></defs><rect width='100%' height='100%' fill='url(#g)'/>"
def frasco(x,y,s,c,t):
    return f"<g transform='translate({x},{y}) scale({s})'><rect x='-40' y='-110' width='80' height='26' rx='6' fill='{t}'/><rect x='-55' y='-86' width='110' height='170' rx='18' fill='{c}'/><rect x='-55' y='-30' width='110' height='60' fill='{t}' opacity='.55'/><path d='M-14,0 h28 M0,-14 v28' stroke='{c}' stroke-width='9'/></g>"
def med():
    c,t,o='#F7F0E3','#9A7B4F','#FBE6B8'
    s=bg('#9A7B4F','#4A3820')
    # envelope/proposta de licitação no centro, frascos ao redor
    s+=f"<g transform='translate(380,150)'><rect width='240' height='300' rx='14' fill='{c}'/><text x='120' y='60' text-anchor='middle' font-size='26' font-weight='800' fill='#4A3820'>PROPOSTA</text>"
    for i in range(5): s+=f"<rect x='34' y='{95+i*36}' width='{172 if i%2 else 130}' height='12' rx='6' fill='#9A7B4F' opacity='.4'/>"
    s+=f"<rect x='60' y='262' width='120' height='16' rx='8' fill='{o}' stroke='#4A3820' stroke-width='2'/></g>"
    for x,y in [(190,210),(160,420),(810,210),(840,420)]: s+=frasco(x,y,0.9,c,t)
    for x,y in [(250,250),(240,400),(750,250),(760,400)]: s+=f"<line x1='{x}' y1='{y}' x2='{500+(x-500)*0.28}' y2='{300+(y-300)*0.5}' stroke='{o}' stroke-width='4' stroke-dasharray='9 8'/>"
    return s+"</svg>"
def cvm():
    c,o='#E3F0F5','#F2D49B'
    s=bg('#1E6A8A','#0F3D52')
    # documento "termo de compromisso" com carimbo recusado
    s+=f"<g transform='translate(180,70) rotate(-4)'><rect width='340' height='420' rx='16' fill='{c}'/><text x='170' y='62' text-anchor='middle' font-size='24' font-weight='800' fill='#0F3D52'>TERMO DE</text><text x='170' y='94' text-anchor='middle' font-size='24' font-weight='800' fill='#0F3D52'>COMPROMISSO</text>"
    for i in range(6): s+=f"<rect x='40' y='{130+i*34}' width='{260 if i%3 else 190}' height='12' rx='6' fill='#1E6A8A' opacity='.3'/>"
    s+="<line x1='40' y1='370' x2='160' y2='370' stroke='#0F3D52' stroke-width='3'/><line x1='190' y1='370' x2='300' y2='370' stroke='#0F3D52' stroke-width='3'/></g>"
    s+=f"<g transform='translate(370,330) rotate(-14)'><rect x='-150' y='-46' width='300' height='92' rx='12' fill='#FFFFFF' fill-opacity='.85' stroke='#B23A48' stroke-width='9'/><text x='0' y='20' text-anchor='middle' font-size='54' font-weight='800' fill='#B23A48' letter-spacing='4'>RECUSADO</text></g>"
    # espiga de milho
    g="<g transform='translate(760,290) rotate(18)'>"
    g+="<path d='M0,230 C-120,120 -110,-60 -40,-170 C-60,-40 -40,100 0,230 Z' fill='#5E9E57'/>"
    g+="<path d='M0,230 C120,120 110,-60 40,-170 C60,-40 40,100 0,230 Z' fill='#4C8A47'/>"
    g+="<ellipse cx='0' cy='-20' rx='62' ry='200' fill='#E9B949'/>"
    for r in range(-9,10):
        y=-20+r*19
        import math
        w=62*math.sqrt(max(0,1-(r*19/200)**2))
        n=max(1,int(w/14))
        for k in range(-n,n+1):
            x=k*14
            if abs(x)<w-6: g+=f"<ellipse cx='{x}' cy='{y}' rx='6' ry='8' fill='#F6D46B' stroke='#C9932C' stroke-width='1.5'/>"
    g+="<path d='M0,230 C-70,170 -80,80 -66,20 C-40,110 -20,170 0,230 Z' fill='#6FB067'/>"
    g+="<path d='M0,230 C70,170 80,80 66,20 C40,110 20,170 0,230 Z' fill='#5E9E57'/>"
    g+="</g>"
    s+=g
    return s+"</svg>"
def sigilo():
    c,o='#F3E6EC','#C9A45C'
    s=bg('#6A1D5C','#2E0A28')
    # microfone e balão de fala com cadeado
    s+=f"<g transform='translate(330,280)'><rect x='-55' y='-170' width='110' height='190' rx='55' fill='{c}'/>"
    for i in range(4): s+=f"<line x1='-35' y1='{-130+i*34}' x2='35' y2='{-130+i*34}' stroke='#4A1240' stroke-width='5' opacity='.35'/>"
    s+=f"<path d='M-90,-20 a90,90 0 0 0 180,0' fill='none' stroke='{c}' stroke-width='12'/><line x1='0' y1='70' x2='0' y2='150' stroke='{c}' stroke-width='12'/><rect x='-70' y='145' width='140' height='16' rx='8' fill='{c}'/></g>"
    s+=f"<g transform='translate(640,220)'><path d='M-170,-130 h340 a30,30 0 0 1 30,30 v170 a30,30 0 0 1 -30,30 h-230 l-60,60 v-60 h-50 a30,30 0 0 1 -30,-30 v-170 a30,30 0 0 1 30,-30 z' fill='{c}'/>"
    s+=f"<rect x='-55' y='-40' width='110' height='90' rx='12' fill='{o}'/><path d='M-32,-40 v-30 a32,32 0 0 1 64,0 v30' fill='none' stroke='{o}' stroke-width='12'/><circle cx='0' cy='0' r='12' fill='#2E0A28'/><rect x='-4' y='0' width='8' height='26' fill='#2E0A28'/></g>"
    return s+"</svg>"
def rj():
    c,o='#E4EFF1','#E9C46A'
    s=bg('#0F4C5C','#08303A')
    labels=['Quirografário','Trabalhista','Extraconcursal']
    for i,l in enumerate(labels):
        x=140+i*250; y=430-i*110; w=240
        s+=f"<rect x='{x}' y='{y}' width='{w}' height='{560-y}' fill='{c}' opacity='{0.55+0.2*i}'/>"
        s+=f"<text x='{x+w/2}' y='{y+42}' text-anchor='middle' font-size='{22}' font-weight='800' fill='#08303A'>{l}</text>"
    return s+"</svg>"
for n,f in [('med',med),('cvm',cvm),('sigilo',sigilo),('rj',rj)]: open(f'c_{n}.svg','w').write(f())
def dados():
    c,o='#E4F3F1','#F3D8A0'
    s=bg('#2A8C82','#12423D')
    import math
    cx,cy=500,290
    nodes=[(cx+300*math.cos(math.radians(a)),cy+190*math.sin(math.radians(a))) for a in range(0,360,36)]
    for x,y in nodes: s+=f"<line x1='{cx}' y1='{cy}' x2='{x}' y2='{y}' stroke='{o}' stroke-width='3' opacity='.7'/>"
    for i,(x,y) in enumerate(nodes): s+=f"<circle cx='{x}' cy='{y}' r='34' fill='{c}'/><text x='{x}' y='{y+11}' text-anchor='middle' font-size='30' font-weight='800' fill='#12423D'>{i+1}</text>"
    s+=f"<g transform='translate({cx},{cy})'><ellipse rx='70' ry='22' cy='-40' fill='{o}'/><rect x='-70' y='-40' width='140' height='80' fill='{o}'/><ellipse rx='70' ry='22' cy='40' fill='#E0BE7E'/><ellipse rx='70' ry='22' cy='-40' fill='#F7E3B8'/><path d='M-70,0 a70,22 0 0 0 140,0' fill='none' stroke='#12423D' stroke-width='3' opacity='.4'/></g>"
    return s+"</svg>"
open('c_dados.svg','w').write(dados())
