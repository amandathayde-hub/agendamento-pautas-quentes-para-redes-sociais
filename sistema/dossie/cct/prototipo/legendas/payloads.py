import json,re,sys
sys.path.insert(0,'legendas'); from legendas import legenda
ids={}
for l in open('drive_ids.txt'):
    m=re.match(r'(CCT\d+_\d+)_v2 (\S+)',l)
    if m: ids[m[1]]=m[2]
v=lambda k:f"https://drive.google.com/file/d/{ids[k]}/view?usp=drivesdk"
S=lambda h:f"https://static.metricool.com/planner/202612/8485980-file-{h}.png"
mid={'002':"12519275030669679448 16865291103747563735 6644582719233323860 13775100189060823570 17454104796691832473 9558838134792007063",
'003':"16873788516323862303 13399036079569678404 815045049666979047 16942486394674951728 9486599325810280582 7090939676911890096 12800433539898509079",
'006':"15718003381506871651 12755338685467435711 10216251368591047345 4634252735292261635 5513400159024633093 17343492730318208711 8599692349278919186",
'009':"5504889058220986239 2409882036014021977 13808869688935233189 5602912759174547743 1855054427201649419 17557666140867785786 3208025837391539859"}
last={'002':'08','003':'09','006':'09','009':'09'}
n={'004':8,'005':8,'007':8,'008':7,'010':6,'011':6}
date={'002':'2026-12-08','003':'2026-12-09','006':'2026-12-14','009':'2026-12-17','004':'2026-12-10','005':'2026-12-11','007':'2026-12-15','008':'2026-12-16','010':'2026-12-18','011':'2026-12-21'}
def info(e,rede,media):
    d=dict(autoPublish=True,descendants=[],draft=False,firstCommentText="",hasNotReadNotes=False,media=media,mediaAltText=[],
        providers=[{"network":"instagram" if rede=='ig' else "linkedin"}],publicationDate={"dateTime":date[e]+"T08:00:00","timezone":"America/Sao_Paulo"},
        shortener=False,smartLinkData={"ids":[]},text=legenda(e,rede))
    if rede=='ig': d['instagramData']={"type":"POST","isAiGenerated":False}
    else: d['linkedinData']={"previewIncluded":False,"type":"post"}
    return json.dumps(d,ensure_ascii=False)
out={}
for e in mid:
    media=[v(f'CCT{e}_01')]+[S(h) for h in mid[e].split()]+[v(f'CCT{e}_{last[e]}')]
    for r in ('ig','li'): out[f'{e}_{r}']=info(e,r,media)
for e in n:
    media=[v(f'CCT{e}_{i:02d}') for i in range(1,n[e]+1)]
    out[f'{e}_ig']=info(e,'ig',media)
json.dump(out,open('legendas/payloads.json','w'),ensure_ascii=False)
