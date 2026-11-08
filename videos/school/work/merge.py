import json
r=json.load(open('videos/school/work/cranges.json',encoding='utf8'))
keys=sorted(r,key=lambda k:float(k.split('-')[0]))
out=[];last=-1
for k in keys:
    a,b=map(float,k.split('-'))
    for w in r[k]['words']:
        # keep words from each range only after the previous range's coverage, with 1 s margin from the range edge
        if w['start']>last+0.05 and (w['end']<b-0.6 or k==keys[-1]):
            out.append(w); last=w['start']
for w in out: print(f"{w['start']:6.2f} {w['end']:6.2f} {w['word']}")
json.dump(out,open('videos/school/work/cwords.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
