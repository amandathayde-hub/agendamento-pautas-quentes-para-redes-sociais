def bg(c1,c2,W=1000,H=560): return f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' font-family='Inter,Arial'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{c1}'/><stop offset='1' stop-color='{c2}'/></linearGradient></defs><rect width='100%' height='100%' fill='url(#g)'/>"
def tubos():
    s=bg('#3A3A42','#1B1B20')
    # pilha de tubos vistos de frente (círculos), em pirâmide
    r=46; rows=[6,5,4,3]
    for i,n in enumerate(rows):
        y=470-i*80
        x0=500-(n-1)*r
        for j in range(n):
            x=x0+j*2*r
            s+=f"<circle cx='{x}' cy='{y}' r='{r-3}' fill='#9AA0A8'/><circle cx='{x}' cy='{y}' r='{r-15}' fill='#2A2A30'/><circle cx='{x-10}' cy='{y-10}' r='{r-30}' fill='#3E3E46' opacity='.6'/>"
    # etiqueta de alfândega
    s+="<g transform='translate(800,150) rotate(10)'><rect x='-95' y='-45' width='190' height='90' rx='12' fill='#E9C46A'/><circle cx='-70' cy='0' r='9' fill='#3A3A42'/><text x='14' y='-6' text-anchor='middle' font-size='22' font-weight='800' fill='#232329'>DIREITO</text><text x='14' y='22' text-anchor='middle' font-size='22' font-weight='800' fill='#232329'>PROVISÓRIO</text></g>"
    s+="<path d='M705,150 C650,170 640,230 610,250' stroke='#E9C46A' stroke-width='4' fill='none' stroke-dasharray='8 7'/>"
    return s+"</svg>"
def cred():
    s=bg('#2A8C82','#12423D')
    # navio de carga + documento de declaração com selo
    s+="<path d='M80,400 L520,400 L480,470 L120,470 Z' fill='#E4F3F1'/>"
    for i,c in enumerate(['#F3D8A0','#1B6159','#F6E8E1','#F3D8A0','#1B6159']):
        s+=f"<rect x='{140+i*70}' y='330' width='64' height='66' rx='4' fill='{c}' stroke='#12423D' stroke-width='3'/>"
    s+="<rect x='430' y='280' width='40' height='50' fill='#E4F3F1'/>"
    s+="<path d='M40,490 Q120,470 200,490 T360,490 T520,490 T680,490' stroke='#E4F3F1' stroke-width='5' fill='none' opacity='.6'/>"
    s+="<g transform='translate(640,80) rotate(4)'><rect width='270' height='360' rx='14' fill='#FFFFFF'/><text x='135' y='54' text-anchor='middle' font-size='21' font-weight='800' fill='#12423D'>DECLARAÇÃO DE</text><text x='135' y='82' text-anchor='middle' font-size='21' font-weight='800' fill='#12423D'>COMPROMISSO</text>"
    for i in range(6):
        y=118+i*36; s+=f"<rect x='34' y='{y-14}' width='20' height='20' rx='4' fill='none' stroke='#2A8C82' stroke-width='3'/><path d='M38,{y-4} l6,6 l10,-12' stroke='#2A8C82' stroke-width='4' fill='none'/><rect x='66' y='{y-8}' width='{160 if i%2 else 120}' height='10' rx='5' fill='#2A8C82' opacity='.35'/>"
    s+="<line x1='40' y1='336' x2='170' y2='336' stroke='#12423D' stroke-width='3'/></g>"
    s+="<g transform='translate(880,420)'><circle r='54' fill='#F3D8A0' stroke='#12423D' stroke-width='5'/><path d='M0,-30 L26,-16 L26,8 C26,26 12,36 0,40 C-12,36 -26,26 -26,8 L-26,-16 Z' fill='#12423D'/><path d='M-11,4 l8,9 l15,-18' stroke='#F3D8A0' stroke-width='5' fill='none'/></g>"
    return s+"</svg>"
def gecex():
    s=bg('#B8892A','#5E440F')
    # balança de comércio com caixas e um carimbo "o que mudou"
    s+="<rect x='490' y='130' width='20' height='330' fill='#FFF1C9'/><rect x='400' y='450' width='200' height='26' rx='8' fill='#FFF1C9'/>"
    s+="<g transform='rotate(-8 500 140)'><rect x='180' y='132' width='640' height='16' rx='8' fill='#FFF1C9'/>"
    s+="<path d='M230,148 L180,280 L360,280 L310,148' fill='none' stroke='#FFF1C9' stroke-width='4'/><path d='M690,148 L640,280 L820,280 L770,148' fill='none' stroke='#FFF1C9' stroke-width='4'/>"
    s+="<rect x='190' y='280' width='160' height='20' rx='6' fill='#FFF1C9'/><rect x='650' y='280' width='160' height='20' rx='6' fill='#FFF1C9'/>"
    for x,y,c in [(205,220,'#4A3608'),(275,220,'#FBF3DE'),(240,170,'#8A6418')]: s+=f"<rect x='{x}' y='{y}' width='64' height='58' rx='5' fill='{c}' stroke='#4A3608' stroke-width='3'/>"
    for x,y,c in [(675,220,'#FBF3DE'),(745,220,'#4A3608')]: s+=f"<rect x='{x}' y='{y}' width='64' height='58' rx='5' fill='{c}' stroke='#4A3608' stroke-width='3'/>"
    s+="</g>"
    s+="<g transform='translate(780,450) rotate(-10)'><rect x='-140' y='-40' width='280' height='80' rx='12' fill='#FFFFFF' fill-opacity='.9' stroke='#4A3608' stroke-width='6'/><text x='0' y='14' text-anchor='middle' font-size='38' font-weight='800' fill='#4A3608'>IMPOSTO 0%</text></g>"
    return s+"</svg>"
for n,f in [('tubos',tubos),('cred',cred),('gecex244',gecex)]: open(f'c_{n}.svg','w').write(f())
