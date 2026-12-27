def doc(x,y,tit,sub,cor,claro):
    s=f"<g transform='translate({x},{y})'><rect width='300' height='380' rx='18' fill='{claro}' stroke='{cor}' stroke-width='5'/>"
    s+=f"<path d='M230,0 L300,70 L230,70 Z' fill='{cor}' opacity='.35'/>"
    for i in range(6): s+=f"<rect x='34' y='{120+i*34}' width='{232 if i%3 else 170}' height='12' rx='6' fill='{cor}' opacity='.28'/>"
    s+=f"<text x='34' y='70' font-size='30' font-weight='800' fill='{cor}'>{tit}</text><text x='34' y='345' font-size='22' fill='{cor}'>{sub}</text></g>"
    return s
c='#1C3B24'; cl='#E7F0E8'; o='#E9C46A'
s=f"<svg xmlns='http://www.w3.org/2000/svg' width='1000' height='560' font-family='Inter,Arial'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#2F5D3A'/><stop offset='1' stop-color='#1C3B24'/></linearGradient><marker id='m' markerWidth='12' markerHeight='12' refX='9' refY='6' orient='auto'><path d='M0,0 L12,6 L0,12 z' fill='{o}'/></marker></defs><rect width='100%' height='100%' fill='url(#g)'/>"
s+=doc(90,90,'Processo A','perícia feita aqui',c,cl)+doc(610,90,'Processo B','fase de apelação',c,cl)
s+=f"<g transform='translate(420,200)'><rect width='150' height='100' rx='12' fill='{o}'/><text x='75' y='60' text-anchor='middle' font-size='30' font-weight='800' fill='{c}'>LAUDO</text></g>"
s+=f"<path d='M392,250 L418,250' stroke='{o}' stroke-width='6'/><path d='M572,250 L600,250' stroke='{o}' stroke-width='6' marker-end='url(#m)'/>"
s+="</svg>"
open('i16.svg','w').write(s)
