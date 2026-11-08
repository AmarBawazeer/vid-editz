import json
R=json.load(open('videos/0435/work/ranges.json',encoding='utf-8'))
keys=list(R); out=[]
for i,k in enumerate(keys):
    a,b=map(float,k.split('-'))
    lo=a if i==0 else (a+float(keys[i-1].split('-')[1]))/2
    hi=b if i==len(keys)-1 else (b+float(keys[i+1].split('-')[0]))/2
    for w in R[k]['words']:
        m=(w['start']+w['end'])/2
        if lo<=m<hi: out.append({'w':w['word'],'s':w['start'],'e':w['end']})
out.sort(key=lambda x:x['s'])
json.dump(out,open('videos/0435/work/words_merged.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
for x in out: print(f"{x['s']:6.2f} {x['e']:6.2f} {int(x['s']*30):5d} {x['w']}")
