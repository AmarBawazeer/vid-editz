import json
d = json.load(open('videos/img0268/work/words.json', encoding='utf-8'))
g = json.load(open('videos/img0268/work/gaps.json', encoding='utf-8'))
for k, x in [('main', d)] + list(g.items()):
    print('==', k)
    print(' '.join(f"{w['word']}[{w['start']:.2f}-{w['end']:.2f}]" for w in x['words'] if 'start' in w))
