def bg(c1,c2,W=1000,H=560): return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' font-family='Inter,Arial'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{c1}'/><stop offset='1' stop-color='{c2}'/></linearGradient></defs><rect width='100%' height='100%' fill='url(#g)'/>"
def prova():
    s=bg('#7A2333','#3E0F19'); c='#F5E6E8'; o='#F2D49B'
    # documento no centro com lupa, duas setas para duas portas
    s+=f"<g transform='translate(420,170)'><rect width='160' height='210' rx='12' fill='{c}'/>"
    for i in range(5): s+=f"<rect x='22' y='{34+i*30}' width='{116 if i%2 else 90}' height='10' rx='5' fill='#7A2333' opacity='.35'/>"
    s+=f"</g><g transform='translate(560,350)'><circle r='38' fill='none' stroke='{o}' stroke-width='10'/><line x1='27' y1='27' x2='62' y2='62' stroke='{o}' stroke-width='12' stroke-linecap='round'/></g>"
    for x,lab in [(150,'ÁRBITRO'),(850,'JUIZ')]:
        s+=f"<g transform='translate({x},280)'><rect x='-90' y='-150' width='180' height='260' rx='14' fill='none' stroke='{c}' stroke-width='6'/><circle cx='55' cy='-10' r='9' fill='{o}'/><text x='0' y='150' text-anchor='middle' font-size='30' font-weight='800' fill='{o}' letter-spacing='3'>{lab}</text></g>"
    s+=f"<path d='M410,270 C330,270 300,270 250,270' stroke='{o}' stroke-width='5' fill='none' stroke-dasharray='10 8'/><path d='M590,250 C670,250 700,250 750,250' stroke='{o}' stroke-width='5' fill='none' stroke-dasharray='10 8'/>"
    s+=f"<path d='M262,258 l-16,12 l16,12' stroke='{o}' stroke-width='5' fill='none'/><path d='M738,238 l16,12 l-16,12' stroke='{o}' stroke-width='5' fill='none'/>"
    return s+"</svg>"
open('c_prova.svg','w').write(prova())
