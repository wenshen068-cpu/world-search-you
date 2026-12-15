from localqa import *
p=parts[8][-1]
assert sha(p)==json.loads((D/'76_verified.json').read_text())['sha']
src=json.loads((D/(full+'_sources.json')).read_text())
assert src['segments'][:-1]==json.loads(next((V/'assembly_08').glob('I-II_R3*sources.json')).read_text())['segments']
assert src['output']==sha(D/(full+'.mp4')) and sha(p)==src['segments'][-1]['sha256']
rows=list(csv.DictReader((V/'76/frames.csv').open(encoding='utf-8-sig')))
lrc=(V/'76/v27.lrc').read_text(encoding='utf-8-sig')
for line in dict.fromkeys(x['lyric'] for x in rows if x['lyric']):
 a=[x for x in rows if x['lyric']==line]
 words=[x['word'] for j,x in enumerate(a) if not j or a[j-1]['word']!=x['word']]
 print(line,a[0]['F'],a[-1]['F'],line in lrc,words==line.split())
g=[cv.countNonZero(cv.inRange(cv.cvtColor(im,cv.COLOR_BGR2HSV),(16,112,147),(32,255,255)))/9216 for im in readcap(p,805)]
print(max(g[:568]+g[626:]),max(g[568:626]))
