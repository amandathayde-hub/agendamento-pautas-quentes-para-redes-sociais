import math
def cil(x,y,s,c1,c2,op=1):
    w=60*s;h=96*s
    return f"""<g transform='translate({x-w/2},{y-h/2})' opacity='{op}'>
<rect x='{w*.3}' y='0' width='{w*.4}' height='{h*.12}' rx='{4*s}' fill='{c2}'/>
<rect x='{w*.18}' y='{h*.1}' width='{w*.64}' height='{h*.08}' rx='{6*s}' fill='{c2}'/>
<rect x='0' y='{h*.16}' width='{w}' height='{h*.78}' rx='{w*.45}' fill='{c1}'/>
<rect x='0' y='{h*.48}' width='{w}' height='{h*.06}' fill='{c2}' opacity='.55'/>
<rect x='{w*.1}' y='{h*.9}' width='{w*.8}' height='{h*.1}' rx='{3*s}' fill='{c2}'/></g>"""
def capa():
    W,H=1000,620; cx,cy=500,330
    bg="<defs><radialGradient id='g' cx='50%' cy='50%' r='70%'><stop offset='0' stop-color='#B9603F'/><stop offset='1' stop-color='#4A1E10'/></radialGradient></defs><rect width='100%' height='100%' fill='url(#g)'/>"
    pts=[(cx+330*math.cos(a),cy+220*math.sin(a)) for a in [math.radians(d) for d in range(-90,270,45)]]
    lin=''.join(f"<line x1='{cx}' y1='{cy}' x2='{x}' y2='{y}' stroke='#F2D49B' stroke-width='4' stroke-dasharray='10 9' opacity='.8'/>" for x,y in pts)
    aro=f"<ellipse cx='{cx}' cy='{cy}' rx='330' ry='220' fill='none' stroke='#F2D49B' stroke-width='2' opacity='.35'/>"
    sp=''.join(cil(x,y,0.95,'#F6E8E1','#C98B6E') for x,y in pts)
    hub=f"<circle cx='{cx}' cy='{cy}' r='105' fill='#5A2616' stroke='#F2D49B' stroke-width='6'/>"+cil(cx,cy,1.45,'#F2D49B','#8A6A28')
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}'>{bg}{aro}{lin}{sp}{hub}</svg>"
def diag():
    W,H=1200,1000; cx,cy=600,460
    ter='#9C4A2F'; esc='#5A2616'; ouro='#B98A3A'
    ang=[-90,-30,30,90,150,210]; R=330
    pts=[(cx+R*math.cos(math.radians(a)),cy+R*math.sin(math.radians(a))) for a in ang]
    s=f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' font-family='Inter,Arial'><rect width='100%' height='100%' fill='#fff'/>"
    s+=f"<defs><marker id='m' markerWidth='10' markerHeight='10' refX='8' refY='5' orient='auto'><path d='M0,0 L10,5 L0,10 z' fill='{ter}'/></marker></defs>"
    # aro (rim) tracejado entre os spokes
    s+=f"<circle cx='{cx}' cy='{cy}' r='{R}' fill='none' stroke='{ouro}' stroke-width='3' stroke-dasharray='4 10'/>"
    for x,y in pts:
        dx,dy=x-cx,y-cy; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L
        s+=f"<line x1='{cx+ux*120}' y1='{cy+uy*120}' x2='{x-ux*80}' y2='{y-uy*80}' stroke='{ter}' stroke-width='5' marker-end='url(#m)'/>"
        s+=f"<line x1='{x-ux*80}' y1='{y-uy*80}' x2='{cx+ux*130}' y2='{cy+uy*130}' stroke='{esc}' stroke-width='2' stroke-dasharray='6 6' opacity='.5'/>"
        s+=f"<circle cx='{x}' cy='{y}' r='70' fill='#F6E8E1' stroke='{ter}' stroke-width='4'/>"+cil(x,y,0.85,ter,esc)
        s+=f"<text x='{x+ (0 if abs(dx)<1 else (85 if dx>0 else -85))}' y='{y+ (102 if dy>1 and abs(dx)<1 else (-88 if abs(dx)<1 else 8))}' text-anchor='{"middle" if abs(dx)<1 else ("start" if dx>0 else "end")}' font-size='24' font-weight='700' fill='{esc}'>Revendedor</text>"
    s+=f"<circle cx='{cx}' cy='{cy}' r='112' fill='{esc}'/>"+cil(cx,cy-18,0.9,'#F2D49B','#8A6A28')
    s+=f"<text x='{cx}' y='{cy+62}' text-anchor='middle' font-size='24' font-weight='800' fill='#F2D49B'>DISTRIBUIDORA</text>"
    s+=f"<text x='{cx}' y='{cy+88}' text-anchor='middle' font-size='18' fill='#F6E8E1'>(hub)</text>"
    s+=f"<text x='{W/2}' y='{H-56}' text-anchor='middle' font-size='26' fill='{esc}'>Setas: o hub monitora, fiscaliza e intermedeia.</text><text x='{W/2}' y='{H-20}' text-anchor='middle' font-size='26' fill='{esc}'>Pontilhado: a coordenação entre os revendedores.</text>"
    return s+"</svg>"
open('capa.svg','w').write(capa()); open('diag.svg','w').write(diag())
